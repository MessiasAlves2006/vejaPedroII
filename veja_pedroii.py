from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from flask_mail import Mail, Message
from functools import wraps
from dotenv import load_dotenv
import mysql.connector
import secrets
import string
import os

load_dotenv()  
chave = os.environ['chave']
host = os.environ['host']
user = os.environ['user']
password = os.environ['password']
database = os.environ['database']
email = os.environ['email']
email_senha = os.environ['email_senha']

app= Flask(__name__)
app.config['SECRET_KEY'] = chave
app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = email
app.config['MAIL_PASSWORD'] = email_senha
app.config['MAIL_DEFAULT_SENDER'] = email
mail = Mail(app)
app.secret_key = chave

def is_superuser(usuario_id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT is_superuser FROM usuarios WHERE id = %s', (usuario_id,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado and resultado[0] == 1

def superuser_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        usuario_id = session.get('usuario_logado')
        if not usuario_id or not is_superuser(usuario_id):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', pontos=pontos)

@app.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar'].upper()
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM pontos WHERE UPPER(nome) = %s', (pesquisa,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        return redirect(url_for('exibir_ponto', id=resultado[0]))
    else:
        flash('Nenhum resultado encontrado para sua pesquisa.')
        return redirect(url_for('index'))

@app.route('/explorer')
def explorer():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    cachoeiras = [ponto for ponto in pontos if ponto[11] == "Cachoeiras"]
    mirantes_paisagens = [ponto for ponto in pontos if ponto[11] == "Mirantes e Paisagens"]
    historico_cultural = [ponto for ponto in pontos if ponto[11] == "Histórico e Cultural"]
    return render_template('explorer.html', cachoeiras=cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural) 

@app.route('/ponto/<int:id>')
def exibir_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos WHERE id = %s', (id,))
    ponto = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('ponto.html', ponto=ponto)

@app.route('/guias')
def guias():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM guias')
    guias = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('guias.html', guias=guias)

@app.route('/listar')
@superuser_required
def listar_Ponto():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('listar_ponto.html', pontos=pontos)

@app.route('/adicionar')
@superuser_required
def inserir_dado():                   
    return render_template('cadastrar_ponto.html')

@app.route('/adicionar2', methods=['POST'])
@superuser_required
def adicionar_ponto():
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez = float(valor_seis_dez_pessoas)
    valor_acima_dez_pessoas = str((valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    insert_query = 'INSERT INTO pontos (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)'
    values = (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia)
    cursor.execute(insert_query, values)
    conn.commit()
    cursor.close()
    conn.close
    return redirect(url_for('listar_Ponto'))

@app.route('/editar/<int:id>')
@superuser_required
def editar_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos WHERE id = %s', (id,))
    ponto = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('editar_ponto.html', ponto=ponto)

@app.route('/atualizar/<int:id>', methods=['POST'])
@superuser_required
def atualizar_ponto(id):
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez = float(valor_seis_dez_pessoas)
    valor_acima_dez_pessoas = str((valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']
    
    query = """
        UPDATE pontos
        SET nome = %s,
            descricao = %s,
            valor_uma_pessoa = %s,
            valor_duas_cinco_pessoas = %s,
            valor_seis_dez_pessoas = %s,
            valor_acima_dez_pessoas = %s,
            descricao_resumida = %s,
            fotos1 = %s,
            fotos2 = %s,
            fotos3 = %s,
            categoria = %s,
            grau_dificuldade = %s,
            distancia = %s
        WHERE id = %s
    """
    values = (
        nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas,
        valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida,
        fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia, id
    )
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Ponto'))

@app.route('/excluir/<int:id>')
@superuser_required
def excluir_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    delete_query = 'DELETE FROM pontos WHERE id = %s'
    value_to_delete = (id,)
    cursor.execute(delete_query, value_to_delete)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Ponto'))

@app.route('/listar_guias')
@superuser_required
def listar_Guia(): 
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Guias')
    guias = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('listar_guia.html', guias=guias)

@app.route('/adicionar_guias')
@superuser_required
def inserir_guia():
    return render_template('cadastrar_guia.html')

@app.route('/adicionar_guias2', methods=['POST'])
@superuser_required
def adicionar_guia():
    nome = request.form['nome']
    formacao = request.form['formacao']
    instagram = request.form['instagram']
    foto = request.form['foto']
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    insert_query = 'INSERT INTO guias (nome, formacao, instagram, foto) VALUES (%s, %s, %s, %s)'
    values = (nome, formacao, instagram, foto)
    cursor.execute(insert_query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Guia'))

@app.route('/editar_guia/<int:id>')
@superuser_required
def editar_guia(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM guias WHERE id = %s', (id,))
    guia = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('editar_guia.html', guia=guia)

@app.route('/atualizar_guia/<int:id>', methods=['POST'])
@superuser_required
def atualizar_guia(id):
    nome = request.form['nome']
    formacao = request.form['formacao']
    instagram = request.form['instagram']
    foto = request.form['foto']
    query = """
        UPDATE guias
        SET nome = %s,
            formacao = %s,
            instagram = %s,
            foto = %s,
        WHERE id = %s
    """
    values = (
        nome, formacao, instagram, foto, id
    )
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Guia'))

@app.route('/excluir_guia/<int:id>')
@superuser_required
def excluir_guia(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    delete_query = 'DELETE FROM guias WHERE id = %s'
    value_to_delete = (id,)
    cursor.execute(delete_query, value_to_delete)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Guia'))

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if usuario and usuario[3] == senha:
        session['usuario_logado'] = usuario[0]
        return redirect(url_for('index'))
    else:
        flash('Credenciais incorretas. Tente novamente.', 'error')
        return render_template('login.html')

@app.route('/cadastro_usuario')
def inserir_user():
    return render_template('cadastre-se.html')

@app.route('/cadastro_usuario2', methods=['POST'])
def cadastrar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha'] 

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
    usuario_existente = cursor.fetchone()
    if usuario_existente:
        flash('E-mail já cadastrado. Tente outro e-mail.', 'error')
        return redirect(url_for('inserir_user'))  
    else:
        insert_query = 'INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)'
        values = (nome, email, senha)
        cursor.execute(insert_query, values)
        conn.commit()
        cursor.close()
        conn.close()
        flash('Cadastro realizado com sucesso!', 'success')
        return redirect(url_for('login'))

@app.route('/recuperar_senha', methods=['GET', 'POST'])
def recuperar_senha():
    if request.method == 'POST':
        if 'email' in request.form:
            email = request.form['email']
            conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
            email_verificado = cursor.fetchone()
            cursor.close()
            conn.close()
            if email_verificado:
                codigo_recuperacao = secrets.randbelow(1000000)
                while codigo_recuperacao < 100000:
                    codigo_recuperacao = secrets.randbelow(1000000)
                
                query = """
                    UPDATE usuarios
                    SET codigo_recuperacao = %s
                    WHERE email = %s
                """
                values = (
                    codigo_recuperacao, email
                )
                conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
                cursor = conn.cursor()
                cursor.execute(query, values)
                conn.commit()
                cursor.close()
                conn.close()

                msg = Message('Recuperação de Senha', sender='no-reply.vejapedroii@outlook.com', recipients=[email])
                msg.html = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
                
                mail.send(msg)
                flash('Um e-mail foi enviado com o código de verificação.', 'info')
                session['codigo_enviado'] = True 
                return redirect(url_for('recuperar_senha'))
            else:
                flash('E-mail não encontrado.', 'error')

        elif 'codigo' in request.form:
            codigo_usuario = request.form['codigo']
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE codigo_recuperacao = %s", (codigo_usuario,))
            usuario = cursor.fetchone()
            cursor.close()
            if usuario:
                senha = usuario[3]
                flash(f'Código verificado com sucesso. Sua senha é {senha}.', 'success')
                session.pop('codigo_enviado', None)
                return redirect(url_for('recuperar_senha'))
            else:
                flash('Código de recuperação inválido.', 'danger')
    return render_template('recuperar_senha.html')

@app.route('/configurar_perfil', methods=['GET', 'POST'])
def exibir_perfil():
    usuario_id = session.get('usuario_logado')
    if usuario_id:
        conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE id = %s', (usuario_id,))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        if usuario:
            return render_template('configurar_perfil.html', usuario=usuario, is_superuser=is_superuser(usuario_id))
        else:
            flash('Usuário não encontrado', 'error')
            return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))

@app.route('/atualizar_usuario/<int:id>', methods=['POST'])
def atualizar_usuario(id):
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha']
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    query = """
        UPDATE usuarios
        SET nome = %s,
            email = %s,
            senha = %s
        WHERE id = %s
    """
    values = (
        nome, email, senha, id
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    flash('Credenciais alterado com sucesso', 'info')
    return redirect(url_for('exibir_perfil'))

@app.route('/logout')
def logout():
    if 'usuario_logado' in session:
        session.pop('usuario_logado', None)
        flash('Você saiu com sucesso.', 'info')
        return redirect(url_for('index'))
    else:
        flash('Você não está logado.', 'error')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)