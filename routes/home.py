from flask import Blueprint, render_template, flash, url_for, request, redirect
from .pontos import pesquisar_ponto, selecionando_ponto, filtrando_pontos
from .guias import obter_guias

home_route = Blueprint('home', __name__)

@home_route.route('/')
def index():
    pontos_filtrados = filtrando_pontos()
    cachoeiras = pontos_filtrados['Cachoeiras']
    mirantes_paisagens = pontos_filtrados['Mirantes e Paisagens']
    historico_cultural = pontos_filtrados['Histórico e Cultural']
    return render_template('index.html', cachoeiras=cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural)

@home_route.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar'].upper()
    resultado = pesquisar_ponto(pesquisa)
    if resultado:
        return redirect(url_for('home.exibir_ponto', id=resultado['id']))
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

@home_route.route('/ponto/<int:id>')
def exibir_ponto(id):
    ponto = selecionando_ponto(id)
    return render_template('ponto.html', ponto=ponto)

@home_route.route('/guias')
def guias():
    guias = obter_guias()
    return render_template('guias.html', guias=guias)

if __name__ == '__main__':
    app.run(debug=True)