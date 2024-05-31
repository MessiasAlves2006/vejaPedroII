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

app= Flask(__name__)
app.config['SECRET_KEY'] = chave
app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'no-reply.vejapedroii@outlook.com'
app.config['MAIL_PASSWORD'] = 'rcLS6t9Sf_i.vM:'
app.config['MAIL_DEFAULT_SENDER'] = 'no-reply.vejapedroii@outlook.com'
mail = Mail(app)
app.secret_key = chave

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = '120506'
app.config['MYSQL_DB'] = 'vp2'

mysql_conn = mysql.connector.connect(
    host=app.config['MYSQL_HOST'],
    user=app.config['MYSQL_USER'],
    password=app.config['MYSQL_PASSWORD'],
    database=app.config['MYSQL_DB']
)

def conectar_bd():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='120506',
        database='vp2'
    )
db = conectar_bd()
cursor = db.cursor()
cursor.close()
db.close()


def is_superuser(usuario_id):
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('SELECT is_superuser FROM usuarios WHERE id = %s', (usuario_id,))
        resultado = cursor.fetchone()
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
    cursor = mysql_conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    return render_template('index.html', pontos=pontos)

@app.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar'].upper()
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        resultado = cursor.execute('SELECT id FROM pontos WHERE UPPER(nome) = ?', (pesquisa,)).fetchone()
        if resultado:
            return redirect(url_for('exibir_ponto', id=resultado[0]))
        else:
            flash('Nenhum resultado encontrado para sua pesquisa.')
            return redirect(url_for('index'))

@app.route('/explorer')
def explorer():
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('SELECT * FROM pontos')
        pontos = cursor.fetchall()
        trilhas_cachoeiras = [ponto for ponto in pontos if ponto[11] == "Trilhas e Cachoeiras"]
        mirantes_paisagens = [ponto for ponto in pontos if ponto[11] == "Mirantes e Paisagens"]
        historico_cultural = [ponto for ponto in pontos if ponto[11] == "Histórico e Cultural"]
    return render_template('explorer.html', trilhas_cachoeiras=trilhas_cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural) 

@app.route('/ponto/<int:id>')
def exibir_ponto(id):
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        ponto = cursor.execute('SELECT * FROM pontos WHERE id = ?', (id,)).fetchone()
    return render_template('ponto.html', ponto=ponto)

@app.route('/guias')
def guias():
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        guias = cursor.execute('SELECT * FROM guias').fetchall()
    return render_template('guias.html', guias=guias)

@app.route('/listar')
@superuser_required
def listar_Ponto():
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('SELECT * FROM pontos')
        pontos = cursor.fetchall()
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
    valor_acima_dez_pessoas = request.form['valor_acima_dez_pessoas']
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('INSERT INTO pontos (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)', (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia))
    return redirect(url_for('listar_Ponto'))

@app.route('/editar/<int:id>')
@superuser_required
def editar_ponto(id):
    with conectar_bd() as cursor:
        ponto = cursor.execute('SELECT * FROM pontos WHERE id = ?', (id,)).fetchone()
    return render_template('editar_ponto.html', ponto=ponto)

@app.route('/atualizar/<int:id>', methods=['POST'])
@superuser_required
def atualizar_ponto(id):
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez_pessoas = request.form['valor_acima_dez_pessoas']
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('UPDATE pontos SET nome=%s, descricao=%s, valor_uma_pessoa=%s, valor_duas_cinco_pessoas=%s, valor_seis_dez_pessoas=%s, valor_acima_dez_pessoas=%s, descricao_resumida=%s, fotos1=%s, fotos2=%s, fotos3=%s, categoria=%s, grau_dificuldade=%s, distancia=%s WHERE id=%s', (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia, id))
        cursor.commit()
    return redirect(url_for('listar_Ponto'))

@app.route('/excluir/<int:id>')
@superuser_required
def excluir_ponto(id):
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('DELETE FROM pontos WHERE id = ?', (id,))
        cursor.commit()
    return redirect(url_for('listar_Ponto'))

@app.route('/listar_guias')
@superuser_required
def listar_Guia():
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        guias = cursor.execute('SELECT * FROM Guias').fetchall()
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
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('INSERT INTO guias (nome, formacao, instagram, foto) VALUES (?,?,?,?,?)', (nome, formacao, instagram, foto))
        cursor.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/editar_guia/<int:id>')
@superuser_required
def editar_guia(id):
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        guia = cursor.execute('SELECT * FROM guias WHERE id = ?', (id,)).fetchone()
    return render_template('editar_guia.html', guia=guia)

@app.route('/atualizar_guia/<int:id>', methods=['POST'])
@superuser_required
def atualizar_guia(id):
    nome = request.form['nome']
    formacao = request.form['formacao']
    instagram = request.form['instagram']
    foto = request.form['foto']
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('UPDATE guias SET nome=?, formacao=?, instagram=?, foto=? WHERE id=?', (nome, formacao, instagram, foto, id))
        cursor.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/excluir_guia/<int:id>')
@superuser_required
def excluir_guia(id):
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('DELETE FROM guias WHERE id = ?', (id,))
        cursor.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']
    
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        usuario = cursor.fetchone()
        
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
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE email = ?', (email,))
        usuario_existente = cursor.fetchone()
        if usuario_existente:
            flash('E-mail já cadastrado. Tente outro e-mail.', 'error')
            return redirect(url_for('inserir_user'))  
        else:
            cursor.execute('INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)', (nome, email, senha))
            cursor.commit()
            flash('Cadastro realizado com sucesso!', 'success')
            return redirect(url_for('login'))

@app.route('/recuperar_senha', methods=['GET', 'POST'])
def recuperar_senha():
    if request.method == 'POST':
        if 'email' in request.form:
            email = request.form['email']
            with conectar_bd() as con:
                cursor = mysql_conn.cursor()
                cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
                email_verificado = cursor.fetchone()
                if email_verificado:
                    codigo_recuperacao = secrets.randbelow(1000000)
                    while codigo_recuperacao < 100000:
                        codigo_recuperacao = secrets.randbelow(1000000)
                    
                    cursor.execute("UPDATE usuarios SET codigo_recuperacao = ? WHERE email = ?", (codigo_recuperacao, email))
                    cursor.commit()
                    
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
            with conectar_bd() as cursor:
                cursor.execute("SELECT * FROM usuarios WHERE codigo_recuperacao = ?", (codigo_usuario,))
                usuario = cursor.fetchone()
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
        with conectar_bd() as con:
            cursor = mysql_conn.cursor()
            cursor.execute('SELECT * FROM usuarios WHERE id = %s', (usuario_id,))
            usuario = cursor.fetchone()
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
    with conectar_bd() as con:
        cursor = mysql_conn.cursor()
        cursor.execute('UPDATE usuarios SET nome=?, email=?, senha=? WHERE id=?', (nome, email, senha, id))
        cursor.commit()
    flash('Credenciais alterado com sucesso', 'info')
    return redirect(url_for('exibir_perfil'))

@app.route('/logout')
def logout():
    # Verificar se o usuário está logado antes de tentar fazer logout
    if 'usuario_logado' in session:
        # Limpar a sessão do usuário logado
        session.pop('usuario_logado', None)
        flash('Você saiu com sucesso.', 'info')
        return redirect(url_for('index'))
    else:
        flash('Você não está logado.', 'error')
    # Redirecionar para a página de login
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)