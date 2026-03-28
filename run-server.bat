@echo off
REM Start a simple Python HTTP server for development
REM This is the easiest way to serve the dashboard locally

cd /d "%~dp0"
echo Starting NetSentinel Dashboard on http://localhost:8080
echo Press Ctrl+C to stop the server

python -m http.server 8080

pause
