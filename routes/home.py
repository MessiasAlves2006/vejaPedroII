from flask import Blueprint, render_template, flash, url_for, request, redirect, jsonify
from .pontos import pesquisar_ponto, selecionando_ponto, filtrando_pontos, pontos_pg_inicial

home_route = Blueprint('home', __name__)

@home_route.route('/')
def index():
    pontos_inicial = pontos_pg_inicial()
    ponto = pontos_inicial['pontos']
    return render_template('index.html', pontos=ponto)

@home_route.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar'].upper()
    resultado = pesquisar_ponto(pesquisa)
    if resultado:
        return redirect(url_for('home.exibir_ponto', nome=resultado['nome']))
    else:
        flash('Nenhum resultado encontrado para sua pesquisa.')
        return redirect(url_for('home.index'))

@home_route.route('/explorer')
def explorer():
    pontos_filtrados = filtrando_pontos()
    cachoeiras = pontos_filtrados['Cachoeiras']
    mirantes_paisagens = pontos_filtrados['Mirantes e Paisagens']
    historico_cultural = pontos_filtrados['Histórico e Cultural']
    return render_template('explorer.html', cachoeiras=cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural) 

@home_route.route('/ponto/<string:nome>')
def exibir_ponto(nome):
    ponto = selecionando_ponto(nome)
    return render_template('ponto.html', ponto=ponto)

@home_route.route('/ponto/json/<string:nome>')
def criar_json(nome):
    ponto = selecionando_ponto(nome)  # Assumindo que essa função retorna um dicionário
    if ponto:
        ponto = dict(ponto)
        return jsonify({"sucess":True, "ponto": ponto})
    else:
        
        return jsonify({}), 404  # Retorna um JSON vazio e um status 404 se o ponto não for encontrado


@home_route.route('/aboutUs')
def sobreNos():
    return render_template('sobreNos.html')

@home_route.route('/acontur')
def acontur():
    return render_template('acontur.html')

if __name__ == '__main__':
    app.run(debug=True)