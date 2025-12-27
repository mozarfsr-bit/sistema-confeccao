# Sistema Optmiza Confecções

Sistema web desenvolvido em Flask para gestão de confecções e prestadores de serviço no ramo têxtil.

## Funcionalidades

- **Sistema de Login**: Autenticação de usuários com registro de atividades
- **Gestão de Tipos de Serviços**: Cadastro e controle de tipos de serviços (corte, bordado, serigrafia, costura, produção interna, etc.)
- **Gestão de Prestadores**: Cadastro completo de prestadores de serviço com informações de contato e especialidades
- **Ordens de Serviço**: Criação, edição e controle de ordens de serviço direcionadas aos prestadores
- **Sistema de Auditoria**: Logs completos de todas as atividades realizadas no sistema

## Requisitos

- Python 3.7 ou superior
- Flask e dependências (listadas em requirements.txt)

## Instalação

### Método 1: Instalação Automática (Windows)
1. Execute o arquivo `instalar.bat`
2. Aguarde a instalação das dependências
3. Execute o comando `python app.py`

### Método 2: Instalação Manual
1. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
2. Execute a aplicação:
   ```
   python app.py
   ```

## Acesso ao Sistema

### Desenvolvimento Local
- URL: http://127.0.0.1:5000
- Usuário padrão: **admin**
- Senha padrão: **admin123**

### Deploy em Produção (Render)
- Veja o guia completo em: [DEPLOY_RENDER.md](DEPLOY_RENDER.md)
- Exemplo de URL em produção: https://optmiza-confeccoes.onrender.com

## Estrutura do Projeto

```
optmiza-confeccoes/
├── app.py                 # Aplicação principal Flask
├── config.py              # Configurações do sistema
├── models.py              # Modelos de dados (SQLAlchemy)
├── forms.py               # Formulários (WTForms)
├── requirements.txt       # Dependências Python
├── Procfile               # Comando para deploy (Render/Heroku)
├── instalar.bat           # Script de instalação (Windows)
├── .env.example           # Exemplo de variáveis de ambiente
├── README.md              # Este arquivo
├── DEPLOY_RENDER.md       # Guia de deploy no Render
├── templates/             # Templates HTML
│   ├── base.html          # Template base
│   ├── login.html         # Página de login
│   ├── dashboard.html     # Dashboard principal
│   ├── logs.html          # Logs de auditoria
│   ├── tipos_servico/     # Templates de tipos de serviço
│   │   ├── lista.html
│   │   └── form.html
│   ├── prestadores/       # Templates de prestadores
│   │   ├── lista.html
│   │   └── form.html
│   └── ordens_servico/    # Templates de ordens de serviço
│       ├── lista.html
│       └── form.html
└── static/               # Arquivos estáticos (CSS, JS, imagens)
    ├── css/
    └── js/
```

## Funcionalidades por Módulo

### Dashboard
- Visão geral do sistema
- Estatísticas em tempo real
- Acesso rápido aos módulos

### Tipos de Serviço
- Cadastro de tipos de serviços oferecidos
- Ativação/desativação de tipos
- Histórico de alterações

### Prestadores
- Cadastro completo com dados de contato
- Especialidades por prestador
- Controle de status ativo/inativo

### Ordens de Serviço
- Criação de ordens com número único
- Associação com tipo de serviço e prestador
- Controle de status (Criada, Em Andamento, Concluída, Cancelada)
- Cálculo automático de valores
- Definição de prioridades e prazos

### Sistema de Auditoria
- Log de todas as ações dos usuários
- Registro de data/hora, IP e detalhes das operações
- Filtros e consultas históricas

## Banco de Dados

O sistema utiliza SQLite como banco de dados, criado automaticamente na primeira execução em:
`optmiza_confeccoes.db`

### Tabelas Principais:
- **User**: Usuários do sistema
- **TipoServico**: Tipos de serviços oferecidos
- **Prestador**: Prestadores de serviço
- **OrdemServico**: Ordens de serviço
- **LogAtividade**: Logs de auditoria

## Segurança

- Senhas criptografadas com Werkzeug
- Sessões seguras com Flask-Login
- Controle de acesso em todas as rotas
- Logs de auditoria completos

## Personalização

### Adicionando Novos Campos
1. Modifique os modelos em `models.py`
2. Atualize os formulários em `forms.py`
3. Ajuste os templates HTML correspondentes

### Modificando a Aparência
- Os templates utilizam Bootstrap 5
- Estilos personalizados podem ser adicionados em `static/css/`
- JavaScript personalizado em `static/js/`

## Suporte

Para dúvidas ou sugestões sobre o sistema, entre em contato com a equipe de desenvolvimento.

---
*Sistema desenvolvido para otimizar a gestão de confecções e prestadores de serviço no ramo têxtil.*