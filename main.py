from flask import Flask
from flask_mail import Mail
from routes.home import home_route
from routes.usuarios import usuarios_route, recuperar_senha
from routes.pontos import pontos_route
from routes.guias import guias_route
from dotenv import load_dotenv
import os

load_dotenv()
chave = os.environ['chave']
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

app.register_blueprint(home_route)
app.register_blueprint(usuarios_route)
app.register_blueprint(pontos_route)
app.register_blueprint(guias_route)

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
                
                msg = Message('Recuperação de Senha', sender='no-reply.vejapedroii@outlook.com', recipients=email_verificado)
                msg.html = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
                mail.send(msg)
                flash('Um e-mail foi enviado com o código de verificação.', 'info')
                session['codigo_enviado'] = True
                return redirect(url_for('usuarios.recuperar_senha'))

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
                return redirect(url_for('usuarios.recuperar_senha'))
            else:
                flash('Código de recuperação inválido.', 'danger')
    return render_template('recuperar_senha.html')


if __name__ == '__main__':
    app.run(debug=True)