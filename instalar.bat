@echo off
echo ====================================
echo Optmiza Confeccoes - Instalacao
echo ====================================
echo.

echo Instalando dependencias do Python...
pip install Flask==2.3.3
pip install Flask-SQLAlchemy==3.0.5
pip install Flask-Login==0.6.3
pip install Flask-WTF==1.1.1
pip install WTForms==3.0.1
pip install Werkzeug==2.3.7
pip install email-validator==2.1.0

echo.
echo Dependencias instaladas com sucesso!
echo.
echo Para iniciar o sistema, execute:
echo python app.py
echo.
echo O sistema estara disponivel em: http://127.0.0.1:5000
echo.
echo Usuario padrao: admin
echo Senha padrao: admin123
echo.
pause