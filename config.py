import os
from dotenv import load_dotenv

# Carregar variáveis do arquivo .env se existir
load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'sua-chave-secreta-muito-segura-mude-em-producao'
    
    # Configuração de banco de dados
    # Prioriza DATABASE_URL (Render/produção), senão usa SQLite local
    DATABASE_URL = os.environ.get('DATABASE_URL')
    if DATABASE_URL and DATABASE_URL.startswith('postgres://'):
        # Fix para psycopg2 (Render usa postgres://, mas psycopg2 precisa postgresql://)
        DATABASE_URL = DATABASE_URL.replace('postgres://', 'postgresql://', 1)
    
    SQLALCHEMY_DATABASE_URI = DATABASE_URL or 'sqlite:///optmiza_confeccoes.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Configurações adicionais para produção
    DEBUG = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    PORT = int(os.environ.get('PORT', 5000))