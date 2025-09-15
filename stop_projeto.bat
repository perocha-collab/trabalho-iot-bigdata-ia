@echo off
setlocal
cd /d "%~dp0"

echo Encerrando processos do projeto...

REM === Encerrar por PID salvo (mais seguro) ===
for %%F in (.ingestor.pid .api.pid) do (
  if exist "%%F" (
    set /p KPID=<"%%F"
    if not "%KPID%"=="" (
      echo -> Matando PID %KPID% ...
      taskkill /PID %KPID% /F >NUL 2>&1
    )
    del /f /q "%%F" >NUL 2>&1
  )
)

REM === Fallback (se PIDs nao existirem) ===
REM Mata qualquer uvicorn/ingestor do venv atual
taskkill /F /IM uvicorn.exe >NUL 2>&1
taskkill /F /FI "IMAGENAME eq python.exe" /FI "WINDOWTITLE eq IN*GESTOR*" >NUL 2>&1

echo Pronto! Se alguma janela ficou aberta, pode fechar manualmente.
endlocal
