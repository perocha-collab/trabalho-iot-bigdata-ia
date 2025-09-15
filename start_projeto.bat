@echo off
setlocal enabledelayedexpansion
REM === Ir para a pasta do projeto ===
cd /d "%~dp0"

REM === Caminhos úteis ===
set VENV_DIR=.venv
set VENV_PY=%VENV_DIR%\Scripts\python.exe

echo [1/5] Preparando ambiente virtual...
if not exist "%VENV_PY%" (
  echo -> Criando venv em "%VENV_DIR%"...
  python -m venv "%VENV_DIR%"
) else (
  echo -> venv encontrado.
)

echo [2/5] Ativando venv e instalando dependencias...
call "%VENV_DIR%\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r src\python\requirements.txt

echo [3/5] Iniciando gerador de dados (ingestor.py) em segundo plano...
REM -> inicia minimizado e salva o PID em .ingestor.pid
powershell -NoProfile -Command ^
  "Start-Process -WindowStyle Minimized -PassThru -FilePath '%VENV_PY%' -ArgumentList 'src\python\ingestor.py' ^
   | Select-Object -ExpandProperty Id | Set-Content '.ingestor.pid'"

echo [4/5] Subindo API (Uvicorn) em segundo plano...
REM -> inicia minimizado e salva o PID em .api.pid
powershell -NoProfile -Command ^
  "Start-Process -WindowStyle Minimized -PassThru -FilePath '%VENV_PY%' -ArgumentList '-m uvicorn src.python.app:app --reload --port 8000' ^
   | Select-Object -ExpandProperty Id | Set-Content '.api.pid'"

echo [5/5] Abrindo Swagger...
start "" "http://127.0.0.1:8000/docs"

echo.
echo ============================================
echo  Tudo iniciado!
echo    - Ingestor PID:  %CD%\.ingestor.pid
echo    - API PID:       %CD%\.api.pid
echo  Endpoints:
echo    /health -> http://127.0.0.1:8000/health
echo    /events -> http://127.0.0.1:8000/events?limit=50
echo    Swagger -> http://127.0.0.1:8000/docs
echo  Para encerrar, rode: stop_projeto.bat
echo ============================================
echo.
endlocal
