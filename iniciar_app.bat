@echo off
setlocal
title SeguroPredict - Servidor Flask
color 0B
cd /d "%~dp0"

set "PYTHON_EXE=%LOCALAPPDATA%\Python\bin\python.exe"
set "APP_URL=http://127.0.0.1:5000/"

if not exist "%PYTHON_EXE%" (
    echo.
    echo ERROR: No se encontro Python en:
    echo %PYTHON_EXE%
    echo.
    echo Instala Python o ejecuta el proyecto desde una terminal configurada.
    pause
    exit /b 1
)

echo.
echo ==================================================
echo       SeguroPredict - Servidor Flask
echo ==================================================
echo.
echo Iniciando la aplicacion en:
echo %APP_URL%
echo.
echo IMPORTANTE: No cierres esta ventana mientras uses
echo la aplicacion. Para detener el servidor presiona
echo Ctrl+C.
echo.

start "" powershell.exe -NoProfile -WindowStyle Hidden -Command "Start-Sleep -Seconds 2; Start-Process '%APP_URL%'"

"%PYTHON_EXE%" app.py

echo.
echo El servidor se detuvo o no pudo iniciar.
pause
