from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, FloatField, IntegerField, DateField, PasswordField, BooleanField
from wtforms.validators import DataRequired, Email, Length, Optional, NumberRange
from models import User, TipoServico, Prestador

class LoginForm(FlaskForm):
    username = StringField('Usuário', validators=[DataRequired(), Length(min=4, max=25)])
    password = PasswordField('Senha', validators=[DataRequired()])
    remember_me = BooleanField('Lembrar de mim')

class UserForm(FlaskForm):
    username = StringField('Nome de Usuário', validators=[DataRequired(), Length(min=4, max=25)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    nome_completo = StringField('Nome Completo', validators=[DataRequired(), Length(max=200)])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=6)])
    ativo = BooleanField('Ativo', default=True)

class TipoServicoForm(FlaskForm):
    nome = StringField('Nome do Serviço', validators=[DataRequired(), Length(max=100)])
    descricao = TextAreaField('Descrição')
    ativo = BooleanField('Ativo', default=True)

class PrestadorForm(FlaskForm):
    nome = StringField('Nome/Razão Social', validators=[DataRequired(), Length(max=200)])
    email = StringField('Email', validators=[Optional(), Email()])
    telefone = StringField('Telefone', validators=[Optional(), Length(max=20)])
    endereco = TextAreaField('Endereço')
    cidade = StringField('Cidade', validators=[Optional(), Length(max=100)])
    estado = SelectField('Estado', choices=[
        ('', 'Selecione...'), ('AC', 'Acre'), ('AL', 'Alagoas'), ('AP', 'Amapá'),
        ('AM', 'Amazonas'), ('BA', 'Bahia'), ('CE', 'Ceará'), ('DF', 'Distrito Federal'),
        ('ES', 'Espírito Santo'), ('GO', 'Goiás'), ('MA', 'Maranhão'), ('MT', 'Mato Grosso'),
        ('MS', 'Mato Grosso do Sul'), ('MG', 'Minas Gerais'), ('PA', 'Pará'),
        ('PB', 'Paraíba'), ('PR', 'Paraná'), ('PE', 'Pernambuco'), ('PI', 'Piauí'),
        ('RJ', 'Rio de Janeiro'), ('RN', 'Rio Grande do Norte'), ('RS', 'Rio Grande do Sul'),
        ('RO', 'Rondônia'), ('RR', 'Roraima'), ('SC', 'Santa Catarina'), ('SP', 'São Paulo'),
        ('SE', 'Sergipe'), ('TO', 'Tocantins')
    ])
    cep = StringField('CEP', validators=[Optional(), Length(max=10)])
    cnpj_cpf = StringField('CNPJ/CPF', validators=[Optional(), Length(max=20)])
    especialidades = TextAreaField('Especialidades')
    observacoes = TextAreaField('Observações')
    ativo = BooleanField('Ativo', default=True)

class OrdemServicoForm(FlaskForm):
    numero_ordem = StringField('Número da Ordem', validators=[DataRequired(), Length(max=50)])
    descricao = TextAreaField('Descrição do Serviço', validators=[DataRequired()])
    quantidade = IntegerField('Quantidade', validators=[DataRequired(), NumberRange(min=1)])
    valor_unitario = FloatField('Valor Unitário', validators=[Optional(), NumberRange(min=0)])
    data_entrega = DateField('Data de Entrega', validators=[Optional()])
    prioridade = SelectField('Prioridade', choices=[
        ('Baixa', 'Baixa'),
        ('Normal', 'Normal'),
        ('Alta', 'Alta'),
        ('Urgente', 'Urgente')
    ], default='Normal')
    status = SelectField('Status', choices=[
        ('Criada', 'Criada'),
        ('Em Andamento', 'Em Andamento'),
        ('Concluída', 'Concluída'),
        ('Cancelada', 'Cancelada')
    ], default='Criada')
    tipo_servico_id = SelectField('Tipo de Serviço', validators=[DataRequired()], coerce=int)
    prestador_id = SelectField('Prestador', validators=[DataRequired()], coerce=int)
    observacoes = TextAreaField('Observações')

    def __init__(self, *args, **kwargs):
        super(OrdemServicoForm, self).__init__(*args, **kwargs)
        # Preencher as opções de tipo de serviço e prestador dinamicamente
        self.tipo_servico_id.choices = [(0, 'Selecione um tipo de serviço...')]
        self.prestador_id.choices = [(0, 'Selecione um prestador...')]