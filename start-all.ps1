# NetSentinel Complete Startup Script (PowerShell)
# Starts both backend Python API and frontend web server

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  NetSentinel - Complete Startup" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Check Python installation
try {
    $pythonVersion = python --version 2>&1
    Write-Host "[✓] Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "[✗] Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://www.python.org/" -ForegroundColor Yellow
    exit 1
}

# Navigate to project directory
$projectPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectPath
Write-Host "[✓] Working directory: $projectPath" -ForegroundColor Green

# Start Backend
Write-Host ""
Write-Host "[1/2] Starting Python Backend (port 5000)..." -ForegroundColor Cyan
Write-Host ""

$backendProcess = Start-Process python -ArgumentList "app.py" -PassThru -WindowStyle Normal
Write-Host "[✓] Backend PID: $($backendProcess.Id)" -ForegroundColor Green

# Wait for backend to initialize
Start-Sleep -Seconds 3

# Start Frontend
Write-Host ""
Write-Host "[2/2] Starting Web Server Frontend (port 8080)..." -ForegroundColor Cyan
Write-Host ""

$frontendProcess = Start-Process python -ArgumentList "-m http.server 8080" -PassThru -WindowStyle Normal
Write-Host "[✓] Frontend PID: $($frontendProcess.Id)" -ForegroundColor Green

# Display status and URLs
Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "  NetSentinel is running!" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Frontend Dashboard: http://localhost:8080/dashboard.html" -ForegroundColor Yellow
Write-Host "Backend API:        http://localhost:5000" -ForegroundColor Yellow
Write-Host "Health Check:       http://localhost:5000/api/health" -ForegroundColor Yellow
Write-Host "Model Info:         http://localhost:5000/api/model-info" -ForegroundColor Yellow
Write-Host ""
Write-Host "You can now:"
Write-Host "  • Open the dashboard in your browser (link above)" -ForegroundColor White
Write-Host "  • Test the API using curl or Postman" -ForegroundColor White
Write-Host "  • Check the backend console for requests and predictions" -ForegroundColor White
Write-Host ""

# Open dashboard in browser
Write-Host "Opening dashboard in browser..." -ForegroundColor Cyan
Start-Process "http://localhost:8080/dashboard.html"

# Keep script running
Write-Host "Press Ctrl+C to stop all services..." -ForegroundColor Yellow
Write-Host ""

try {
    while ($true) {
        Start-Sleep -Seconds 60
        
        # Check if processes are still running
        if (-not (Get-Process -Id $backendProcess.Id -ErrorAction SilentlyContinue)) {
            Write-Host "[✗] Backend process terminated" -ForegroundColor Red
            break
        }
        if (-not (Get-Process -Id $frontendProcess.Id -ErrorAction SilentlyContinue)) {
            Write-Host "[✗] Frontend process terminated" -ForegroundColor Red
            break
        }
    }
} catch {
    Write-Host "Cleaning up processes..." -ForegroundColor Yellow
    Stop-Process -Id $backendProcess.Id -ErrorAction SilentlyContinue
    Stop-Process -Id $frontendProcess.Id -ErrorAction SilentlyContinue
    Write-Host "[✓] Services stopped" -ForegroundColor Green
}
