@echo off
cd /d "%~dp0"
py -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m streamlit run app.py
if errorlevel 1 goto fail
exit /b
:fail
echo No se pudo iniciar. Revisa Python y la conexion a Internet.
pause
