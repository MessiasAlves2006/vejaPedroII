from flask import Blueprint, render_template

pontos_route = Blueprint('pontos', __name__)

@pontos_route.route('/')
def index():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('index.html', pontos=pontos)

@pontos_route.route('/search', methods=['POST'])
def search():
    pesquisa = request.form['pesquisar'].upper()
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM pontos WHERE UPPER(nome) = %s', (pesquisa,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    if resultado:
        return redirect(url_for('exibir_ponto', id=resultado[0]))
    else:
        flash('Nenhum resultado encontrado para sua pesquisa.')
        return redirect(url_for('index'))

@pontos_route.route('/explorer')
def explorer():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    cachoeiras = [ponto for ponto in pontos if ponto[11] == "Cachoeiras"]
    mirantes_paisagens = [ponto for ponto in pontos if ponto[11] == "Mirantes e Paisagens"]
    historico_cultural = [ponto for ponto in pontos if ponto[11] == "Histórico e Cultural"]
    return render_template('explorer.html', cachoeiras=cachoeiras, mirantes_paisagens=mirantes_paisagens, historico_cultural=historico_cultural) 

@pontos_route.route('/ponto/<int:id>')
def exibir_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos WHERE id = %s', (id,))
    ponto = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('ponto.html', ponto=ponto)

@pontos_route.route('/listar')
@superuser_required
def listar_Ponto():
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos')
    pontos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('listar_ponto.html', pontos=pontos)

@pontos_route.route('/adicionar')
@superuser_required
def inserir_dado():                   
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
    valor_acima_dez_pessoas = str((valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    insert_query = 'INSERT INTO pontos (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)'
    values = (nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas, valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida, fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia)
    cursor.execute(insert_query, values)
    conn.commit()
    cursor.close()
    conn.close
    return redirect(url_for('listar_Ponto'))

@pontos_route.route('/editar/<int:id>')
@superuser_required
def editar_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM pontos WHERE id = %s', (id,))
    ponto = cursor.fetchone()
    cursor.close()
    conn.close()
    return render_template('editar_ponto.html', ponto=ponto)

@pontos_route.route('/atualizar/<int:id>', methods=['POST'])
@superuser_required
def atualizar_ponto(id):
    nome = request.form['nome']
    descricao = request.form['descricao']
    valor_uma_pessoa = request.form['valor_uma_pessoa']
    valor_duas_cinco_pessoas = request.form['valor_duas_cinco_pessoas']
    valor_seis_dez_pessoas = request.form['valor_seis_dez_pessoas']
    valor_acima_dez = float(valor_seis_dez_pessoas)
    valor_acima_dez_pessoas = str((valor_acima_dez * 0.1))
    descricao_resumida = request.form['descricao_resumida']
    fotos1 = request.form['fotos1']
    fotos2 = request.form['fotos2']
    fotos3 = request.form['fotos3']
    categoria = request.form['categoria']
    grau_dificuldade = request.form['grau_dificuldade']
    distancia = request.form['distancia']
    
    query = """
        UPDATE pontos
        SET nome = %s,
            descricao = %s,
            valor_uma_pessoa = %s,
            valor_duas_cinco_pessoas = %s,
            valor_seis_dez_pessoas = %s,
            valor_acima_dez_pessoas = %s,
            descricao_resumida = %s,
            fotos1 = %s,
            fotos2 = %s,
            fotos3 = %s,
            categoria = %s,
            grau_dificuldade = %s,
            distancia = %s
        WHERE id = %s
    """
    values = (
        nome, descricao, valor_uma_pessoa, valor_duas_cinco_pessoas,
        valor_seis_dez_pessoas, valor_acima_dez_pessoas, descricao_resumida,
        fotos1, fotos2, fotos3, categoria, grau_dificuldade, distancia, id
    )
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Ponto'))

@pontos_route.route('/excluir/<int:id>')
@superuser_required
def excluir_ponto(id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    delete_query = 'DELETE FROM pontos WHERE id = %s'
    value_to_delete = (id,)
    cursor.execute(delete_query, value_to_delete)
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('listar_Ponto'))
