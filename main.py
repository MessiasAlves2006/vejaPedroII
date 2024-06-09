from flask import Flask
from routes.home import home_route
from routes.usuarios import usuarios_route, recuperar_senha
from routes.pontos import pontos_route
from routes.guias import guias_route
from dotenv import load_dotenv
import os

load_dotenv()
chave = os.environ['chave']

app= Flask(__name__)
app.secret_key = chave

app.register_blueprint(home_route)
app.register_blueprint(usuarios_route, url_prefix="/usuario")
app.register_blueprint(pontos_route, url_prefix="/pontos")
app.register_blueprint(guias_route, url_prefix="/guias")

if __name__ == '__main__':
    app.run(debug=True)