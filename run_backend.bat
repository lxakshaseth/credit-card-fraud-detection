@echo off
echo ================================
echo  Starting Fraud Detection API
echo ================================

REM Go to project directory
cd /d %~dp0

REM Activate virtual environment
call venv\Scripts\activate

REM Kill any process using port 8001
echo Checking port 8001...
for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8001 ^| findstr LISTENING') do (
    echo Killing process %%a on port 8001
    taskkill /PID %%a /F >nul 2>&1
)

REM Open Swagger
start http://127.0.0.1:8001/docs

REM Start FastAPI server
uvicorn backend.main:app --port 8001

pause
