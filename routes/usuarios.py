from flask import Flask, Blueprint, render_template, session, flash, url_for, abort, request, app, redirect
from dotenv import load_dotenv
from functools import wraps
import smtplib
from email.mime.text import MIMEText
import hashlib
import secrets
import string
import os
import sqlite3

load_dotenv()
chave = os.environ['chave']
token = os.environ['token']
email_senha = os.environ['email_senha']
app.secret_key = chave


usuarios_route = Blueprint('usuarios', __name__)
app.secret_key = chave

def is_superuser(usuario_id):
    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT is_superuser FROM usuarios WHERE id = ?', (usuario_id,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado['is_superuser'] == token

def superuser_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        usuario_id = session.get('usuario_logado')
        if not usuario_id or not is_superuser(usuario_id):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

def gerar_hash_senha(senha):
    hasher = hashlib.sha256()
    hasher.update(senha.encode('utf-8'))
    senha_hash = hasher.hexdigest()
    return senha_hash

@usuarios_route.route('/login')
def login():
    return render_template('login.html')

@usuarios_route.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']
    hash_senha = gerar_hash_senha(senha)

    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
    usuario = cursor.fetchone()
    conn.close()
    
    if usuario and usuario['senha'] == hash_senha:
        session['usuario_logado'] = usuario['id']
        return redirect(url_for('home.index'))
    else:
        flash('Credenciais incorretas. Tente novamente.', 'dark')
        return render_template('login.html')

@usuarios_route.route('/cadastro_usuario')
def inserir_user():
    return render_template('cadastre-se.html')

@usuarios_route.route('/cadastro_usuario2', methods=['POST'])
def cadastrar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha']
    hash_senha = gerar_hash_senha(senha)

    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE email = ?', (email,))
    usuario_existente = cursor.fetchone()
    if usuario_existente:
        flash('E-mail já cadastrado. Tente outro e-mail.', 'danger')
        return redirect(url_for('usuarios.inserir_user'))  
    else:
        cursor.execute("""
            INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)
        """, (nome, email, hash_senha))
        conn.commit()
        conn.close()
        flash('Cadastro realizado com sucesso!', 'success')
        return redirect(url_for('usuarios.login'))

@usuarios_route.route('/configurar_perfil', methods=['GET', 'POST'])
def exibir_perfil():
    usuario_id = session.get('usuario_logado')
    if usuario_id:
        conn = sqlite3.connect('vejap2.db')
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE id = ?', (usuario_id,))
        usuario = cursor.fetchone()
        conn.close()
        if usuario:
            return render_template('configurar_perfil.html', usuario=usuario, is_superuser=is_superuser(usuario_id))
        else:
            flash('Usuário não encontrado', 'danger')
            return redirect(url_for('home.index'))
    else:
        return redirect(url_for('usuarios.login'))

@usuarios_route.route('/recuperar_senha', methods=['GET', 'POST'])
def recuperar_senha():
    def enviar_email_recuperacao(email, codigo_recuperacao):
        corpo_email = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
        msg = MIMEText(corpo_email, 'html')
        msg['Subject'] = "Recuperação de Senha"
        msg['From'] = 'no-reply.vejapedroii@outlook.com'
        msg['To'] = email
        with smtplib.SMTP('smtp-mail.outlook.com', 587) as s:
            s.starttls()
            s.login(msg['From'], os.getenv('email_senha'))
            s.sendmail(msg['From'], msg['To'], msg.as_string().encode('utf-8'))

    def gerar_codigo_recuperacao():
        codigo_recuperacao = secrets.randbelow(1000000)
        while codigo_recuperacao < 100000:
            codigo_recuperacao = secrets.randbelow(1000000)
        return codigo_recuperacao

    def obter_usuario_por_email(email):
        conn = sqlite3.connect('vejap2.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email = ?", (email,))
        usuario = cursor.fetchone()
        conn.close()
        return usuario

    def atualizar_codigo_recuperacao(email, codigo_recuperacao):
        conn = sqlite3.connect('vejap2.db')
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE usuarios
            SET codigo_recuperacao = ?
            WHERE email = ?;
        """, (codigo_recuperacao, email))
        conn.commit()
        conn.close()

    def obter_usuario_por_codigo(codigo_recuperacao):
        conn = sqlite3.connect('vejap2.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE codigo_recuperacao = ?", (codigo_recuperacao,))
        usuario = cursor.fetchone()
        conn.close()
        return usuario

    def atualizar_senha_usuario(usuario_id, hash_senha):
        conn = sqlite3.connect('vejap2.db')
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE usuarios
            SET senha = ?
            WHERE id = ?;
        """, (hash_senha, usuario_id))
        conn.commit()
        conn.close()

    if request.method == 'POST':
        if 'email' in request.form:
            email = request.form['email']
            usuario = obter_usuario_por_email(email)
            if usuario:
                codigo_recuperacao = gerar_codigo_recuperacao()
                atualizar_codigo_recuperacao(email, codigo_recuperacao)
                enviar_email_recuperacao(email, codigo_recuperacao)
                flash('Um e-mail foi enviado com o código de verificação.', 'info')
                session['codigo_enviado'] = True
                return redirect(url_for('usuarios.recuperar_senha'))
            else:
                flash('E-mail não encontrado.', 'danger')

        elif 'codigo' in request.form:
            codigo_usuario = request.form['codigo']
            usuario = obter_usuario_por_codigo(codigo_usuario)
            if usuario:
                flash('Código verificado com sucesso. Crie uma nova senha.', 'success')
                session['alterando_senha'] = True
                session.pop('codigo_enviado', None)
                session['codigo_usuario'] = codigo_usuario
            else:
                flash('Código de recuperação inválido.', 'danger')

        elif 'novaSenha' in request.form:
            senha = request.form['novaSenha']
            hash_senha = gerar_hash_senha(senha)  # Certifique-se de ter essa função implementada
            codigo_usuario = session.get('codigo_usuario')
            usuario = obter_usuario_por_codigo(codigo_usuario)
            if usuario:
                atualizar_senha_usuario(usuario[0], hash_senha)
                session.pop('alterando_senha', None)
                flash('Credenciais alteradas com sucesso', 'info')
                session.pop('codigo_usuario', None)
                return render_template('login.html')
            else:
                flash('Erro ao atualizar a senha.', 'danger')

    return render_template('recuperar_senha.html')

@usuarios_route.route('/atualizar_usuario/<int:id>', methods=['POST'])
def atualizar_usuario(id):
    nome = request.form['nome']
    email = request.form['email']

    conn = sqlite3.connect('vejap2.db')
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE usuarios
        SET nome = ?,
            email = ?
        WHERE id = ?;
    """, (nome, email, id))
    conn.commit()
    conn.close()
    flash('Credenciais alterado com sucesso', 'info')
    return redirect(url_for('usuarios.exibir_perfil'))

@usuarios_route.route('/logout')
def logout():
    if 'usuario_logado' in session:
        session.pop('usuario_logado', None)
        flash('Você saiu com sucesso.', 'info')
        return redirect(url_for('home.index'))
    else:
        flash('Você não está logado.', 'danger')
    return redirect(url_for('usuarios.login'))

if __name__ == '__main__':
    app.run(debug=True)