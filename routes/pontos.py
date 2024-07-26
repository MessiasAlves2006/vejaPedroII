from flask import Blueprint, render_template, url_for, request, redirect, jsonify
from functools import wraps
import secrets
import string
import sqlite3
from routes.usuarios import superuser_required

pontos_route = Blueprint('pontos', __name__)

def obter_pontos():
    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    conn.close()
    return pontos

def pesquisar_ponto(pesquisa):
    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT nome FROM pontos WHERE UPPER(nome) = ?', (pesquisa,))
    resultado = cursor.fetchone()
    conn.close()
    return resultado

def selecionando_ponto(nome):
    conn = sqlite3.connect('vejap2.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos WHERE nome = ?', (nome,))
    ponto = cursor.fetchone()
    conn.close()
    return ponto

def filtrando_pontos():
    pontos = obter_pontos()
    cachoeiras = [ponto for ponto in pontos if ponto['categoria'] == "Cachoeiras"]
    mirantes_paisagens = [ponto for ponto in pontos if ponto['categoria'] == "Mirantes e Paisagens"]
    historico_cultural = [ponto for ponto in pontos if ponto['categoria'] == "Histórico e Cultural"]
    pontos_filtrados = {
        'Cachoeiras': cachoeiras,
        'Mirantes e Paisagens': mirantes_paisagens,
        'Histórico e Cultural': historico_cultural
    }
    return pontos_filtrados

def pontos_pg_inicial():
    pontos = obter_pontos()
    ponto = [ponto for ponto in pontos if float(ponto['valor_uma_pessoa']) >= 120.00]
    pontos_inicial = {
        'pontos': ponto
    }
    return pontos_inicial

@pontos_route.route('/listar')
@superuser_required
def listar_Ponto():
    pontos = obter_pontos()
    return render_template('listar_ponto.html', pontos=pontos)

@pontos_route.route('/adicionar')
@superuser_required
def inserir_ponto():                   
    return render_template('cadastrar_ponto.html')

@pontos_route.route('/adicionar2', methods=['POST'])
@superuser_required
def adicionar_ponto():
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez = float(valor_seis_dez_pessoas)
    valor_acima_dez_pessoas = str('{0:.2f}'.format(valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']

    conn = sqlite3.connect('vejap2.db')
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO pontos (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia))
    conn.commit()
    conn.close
    return redirect(url_for('pontos.listar_Ponto'))

@pontos_route.route('/editar/<string:nome>')
@superuser_required
def editar_ponto(nome):
    ponto = selecionando_ponto(nome)
    return render_template('editar_ponto.html', ponto=ponto)

@pontos_route.route('/atualizar/<string:nome>', methods=['POST'])
@superuser_required
def atualizar_ponto(nome):
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez = float(valor_seis_dez_pessoas)
    valor_acima_dez_pessoas = str('{0:.2f}'.format(valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']
    
    conn = sqlite3.connect('vejap2.db')
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE pontos
        SET nome = ?,
            descricao = ?,
            valor_uma_pessoa = ?,
            valor_duas_cinco_pessoas = ?,
            valor_seis_dez_pessoas = ?,
            valor_acima_dez_pessoas = ?,
            descricao_resumida = ?,
            fotos1 = ?,
            fotos2 = ?,
            fotos3 = ?,
            categoria = ?,
            grau_dificuldade = ?,
            distancia = ?
        WHERE nome = ?;
    """,(
        nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas,
        valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida,
        fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia, nome
    ))
    conn.commit()
    conn.close()
    return redirect(url_for('pontos.listar_Ponto'))

@pontos_route.route('/excluir/<string:nome>')
@superuser_required
def excluir_ponto(nome):
    conn = sqlite3.connect('vejap2.db')
    cursor = conn.cursor()
    cursor.execute("""
        DELETE FROM pontos
        WHERE id = ?;
    """, (nome,))
    conn.commit()
    conn.close()
    return redirect(url_for('listar_Ponto'))

if __name__ == '__main__':
    app.run(debug=True)