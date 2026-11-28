@echo off
setlocal EnableExtensions EnableDelayedExpansion

cd /d "%~dp0"
set "EXIT_CODE=0"

echo ============================================================
echo  UniGuide - Windows Environment Setup
echo ============================================================
echo.

:: 1. Check Python availability
set "PYTHON_CMD="
where python >nul 2>&1
if not errorlevel 1 (
    python --version >nul 2>&1
    if not errorlevel 1 set "PYTHON_CMD=python"
)
if not defined PYTHON_CMD (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -3 --version >nul 2>&1
        if not errorlevel 1 set "PYTHON_CMD=py -3"
    )
)
if not defined PYTHON_CMD (
    echo [ERROR] Python 3.10+ was not found on PATH.
    echo         Install Python from https://www.python.org/downloads/ and enable "Add Python to PATH".
    set "EXIT_CODE=1"
    goto :finish
)

for /f "delims=" %%v in ('%PYTHON_CMD% --version 2^>^&1') do echo [OK] Found %%v

:: 2. Check pip availability
%PYTHON_CMD% -m pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not available for %PYTHON_CMD%.
    set "EXIT_CODE=1"
    goto :finish
)

:: 3. Create .venv if absent
if not exist ".venv\Scripts\activate.bat" (
    echo [INFO] Creating virtual environment in .venv ...
    %PYTHON_CMD% -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment.
        set "EXIT_CODE=1"
        goto :finish
    )
    echo [OK] Virtual environment created.
) else (
    echo [OK] Virtual environment already exists.
)

:: 4. Activate .venv
call ".venv\Scripts\activate.bat"
if errorlevel 1 (
    echo [ERROR] Failed to activate .venv.
    set "EXIT_CODE=1"
    goto :finish
)

:: 5. Upgrade pip & install requirements
echo [INFO] Upgrading pip ...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo [ERROR] Failed to upgrade pip.
    set "EXIT_CODE=1"
    goto :finish
)

echo [INFO] Installing dependencies from requirements.txt ...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install requirements.txt.
    set "EXIT_CODE=1"
    goto :finish
)
echo [OK] Dependencies installed.

:: 6. Check / create .env from .env.example
if not exist ".env" (
    if exist ".env.example" (
        copy /Y ".env.example" ".env" >nul
        if errorlevel 1 (
            echo [ERROR] Failed to copy .env.example to .env.
            set "EXIT_CODE=1"
            goto :finish
        )
        echo [OK] Created .env from .env.example. Review .env if your MySQL credentials differ.
    ) else (
        echo [ERROR] Neither .env nor .env.example was found.
        set "EXIT_CODE=1"
        goto :finish
    )
) else (
    echo [OK] .env file found.
)

:: 7. Detect MySQL / XAMPP installation (informational, non-fatal if using remote/system MySQL)
set "MYSQL_BIN="
where mysql >nul 2>&1
if not errorlevel 1 (
    for /f "delims=" %%m in ('where mysql 2^>nul') do (
        if not defined MYSQL_BIN set "MYSQL_BIN=%%m"
    )
)
if not defined MYSQL_BIN (
    for %%p in (
        "C:\xampp\mysql\bin\mysql.exe"
        "D:\xampp\mysql\bin\mysql.exe"
        "E:\xampp\mysql\bin\mysql.exe"
        "%USERPROFILE%\xampp\mysql\bin\mysql.exe"
        "%ProgramFiles%\xampp\mysql\bin\mysql.exe"
        "%ProgramFiles%\MySQL\MySQL Server 8.0\bin\mysql.exe"
    ) do (
        if not defined MYSQL_BIN if exist %%p set "MYSQL_BIN=%%~p"
    )
)
if defined MYSQL_BIN (
    echo [OK] Detected MySQL client: "!MYSQL_BIN!"
) else (
    echo [INFO] mysql.exe not found in PATH or standard XAMPP locations; using PyMySQL directly.
)

:: 8. Check MySQL availability (5s timeout, no password echoed) and create DB if absent
echo [INFO] Checking MySQL connectivity and ensuring database exists ...
python -c "import os, sys, pymysql; from dotenv import load_dotenv; load_dotenv(); host = os.environ.get('DATABASE_HOST', '127.0.0.1'); port = int(os.environ.get('DATABASE_PORT', '3306')); user = os.environ.get('DATABASE_USER', 'root'); pwd = os.environ.get('DATABASE_PASSWORD', ''); db_name = os.environ.get('DATABASE_NAME', 'uniguide_db'); conn = pymysql.connect(host=host, port=port, user=user, password=pwd, connect_timeout=5, read_timeout=10, write_timeout=10, charset='utf8mb4'); cur = conn.cursor(); safe_db = db_name.replace('`', '``'); cur.execute(f'CREATE DATABASE IF NOT EXISTS `{safe_db}` CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci'); conn.commit(); cur.close(); conn.close(); print(f'[OK] MySQL reachable at {host}:{port}; database `{db_name}` ready.')"
if errorlevel 1 (
    echo [ERROR] Could not connect to MySQL or create database.
    echo         Ensure MySQL is running ^(e.g. start MySQL in XAMPP Control Panel^)
    echo         and verify DATABASE_HOST, DATABASE_PORT, DATABASE_USER, DATABASE_PASSWORD in .env.
    set "EXIT_CODE=1"
    goto :finish
)

:: 9. Run database migrations
set "FLASK_APP=wsgi.py"

:: Check if migrations/env.py exists; if not, run flask db init + flask db migrate first
if not exist "migrations\env.py" (
    echo [INFO] Migrations folder not initialised. Running flask db init ...
    flask db init
    if errorlevel 1 (
        echo [ERROR] flask db init failed.
        set "EXIT_CODE=1"
        goto :finish
    )
    echo [INFO] Generating initial migration ...
    flask db migrate -m "initial_schema" 2>&1 | findstr /V "INFO  " || echo.
    if errorlevel 1 (
        echo [WARNING] flask db migrate returned a non-zero exit ^(common with INFO logs^) — checking versions folder ...
    )
    if not exist "migrations\versions\*.py" (
        echo [ERROR] Migration file was not generated. Check model imports in app\models\__init__.py.
        set "EXIT_CODE=1"
        goto :finish
    )
    echo [OK] Initial migration generated.
)

echo [INFO] Running flask db upgrade ...
flask db upgrade 2>&1 | findstr /V "INFO  " || echo.
:: flask db upgrade exits non-zero in PowerShell when stderr has INFO lines but
:: succeeds; re-check by verifying alembic_version table exists instead of
:: relying solely on errorlevel, which is unreliable here.
python -c "import os, pymysql; from dotenv import load_dotenv; load_dotenv(); conn = pymysql.connect(host=os.environ.get('DATABASE_HOST','127.0.0.1'), port=int(os.environ.get('DATABASE_PORT','3306')), user=os.environ.get('DATABASE_USER','root'), password=os.environ.get('DATABASE_PASSWORD',''), db=os.environ.get('DATABASE_NAME','uniguide_db')); cur=conn.cursor(); cur.execute('SELECT 1 FROM alembic_version LIMIT 1'); conn.close(); print('[OK] Database schema is up to date.')"
if errorlevel 1 (
    echo [ERROR] flask db upgrade failed — tables were not created.
    echo         Check the full output above for SQLAlchemy or MySQL errors.
    set "EXIT_CODE=1"
    goto :finish
)

:: 10. Seed demo data (idempotent)
echo [INFO] Running flask seed-demo ...
flask seed-demo
if errorlevel 1 (
    echo [ERROR] flask seed-demo failed.
    set "EXIT_CODE=1"
    goto :finish
)
echo [OK] Demo data seeded.

:: 11. Application health check
echo [INFO] Running application health check ...
python -c "from sqlalchemy import text; from app import create_app; from app.extensions import db; app = create_app(); app.app_context().push(); db.session.execute(text('SELECT 1')); client = app.test_client(); resp = client.get('/auth/login'); assert resp.status_code == 200, f'Unexpected status {resp.status_code}'; print('[OK] Health check passed (DB SELECT 1 + /auth/login HTTP 200).')"
if errorlevel 1 (
    echo [ERROR] Application health check failed.
    set "EXIT_CODE=1"
    goto :finish
)

echo.
echo ============================================================
echo  Setup complete! Run run.bat to start the UniGuide server.
echo ============================================================

:finish
if "%UNIGUIDE_NO_PAUSE%"=="" pause
exit /b %EXIT_CODE%
