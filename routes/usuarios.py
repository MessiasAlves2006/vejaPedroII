from flask import Flask, Blueprint, render_template, session, flash, url_for, abort, request, app, redirect
from dotenv import load_dotenv
from flask_mail import Mail, Message
from functools import wraps
import smtplib
from email.mime.text import MIMEText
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
email_senha = os.environ['email_senha']
app.secret_key = chave


usuarios_route = Blueprint('usuarios', __name__)
app.secret_key = chave

def is_superuser(usuario_id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT is_superuser FROM usuarios WHERE id = %s', (usuario_id,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado['is_superuser'] == 1

def superuser_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        usuario_id = session.get('usuario_logado')
        if not usuario_id or not is_superuser(usuario_id):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@usuarios_route.route('/login')
def login():
    return render_template('login.html')

@usuarios_route.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if usuario and usuario['senha'] == senha:
        session['usuario_logado'] = usuario['id']
        return redirect(url_for('home.index'))
    else:
        flash('Credenciais incorretas. Tente novamente.', 'error')
        return render_template('login.html')

@usuarios_route.route('/cadastro_usuario')
def inserir_user():
    return render_template('cadastre-se.html')

@usuarios_route.route('/cadastro_usuario2', methods=['POST'])
def cadastrar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha'] 

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
    usuario_existente = cursor.fetchone()
    if usuario_existente:
        flash('E-mail já cadastrado. Tente outro e-mail.', 'error')
        return redirect(url_for('usuarios.inserir_user'))  
    else:
        insert_query = 'INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)'
        values = (nome, email, senha)
        cursor.execute(insert_query, values)
        conn.commit()
        cursor.close()
        conn.close()
        flash('Cadastro realizado com sucesso!', 'success')
        return redirect(url_for('usuarios.login'))

@usuarios_route.route('/configurar_perfil', methods=['GET', 'POST'])
def exibir_perfil():
    usuario_id = session.get('usuario_logado')
    if usuario_id:
        conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM usuarios WHERE id = %s', (usuario_id,))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        if usuario:
            return render_template('configurar_perfil.html', usuario=usuario, is_superuser=is_superuser(usuario_id))
        else:
            flash('Usuário não encontrado', 'error')
            return redirect(url_for('home.index'))
    else:
        return redirect(url_for('usuarios.login'))

@usuarios_route.route('/recuperar_senha', methods=['GET', 'POST'])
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

                corpo_email = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
                msg = MIMEText(corpo_email, 'html')
                msg['Subject'] = "Recuperação de Senha"
                msg['From'] = 'no-reply.vejapedroii@outlook.com'
                msg['To'] = email
                s = smtplib.SMTP('smtp-mail.outlook.com:587')
                s.starttls()
                s.login(msg['From'], email_senha)
                s.sendmail(msg['From'], msg['To'], msg.as_string().encode('utf-8'))
                s.quit()
                flash('Um e-mail foi enviado com o código de verificação.', 'info')
                session['codigo_enviado'] = True
                return redirect(url_for('usuarios.recuperar_senha'))

            else:
                flash('E-mail não encontrado.', 'error')

        elif 'codigo' in request.form:
            codigo_usuario = request.form['codigo']
            conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM usuarios WHERE codigo_recuperacao = %s", (codigo_usuario,))
            usuario = cursor.fetchone()
            cursor.close()
            conn.close()
            if usuario:
                senha = usuario[3]
                flash(f'Código verificado com sucesso. Sua senha é {senha}.', 'success')
                session.pop('codigo_enviado', None)
                return redirect(url_for('usuarios.recuperar_senha'))
            else:
                flash('Código de recuperação inválido.', 'danger')
    return render_template('recuperar_senha.html')

@usuarios_route.route('/atualizar_usuario/<int:id>', methods=['POST'])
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
    return redirect(url_for('usuarios.exibir_perfil'))

@usuarios_route.route('/logout')
def logout():
    if 'usuario_logado' in session:
        session.pop('usuario_logado', None)
        flash('Você saiu com sucesso.', 'info')
        return redirect(url_for('home.index'))
    else:
        flash('Você não está logado.', 'error')
    return redirect(url_for('usuarios.login'))

if __name__ == '__main__':
    app.run(debug=True)