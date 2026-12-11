@echo off
setlocal

where pythonw >nul 2>nul
if %errorlevel%==0 (
  start "" pythonw "%~dp0launch.pyw"
  exit /b 0
)

where pyw >nul 2>nul
if %errorlevel%==0 (
  start "" pyw -3 "%~dp0launch.pyw"
  exit /b 0
)

where python >nul 2>nul
if %errorlevel%==0 (
  start "" python "%~dp0launch.pyw"
  exit /b 0
)

echo Python 3.10+ is required to run AULA F87 Studio.
echo Download from https://www.python.org/downloads/
pause
exit /b 1
