@echo off
setlocal EnableExtensions

cd /d "%~dp0"
set "EXIT_CODE=0"

if not exist ".venv\Scripts\activate.bat" (
    echo [ERROR] Virtual environment not found at .venv\Scripts\activate.bat
    echo         Please run setup.bat first.
    set "EXIT_CODE=1"
    goto :finish
)

call ".venv\Scripts\activate.bat"
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment.
    set "EXIT_CODE=1"
    goto :finish
)

echo [INFO] Verifying MySQL connection ...
python -c "import os, pymysql; from dotenv import load_dotenv; load_dotenv(); host = os.environ.get('DATABASE_HOST', '127.0.0.1'); port = int(os.environ.get('DATABASE_PORT', '3306')); user = os.environ.get('DATABASE_USER', 'root'); pwd = os.environ.get('DATABASE_PASSWORD', ''); db_name = os.environ.get('DATABASE_NAME', 'uniguide_db'); conn = pymysql.connect(host=host, port=port, user=user, password=pwd, database=db_name, connect_timeout=5); conn.close(); print(f'[OK] MySQL reachable at {host}:{port}/{db_name}.')"
if errorlevel 1 (
    echo [ERROR] MySQL is not reachable. Start MySQL ^(e.g. via XAMPP Control Panel^) and check .env.
    set "EXIT_CODE=1"
    goto :finish
)

set "FLASK_APP=wsgi.py"
echo [INFO] Starting UniGuide development server on http://127.0.0.1:5000 ...
flask run --host=127.0.0.1 --port=5000
if errorlevel 1 set "EXIT_CODE=1"

:finish
if not "%EXIT_CODE%"=="0" (
    if "%UNIGUIDE_NO_PAUSE%"=="" pause
)
exit /b %EXIT_CODE%
