@echo off
setlocal
cd /d "%~dp0" || exit /b 1
"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoLogo -NoProfile -NonInteractive -ExecutionPolicy Bypass -File "%~dp0rodar-windows.ps1" %*
set "resultado=%errorlevel%"
if not "%resultado%"=="0" if not defined CI if "%~1"=="" pause
exit /b %resultado%
