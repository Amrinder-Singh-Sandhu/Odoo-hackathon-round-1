@echo off
title QuickDesk Server Restart
echo ============================================
echo           QuickDesk Server Restart
echo ============================================
echo.

echo [1/3] Killing any existing Python processes...
taskkill /f /im python.exe >nul 2>&1
timeout /t 2 >nul

echo [2/3] Navigating to project directory...
cd /d "c:\Users\H P\odoo hacathon round 1.vscode\quickdesk"

echo [3/3] Starting Flask server with updated code...
echo.
echo ✓ Server will start at: http://localhost:5000
echo ✓ Press Ctrl+C to stop the server
echo ✓ Browser will open automatically
echo.

"C:/Users/H P/odoo hacathon round 1.vscode/.venv/Scripts/python.exe" run.py

echo.
echo Server stopped. Press any key to exit...
pause >nul
