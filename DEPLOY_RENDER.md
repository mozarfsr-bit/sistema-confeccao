# Deploy no Render - G3. Configure:
   - **Name**: `optmiza-confeccoes` (ou nome de sua escolha)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (ou deixe vazio para usar o Procfile automaticamente)ompleto

## Pré-requisitos

1. Conta no [Render.com](https://render.com)
2. Repositório Git com o código (GitHub, GitLab, etc.)

## Passos para Deploy

### 1. Preparar o Repositório

Certifique-se que seu repositório contém:
- `requirements.txt` com todas as dependências
- `Procfile` com o comando de inicialização
- Código atualizado para suportar variáveis de ambiente
- `.env.example` para referência

### 2. Criar Web Service no Render

1. Acesse [Render Dashboard](https://dashboard.render.com)
2. Clique em "New +" → "Web Service"
3. Conecte seu repositório Git
4. Configure:
   - **Name**: `optmiza-confeccoes` (ou nome de sua escolha)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

### 3. Configurar Variáveis de Ambiente

No painel do Web Service, vá em "Environment" e adicione:

#### Obrigatórias:
- `SECRET_KEY`: `sua-chave-secreta-muito-forte-aqui-123456789`

#### Opcionais (para desenvolvimento):
- `FLASK_DEBUG`: `false` (sempre false em produção)

### 4. Configurar Banco de Dados (PostgreSQL)

#### Opção A: PostgreSQL Gratuito do Render
1. No dashboard, clique em "New +" → "PostgreSQL"
2. Configure:
   - **Name**: `optmiza-confeccoes-db`
   - **Database**: `optmiza_confeccoes`
   - **User**: (será gerado automaticamente)
3. Após criar, copie a **External Database URL**
4. No Web Service, adicione a variável:
   - `DATABASE_URL`: `[URL copiada do PostgreSQL]`

#### Opção B: SQLite (apenas para testes)
- Não configure `DATABASE_URL` (usará SQLite, mas dados serão perdidos a cada deploy)

### 5. Deploy

1. Clique em "Deploy Latest Commit" ou faça push no seu repositório
2. O Render fará o build automaticamente
3. Aguarde o processo finalizar (pode levar alguns minutos)

### 6. Acessar o Sistema

- URL será fornecida pelo Render (ex: `https://optmiza-confeccoes.onrender.com`)
- Login padrão: `admin` / `admin123`
- **IMPORTANTE**: Altere a senha padrão após o primeiro acesso

## Comandos Start Command para Diferentes Cenários

### Usando Procfile (Recomendado):
O arquivo `Procfile` já está criado no projeto com:
```
web: gunicorn app:app
```
O Render detecta automaticamente e usa este arquivo.

### Configuração Manual no Render:
Se preferir configurar manualmente no painel:

### Configuração Manual no Render:
Se preferir configurar manualmente no painel:

#### Produção (Padrão):
```
gunicorn app:app
```

#### Com Workers (Para maior tráfego):
```
gunicorn app:app --workers 4
```

#### Com Timeout (Para operações longas):
```
gunicorn app:app --timeout 120
```

## Variáveis de Ambiente Importantes

| Variável | Obrigatória | Descrição | Exemplo |
|----------|-------------|-----------|---------|
| `SECRET_KEY` | ✅ Sim | Chave para sessões | `minha-chave-super-secreta-123` |
| `DATABASE_URL` | ❌ Não | URL do banco PostgreSQL | `postgres://user:pass@host:port/db` |
| `FLASK_DEBUG` | ❌ Não | Modo debug (sempre false em produção) | `false` |
| `PORT` | ❌ Não | Porta do servidor (definida automaticamente) | `10000` |

## Troubleshooting

### Build falhou
- Verifique se `requirements.txt` está correto
- Certifique-se que todas as dependências estão listadas

### Application failed to start
- Verifique o Start Command: `gunicorn app:app`
- Confirme que `SECRET_KEY` está definida

### Erro de banco de dados
- Verifique se `DATABASE_URL` está correta (se usar PostgreSQL)
- Teste a conexão do PostgreSQL no painel do Render

### Erro 503 ou timeout
- Adicione `--timeout 120` no Start Command
- Verifique logs no painel do Render

## Monitoramento

- **Logs**: Disponíveis no painel do Web Service
- **Metrics**: CPU, RAM, Response time no dashboard
- **Health Check**: Render faz automaticamente em `/`

## Segurança em Produção

1. **Altere credenciais padrão**: Login admin/admin123
2. **Use HTTPS**: Render fornece SSL automaticamente
3. **Secret Key forte**: Use uma chave complexa e única
4. **Backup do banco**: Configure backups regulares se usar PostgreSQL

## URLs Úteis

- Dashboard do Render: https://dashboard.render.com
- Documentação oficial: https://render.com/docs
- Status do Render: https://status.render.com

---

## Exemplo de Deploy Completo

1. **Push código para GitHub**
2. **Criar PostgreSQL no Render**: `optmiza-confeccoes-db`
3. **Criar Web Service no Render**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
4. **Configurar Environment Variables**:
   - `SECRET_KEY`: `minha-chave-super-secreta-456789`
   - `DATABASE_URL`: `[URL do PostgreSQL]`
5. **Deploy e testar**: Acessar URL fornecida pelo Render

✅ Sistema rodando em produção no Render!