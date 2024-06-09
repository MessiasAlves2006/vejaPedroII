from flask import Flask, render_template
from flask_mail import Mail, Message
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

email_verificado = 'messiasalvesdesousa098@gmail.com'

def enviar_email(codigo_recuperacao):
    msg= Message('Recuperação de Senha', sender='no-reply.vejapedroii@outlook.com', recipients=[email_verificado])
    msg.html = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
    
    mail.send(msg)

if __name__ == '__main__':
    app.run(debug=True)