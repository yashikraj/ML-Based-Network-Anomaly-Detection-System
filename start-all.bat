@echo off
REM NetSentinel Complete Startup Script
REM Starts both backend and frontend services

echo.
echo ============================================
echo  NetSentinel - Complete Startup
echo ============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if Node.js is installed
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Node.js is not installed
    echo Frontend will need to be started manually with: python -m http.server 8080
)

REM Start Backend
echo [1/2] Starting Python Backend (port 5000)...
echo.
start "NetSentinel Backend" python app.py

REM Wait for backend to start
timeout /t 3 /nobreak

REM Start Frontend
echo [2/2] Starting Web Server Frontend (port 8080)...
echo.
start "NetSentinel Frontend" python -m http.server 8080

REM Display information
echo.
echo ============================================
echo  NetSentinel is starting...
echo ============================================
echo.
echo Frontend:  http://localhost:8080/dashboard.html
echo Backend:   http://localhost:5000
echo Health:    http://localhost:5000/api/health
echo Model Info: http://localhost:5000/api/model-info
echo.
echo Press any key to open dashboard in browser...
pause

REM Open dashboard in default browser
start http://localhost:8080/dashboard.html

echo.
echo Both services are running!
echo Close this window when you're done.
pause
