@echo off
title Trekking Management Application

echo ==========================================
echo Starting Trekking Management Application...
echo ==========================================

REM Ensure Redis (Memurai) service is running
net start Memurai >nul 2>&1

REM Start MailHog (located in the parent folder of the project)
start "MailHog" cmd /k "cd /d %~dp0.. && MailHog_windows_386.exe"

timeout /t 2 >nul

REM Start Flask Backend
start "Flask Backend" cmd /k "cd /d %~dp0backend && python app.py"

timeout /t 3 >nul

REM Start Vue Frontend
start "Vue Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

timeout /t 3 >nul

REM Start Celery Worker
start "Celery Worker" cmd /k "cd /d %~dp0backend && python -m celery -A tasks worker --loglevel=info --pool=solo"

timeout /t 3 >nul

REM Start Celery Beat
start "Celery Beat" cmd /k "cd /d %~dp0backend && python -m celery -A tasks beat --loglevel=info"

echo.
echo ==========================================
echo All Services Started!
echo ==========================================
pause