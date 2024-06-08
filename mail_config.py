from flask import Flask
from flask_mail import Mail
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
config['MAIL_DEFAULT_SENDER'] = email
mail = Mail()
app.secret_key = chave

if __name__ == '__main__':
    app.run(debug=True)