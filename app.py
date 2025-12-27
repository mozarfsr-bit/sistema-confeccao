from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from config import Config
from models import db, User, TipoServico, Prestador, OrdemServico, LogAtividade
from forms import LoginForm, UserForm, TipoServicoForm, PrestadorForm, OrdemServicoForm
import os
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # --- CORREÇÃO DE URL DO BANCO (RENDER) ---
    database_url = os.getenv('DATABASE_URL')
    if database_url and database_url.startswith("postgres://"):
        app.config['SQLALCHEMY_DATABASE_URI'] = database_url.replace("postgres://", "postgresql://", 1)
    
    # Inicializar extensões
    db.init_app(app)
    
    # Configurar Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Você precisa fazer login para acessar esta página.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # --- CORREÇÃO: CRIAR TABELAS E ADMIN AQUI DENTRO ---
    # Isso garante que o Render execute essa parte ao iniciar
    with app.app_context():
        db.create_all()
        
        # Criar usuário administrador padrão se não existir
        try:
            admin = User.query.filter_by(username='admin').first()
            if not admin:
                admin = User(
                    username='admin',
                    email='admin@optmiza.com',
                    nome_completo='Administrador do Sistema'
                )
                admin.set_password('admin123')
                db.session.add(admin)
                db.session.commit()
                print(">>> Usuário administrador criado: admin/admin123")
        except Exception as e:
            print(f">>> Erro ao verificar admin (pode ser ignorado na primeira execução): {e}")

    return app

app = create_app()

def log_activity(acao, tabela, registro_id=None, detalhes=None):
    """Registra atividade do usuário para auditoria"""
    if current_user.is_authenticated:
        log = LogAtividade(
            usuario_id=current_user.id,
            acao=acao,
            tabela=tabela,
            registro_id=registro_id,
            detalhes=detalhes,
            ip_address=request.remote_addr
        )
        db.session.add(log)
        db.session.commit()

# Rotas de autenticação
@app.route('/')
def index():
    if current_user.is_authenticated:
        # Buscar estatísticas para o dashboard
        tipos_count = TipoServico.query.filter_by(ativo=True).count()
        prestadores_count = Prestador.query.filter_by(ativo=True).count()
        ordens_total = OrdemServico.query.count()
        ordens_pendentes = OrdemServico.query.filter(
            OrdemServico.status.in_(['Criada', 'Em Andamento'])
        ).count()
        
        return render_template('dashboard.html', 
                             tipos_count=tipos_count,
                             prestadores_count=prestadores_count,
                             ordens_total=ordens_total,
                             ordens_pendentes=ordens_pendentes)
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data) and user.ativo:
            login_user(user, remember=form.remember_me.data)
            log_activity('LOGIN', 'User', user.id, f'Login realizado por {user.username}')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        flash('Usuário ou senha inválidos.', 'danger')
    
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    log_activity('LOGOUT', 'User', current_user.id, f'Logout realizado por {current_user.username}')
    logout_user()
    flash('Logout realizado com sucesso!', 'info')
    return redirect(url_for('login'))

# Rotas para Tipos de Serviço
@app.route('/tipos-servico')
@login_required
def tipos_servico():
    tipos = TipoServico.query.filter_by(ativo=True).all()
    return render_template('tipos_servico/lista.html', tipos=tipos)

@app.route('/tipos-servico/novo', methods=['GET', 'POST'])
@login_required
def novo_tipo_servico():
    form = TipoServicoForm()
    if form.validate_on_submit():
        tipo = TipoServico(
            nome=form.nome.data,
            descricao=form.descricao.data,
            ativo=form.ativo.data,
            created_by=current_user.id
        )
        db.session.add(tipo)
        db.session.commit()
        log_activity('CREATE', 'TipoServico', tipo.id, f'Tipo de serviço {tipo.nome} criado')
        flash(f'Tipo de serviço "{tipo.nome}" criado com sucesso!', 'success')
        return redirect(url_for('tipos_servico'))
    
    return render_template('tipos_servico/form.html', form=form, title='Novo Tipo de Serviço')

@app.route('/tipos-servico/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_tipo_servico(id):
    tipo = TipoServico.query.get_or_404(id)
    form = TipoServicoForm(obj=tipo)
    
    if form.validate_on_submit():
        tipo.nome = form.nome.data
        tipo.descricao = form.descricao.data
        tipo.ativo = form.ativo.data
        tipo.updated_by = current_user.id
        db.session.commit()
        log_activity('UPDATE', 'TipoServico', tipo.id, f'Tipo de serviço {tipo.nome} atualizado')
        flash(f'Tipo de serviço "{tipo.nome}" atualizado com sucesso!', 'success')
        return redirect(url_for('tipos_servico'))
    
    return render_template('tipos_servico/form.html', form=form, title='Editar Tipo de Serviço')

# Rotas para Prestadores
@app.route('/prestadores')
@login_required
def prestadores():
    prestadores_lista = Prestador.query.filter_by(ativo=True).all()
    return render_template('prestadores/lista.html', prestadores=prestadores_lista)

@app.route('/prestadores/novo', methods=['GET', 'POST'])
@login_required
def novo_prestador():
    form = PrestadorForm()
    if form.validate_on_submit():
        prestador = Prestador(
            nome=form.nome.data,
            email=form.email.data,
            telefone=form.telefone.data,
            endereco=form.endereco.data,
            cidade=form.cidade.data,
            estado=form.estado.data,
            cep=form.cep.data,
            cnpj_cpf=form.cnpj_cpf.data,
            especialidades=form.especialidades.data,
            observacoes=form.observacoes.data,
            ativo=form.ativo.data,
            created_by=current_user.id
        )
        db.session.add(prestador)
        db.session.commit()
        log_activity('CREATE', 'Prestador', prestador.id, f'Prestador {prestador.nome} criado')
        flash(f'Prestador "{prestador.nome}" criado com sucesso!', 'success')
        return redirect(url_for('prestadores'))
    
    return render_template('prestadores/form.html', form=form, title='Novo Prestador')

@app.route('/prestadores/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_prestador(id):
    prestador = Prestador.query.get_or_404(id)
    form = PrestadorForm(obj=prestador)
    
    if form.validate_on_submit():
        prestador.nome = form.nome.data
        prestador.email = form.email.data
        prestador.telefone = form.telefone.data
        prestador.endereco = form.endereco.data
        prestador.cidade = form.cidade.data
        prestador.estado = form.estado.data
        prestador.cep = form.cep.data
        prestador.cnpj_cpf = form.cnpj_cpf.data
        prestador.especialidades = form.especialidades.data
        prestador.observacoes = form.observacoes.data
        prestador.ativo = form.ativo.data
        prestador.updated_by = current_user.id
        db.session.commit()
        log_activity('UPDATE', 'Prestador', prestador.id, f'Prestador {prestador.nome} atualizado')
        flash(f'Prestador "{prestador.nome}" atualizado com sucesso!', 'success')
        return redirect(url_for('prestadores'))
    
    return render_template('prestadores/form.html', form=form, title='Editar Prestador')

# Rotas para Ordens de Serviço
@app.route('/ordens-servico')
@login_required
def ordens_servico():
    ordens = OrdemServico.query.all()
    return render_template('ordens_servico/lista.html', ordens=ordens)

@app.route('/ordens-servico/nova', methods=['GET', 'POST'])
@login_required
def nova_ordem_servico():
    form = OrdemServicoForm()
    
    # Preencher opções de tipo de serviço e prestador
    tipos_servico = TipoServico.query.filter_by(ativo=True).all()
    prestadores_lista = Prestador.query.filter_by(ativo=True).all()
    
    form.tipo_servico_id.choices = [(0, 'Selecione um tipo de serviço...')] + [(t.id, t.nome) for t in tipos_servico]
    form.prestador_id.choices = [(0, 'Selecione um prestador...')] + [(p.id, p.nome) for p in prestadores_lista]
    
    if form.validate_on_submit():
        # Calcular valor total
        valor_total = (form.valor_unitario.data or 0) * form.quantidade.data
        
        ordem = OrdemServico(
            numero_ordem=form.numero_ordem.data,
            descricao=form.descricao.data,
            quantidade=form.quantidade.data,
            valor_unitario=form.valor_unitario.data,
            valor_total=valor_total,
            data_entrega=form.data_entrega.data,
            prioridade=form.prioridade.data,
            status=form.status.data,
            tipo_servico_id=form.tipo_servico_id.data,
            prestador_id=form.prestador_id.data,
            observacoes=form.observacoes.data,
            created_by=current_user.id
        )
        db.session.add(ordem)
        db.session.commit()
        log_activity('CREATE', 'OrdemServico', ordem.id, f'Ordem de serviço {ordem.numero_ordem} criada')
        flash(f'Ordem de serviço "{ordem.numero_ordem}" criada com sucesso!', 'success')
        return redirect(url_for('ordens_servico'))
    
    return render_template('ordens_servico/form.html', form=form, title='Nova Ordem de Serviço')

@app.route('/ordens-servico/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_ordem_servico(id):
    ordem = OrdemServico.query.get_or_404(id)
    form = OrdemServicoForm(obj=ordem)
    
    # Preencher opções de tipo de serviço e prestador
    tipos_servico = TipoServico.query.filter_by(ativo=True).all()
    prestadores_lista = Prestador.query.filter_by(ativo=True).all()
    
    form.tipo_servico_id.choices = [(t.id, t.nome) for t in tipos_servico]
    form.prestador_id.choices = [(p.id, p.nome) for p in prestadores_lista]
    
    if form.validate_on_submit():
        # Calcular valor total
        valor_total = (form.valor_unitario.data or 0) * form.quantidade.data
        
        ordem.numero_ordem = form.numero_ordem.data
        ordem.descricao = form.descricao.data
        ordem.quantidade = form.quantidade.data
        ordem.valor_unitario = form.valor_unitario.data
        ordem.valor_total = valor_total
        ordem.data_entrega = form.data_entrega.data
        ordem.prioridade = form.prioridade.data
        ordem.status = form.status.data
        ordem.tipo_servico_id = form.tipo_servico_id.data
        ordem.prestador_id = form.prestador_id.data
        ordem.observacoes = form.observacoes.data
        ordem.updated_by = current_user.id
        
        db.session.commit()
        log_activity('UPDATE', 'OrdemServico', ordem.id, f'Ordem de serviço {ordem.numero_ordem} atualizada')
        flash(f'Ordem de serviço "{ordem.numero_ordem}" atualizada com sucesso!', 'success')
        return redirect(url_for('ordens_servico'))
    
    return render_template('ordens_servico/form.html', form=form, title='Editar Ordem de Serviço')

# Rota para logs de auditoria
@app.route('/logs')
@login_required
def logs_auditoria():
    logs = LogAtividade.query.order_by(LogAtividade.timestamp.desc()).limit(100).all()
    return render_template('logs.html', logs=logs)

# Bloco final simplificado, pois a inicialização já foi feita acima
if __name__ == '__main__':
    # Configurar para produção (Render) ou desenvolvimento
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True') == 'True'
    app.run(host='0.0.0.0', port=port, debug=debug)
