@echo off
setlocal
cd /d "%~dp0"

echo ==============================================
echo PS 26186 - INTERNAL SCREENING DEMO
echo ==============================================
echo.

where py >nul 2>nul
if %errorlevel%==0 (set PYTHON=py) else (set PYTHON=python)

%PYTHON% --version
if errorlevel 1 (
  echo ERROR: Python not found.
  echo Install Python 3.12 or 3.13 and try again.
  pause
  exit /b 1
)

echo.
echo Installing/checking required packages...
%PYTHON% -m pip install -r requirements.txt
if errorlevel 1 (
  echo.
  echo ERROR: Package installation failed.
  echo See TROUBLESHOOTING.md
  pause
  exit /b 1
)

echo.
echo Starting the demo...
%PYTHON% -m streamlit run app.py
pause
