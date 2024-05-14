from flask import Flask, render_template, request, redirect, url_for, session, flash, abort
from flask_mail import Mail, Message
from functools import wraps
import sqlite3
import secrets
import string
import os

def gerar_chave_aleatoria(tamanho):
    caracteres = string.ascii_letters + string.digits + string.punctuation
    chave_aleatoria = ''.join(secrets.choice(caracteres) for i in range(tamanho))
    return chave_aleatoria

os.environ['TAMANHO_DA_CHAVE'] = '16'
tamanho_da_chave = int(os.getenv('TAMANHO_DA_CHAVE'))
chave = gerar_chave_aleatoria(tamanho_da_chave)
  
def is_superuser(usuario_id):
    with conectar_bd() as con:
        cursor = con.cursor()
        cursor.execute('SELECT is_superuser FROM usuarios WHERE id = ?', (usuario_id,))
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
DATABASE = 'vp2.db'

def conectar_bd():
    return sqlite3.connect(DATABASE)

"""
with conectar_bd() as con:
    con.execute('''CREATE TABLE IF NOT EXISTS pontos(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, descricao TEXT, quantidade_pessoas TEXT, valor_pessoa TEXT, descricao_resumida TEXT, fotos1 TEXT, fotos2 TEXT, fotos3 TEXT, categoria TEXT)''')

with conectar_bd() as con:
    con.execute('''CREATE TABLE IF NOT EXISTS guias(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, formacao TEXT, telefone TEXT, instagram TEXT, foto TEXT)''')

with conectar_bd() as con:
    con.execute('''CREATE TABLE IF NOT EXISTS usuarios(id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, email TEXT, senha TEXT, is_superuser BOOLEAN)''')
"""

@app.route('/')
def index():
    with conectar_bd() as con:
        dados = con.execute('SELECT * FROM pontos').fetchall()
    return render_template('index.html', dados=dados)

@app.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar']
    with conectar_bd() as con:
        resultado = con.execute('SELECT id FROM pontos WHERE nome = ?', (pesquisa,)).fetchone()
        if resultado:
            return redirect(url_for('exibir_ponto', id=resultado[0]))
        else:
            flash('Nenhum resultado encontrado para sua pesquisa.')
            return redirect(url_for('index'))

@app.route('/explorer')
def explorer():
    with conectar_bd() as con:
        dados = con.execute('SELECT * FROM pontos').fetchall()
        trilhas_cachoeiras = [dado for dado in dados if dado[9] == "Trilhas e Cachoeiras"]
        mirantes_paisagens = [dado for dado in dados if dado[9] == "Mirantes e Paisagens"]
        historico_cultural = [dado for dado in dados if dado[9] == "Histórico e Cultural"]
    return render_template('explorer.html', trilhas_cachoeiras=trilhas_cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural) 

@app.route('/ponto/<int:id>')
def exibir_ponto(id):
    with conectar_bd() as con:
        dado = con.execute('SELECT * FROM pontos WHERE id = ?', (id,)).fetchone()
    return render_template('ponto.html', dado=dado)

@app.route('/guias')
def guias():
    with conectar_bd() as con:
        guias = con.execute('SELECT * FROM guias').fetchall()
    return render_template('guias.html', guias=guias)

@app.route('/listar')
@superuser_required
def listar_Ponto():
    with conectar_bd() as con:
        dados = con.execute('SELECT * FROM pontos').fetchall()
    return render_template('listar_ponto.html', dados=dados)

@app.route('/adicionar')
@superuser_required
def inserir_dado():
    return render_template('cadastrar_ponto.html')

@app.route('/adicionar2', methods=['POST'])
@superuser_required
def adicionar_ponto():
    nome = request.form['nome']
    descricao = request.form['descricao']
    quantidade_pessoas = request.form['quantidade_pessoas']
    valor_pessoa = request.form['valor_pessoa']
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    with conectar_bd() as con:
        con.execute('INSERT INTO pontos (nome, descricao, quantidade_pessoas, valor_pessoa, descricao_resumida, fotos1, fotos2, fotos3, categoria) VALUES (?,?,?,?,?,?,?,?,?)', (nome, descricao, quantidade_pessoas, valor_pessoa, descricao_resumida, fotos1, fotos2, fotos3, categoria))
        con.commit()
    return redirect(url_for('listar_Ponto'))

@app.route('/editar/<int:id>')
@superuser_required
def editar_ponto(id):
    with conectar_bd() as con:
        dado = con.execute('SELECT * FROM pontos WHERE id = ?', (id,)).fetchone()
    return render_template('editar_ponto.html', dado=dado)

@app.route('/atualizar/<int:id>', methods=['POST'])
@superuser_required
def atualizar_ponto(id):
    nome = request.form['nome']
    descricao = request.form['descricao']
    quantidade_pessoas = request.form['quantidade_pessoas']
    valor_pessoa = request.form['valor_pessoa']
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    with conectar_bd() as con:
        con.execute('UPDATE pontos SET nome=?, descricao=?, quantidade_pessoas=?, valor_pessoa=?, descricao_resumida=?, fotos1=?, fotos2=?, fotos3=?, categoria=? WHERE id=?', (nome, descricao, quantidade_pessoas, valor_pessoa, descricao_resumida, fotos1, fotos2, fotos3, categoria, id))
        con.commit()
    return redirect(url_for('listar_Ponto'))

@app.route('/excluir/<int:id>')
@superuser_required
def excluir_ponto(id):
    with conectar_bd() as con:
        con.execute('DELETE FROM pontos WHERE id = ?', (id,))
        con.commit()
    return redirect(url_for('listar_Ponto'))

@app.route('/listar_guias')
@superuser_required
def listar_Guia():
    with conectar_bd() as con:
        guias = con.execute('SELECT * FROM Guias').fetchall()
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
    telefone = request.form['telefone']
    instagram = request.form['instagram']
    foto = request.form['foto']
    with conectar_bd() as con:
        con.execute('INSERT INTO guias (nome, formacao, telefone, instagram, foto) VALUES (?,?,?,?,?)', (nome, formacao, telefone, instagram, foto))
        con.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/editar_guia/<int:id>')
@superuser_required
def editar_guia(id):
    with conectar_bd() as con:
        guia = con.execute('SELECT * FROM guias WHERE id = ?', (id,)).fetchone()
    return render_template('editar_guia.html', guia=guia)

@app.route('/atualizar_guia/<int:id>', methods=['POST'])
@superuser_required
def atualizar_guia(id):
    nome = request.form['nome']
    formacao = request.form['formacao']
    telefone = request.form['telefone']
    instagram = request.form['instagram']
    foto = request.form['foto']
    with conectar_bd() as con:
        con.execute('UPDATE guias SET nome=?, formacao=?, telefone=?, instagram=?, foto=? WHERE id=?', (nome, formacao, telefone, instagram, foto, id))
        con.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/excluir_guia/<int:id>')
@superuser_required
def excluir_guia(id):
    with conectar_bd() as con:
        con.execute('DELETE FROM guias WHERE id = ?', (id,))
        con.commit()
    return redirect(url_for('listar_Guia'))

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']
    
    with conectar_bd() as con:
        cursor = con.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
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
        cursor = con.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE email = ?', (email,))
        usuario_existente = cursor.fetchone()
        if usuario_existente:
            flash('E-mail já cadastrado. Tente outro e-mail.', 'error')
            return redirect(url_for('inserir_user'))  
        else:
            cursor.execute('INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)', (nome, email, senha))
            con.commit()
            flash('Cadastro realizado com sucesso!', 'success')
            return redirect(url_for('login'))

@app.route('/recuperar_senha', methods=['GET', 'POST'])
def recuperar_senha():
    if request.method == 'POST':
        if 'email' in request.form:
            email = request.form['email']
            with conectar_bd() as con:
                cursor = con.cursor()
                cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
                email_verificado = cursor.fetchone()
                if email_verificado:
                    codigo_recuperacao = secrets.randbelow(1000000)
                    while codigo_recuperacao < 100000:
                        codigo_recuperacao = secrets.randbelow(1000000)
                    
                    # Salvar o código de recuperação no banco de dados para verificação posterior
                    cursor.execute("UPDATE usuarios SET codigo_recuperacao = ? WHERE email = ?", (codigo_recuperacao, email))
                    con.commit()
                    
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
            with conectar_bd() as con:
                cursor = con.cursor()
                cursor.execute("SELECT * FROM usuarios WHERE codigo_recuperacao = ?", (codigo_usuario,))
                usuario = cursor.fetchone()
                if usuario:
                    senha = usuario[3]
                    flash(f'Código verificado com sucesso. Sua senha é {senha}.', 'success')
                    session.pop('codigo_enviado', None)
                    return redirect(url_for('recuperar_senha'))
                else:
                    flash('Código de recuperação inválido.', 'error')
    return render_template('recuperar_senha.html')


@app.route('/configurar_perfil', methods=['GET', 'POST'])
def exibir_perfil():
    usuario_id = session.get('usuario_logado')
    if usuario_id:
        with conectar_bd() as con:
            usuario = con.execute('SELECT * FROM usuarios WHERE id = ?', (usuario_id,)).fetchone()
        if usuario:
            return render_template('configurar_perfil.html', usuario=usuario)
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
        con.execute('UPDATE usuarios SET nome=?, email=?, senha=? WHERE id=?', (nome, email, senha, id))
        con.commit()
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