from flask import Blueprint, render_template, url_for, request, redirect
from dotenv import load_dotenv
from functools import wraps
import mysql.connector
import secrets
import string
import os
from routes.usuarios import superuser_required

guias_route = Blueprint('guias', __name__)

load_dotenv()  
host = os.environ['host']
user = os.environ['user']
password = os.environ['password']
database = os.environ['database']

def obter_guias():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM guias')
    guias = cursor.fetchall()
    cursor.close()
    conn.close()
    return guias

def selecionando_guia(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM guias WHERE id = %s', (id,))
    guia = cursor.fetchone()
    cursor.close()
    conn.close()
    return guia

@guias_route.route('/listar_guias')
@superuser_required
def listar_Guia(): 
    guias = obter_guias()
    return render_template('listar_guia.html', guias=guias)

@guias_route.route('/adicionar_guias')
@superuser_required
def inserir_guia():
    return render_template('cadastrar_guia.html')

@guias_route.route('/adicionar_guias2', methods=['POST'])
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
    return redirect(url_for('guias.listar_Guia'))

@guias_route.route('/editar_guia/<int:id>')
@superuser_required
def editar_guia(id):
    guia = selecionando_guia(id)
    return render_template('editar_guia.html', guia=guia)

@guias_route.route('/atualizar_guia/<int:id>', methods=['POST'])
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
            foto = %s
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
    return redirect(url_for('guias.listar_Guia'))

@guias_route.route('/excluir_guia/<int:id>')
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
    return redirect(url_for('guias.listar_Guia'))

if __name__ == '__main__':
    app.run(debug=True)