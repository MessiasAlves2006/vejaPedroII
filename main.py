from flask import Flask, request, redirect, url_for, session, flash, abort
from flask_mail import Mail, Message
from functools import wraps
from dotenv import load_dotenv
import mysql.connector
import secrets
import string
import os

from routes.pontos import pontos_route
from routes.pontos import guias_route
from routes.pontos import usuarios_route

load_dotenv()  
host = os.environ['host']
user = os.environ['user']
password = os.environ['password']
database = os.environ['database']

app= Flask(__name__)

app.register_blueprint(pontos_route)
app.register_blueprint(guias_route)
app.register_blueprint(usuarios_route)

if __name__ == '__main__':
    app.run(debug=True)