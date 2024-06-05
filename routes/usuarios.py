from flask import Blueprint, render_template

usuarios_route = Blueprint('usuarios', __name__)

chave = os.environ['chave']
email = os.environ['email']
email_senha = os.environ['email_senha']

app.config['SECRET_KEY'] = chave
app.config['MAIL_SERVER'] = 'smtp-mail.outlook.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = email
app.config['MAIL_PASSWORD'] = email_senha
app.config['MAIL_DEFAULT_SENDER'] = email
mail = Mail(app)
app.secret_key = chave

def is_superuser(usuario_id):
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT is_superuser FROM usuarios WHERE id = %s', (usuario_id,))
    resultado = cursor.fetchone()
    cursor.close()
    conn.close()
    return resultado and resultado[0] == 1

def superuser_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        usuario_id = session.get('usuario_logado')
        if not usuario_id or not is_superuser(usuario_id):
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

@usuarios_route.route('/login')
def login():
    return render_template('login.html')

@usuarios_route.route('/login_usuario2', methods=['POST'])
def login_usuario():
    email = request.form['email']
    senha = request.form['senha']

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
    usuario = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if usuario and usuario[3] == senha:
        session['usuario_logado'] = usuario[0]
        return redirect(url_for('index'))
    else:
        flash('Credenciais incorretas. Tente novamente.', 'error')
        return render_template('login.html')

@usuarios_route.route('/cadastro_usuario')
def inserir_user():
    return render_template('cadastre-se.html')

@usuarios_route.route('/cadastro_usuario2', methods=['POST'])
def cadastrar_usuario():
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha'] 

    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM usuarios WHERE email = %s', (email,))
    usuario_existente = cursor.fetchone()
    if usuario_existente:
        flash('E-mail já cadastrado. Tente outro e-mail.', 'error')
        return redirect(url_for('inserir_user'))  
    else:
        insert_query = 'INSERT INTO usuarios (nome, email, senha) VALUES (%s, %s, %s)'
        values = (nome, email, senha)
        cursor.execute(insert_query, values)
        conn.commit()
        cursor.close()
        conn.close()
        flash('Cadastro realizado com sucesso!', 'success')
        return redirect(url_for('login'))

@usuarios_route.route('/recuperar_senha', methods=['GET', 'POST'])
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

                msg = Message('Recuperação de Senha', sender='no-reply.vejapedroii@outlook.com', recipients=[email])
                msg.html = render_template('email_recuperacao_senha.html', codigo=codigo_recuperacao)
                
                mail.send(msg)
                flash('Um e-mail foi enviado com o código de verificação.', 'info')
                session['codigo_enviado'] = True 
                return redirect(url_for('recuperar_senha'))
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
                return redirect(url_for('recuperar_senha'))
            else:
                flash('Código de recuperação inválido.', 'danger')
    return render_template('recuperar_senha.html')

@usuarios_route.route('/configurar_perfil', methods=['GET', 'POST'])
def exibir_perfil():
    usuario_id = session.get('usuario_logado')
    if usuario_id:
        conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM usuarios WHERE id = %s', (usuario_id,))
        usuario = cursor.fetchone()
        cursor.close()
        conn.close()
        if usuario:
            return render_template('configurar_perfil.html', usuario=usuario, is_superuser=is_superuser(usuario_id))
        else:
            flash('Usuário não encontrado', 'error')
            return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))

@usuarios_route.route('/atualizar_usuario/<int:id>', methods=['POST'])
def atualizar_usuario(id):
    nome = request.form['nome']
    email = request.form['email']
    senha = request.form['senha']
    conn = mysql.connector.connect(host=host, user=user, password=password, database=database)
    cursor = conn.cursor()
    query = """
        UPDATE usuarios
        SET nome = %s,
            email = %s,
            senha = %s
        WHERE id = %s
    """
    values = (
        nome, email, senha, id
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()
    flash('Credenciais alterado com sucesso', 'info')
    return redirect(url_for('exibir_perfil'))

@usuarios_route.route('/logout')
def logout():
    if 'usuario_logado' in session:
        session.pop('usuario_logado', None)
        flash('Você saiu com sucesso.', 'info')
        return redirect(url_for('index'))
    else:
        flash('Você não está logado.', 'error')
    return redirect(url_for('login'))
