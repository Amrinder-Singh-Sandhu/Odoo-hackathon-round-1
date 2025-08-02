@echo off
echo ======================================
echo  QuickDesk Flask Server Restart
echo ======================================
echo.
echo Stopping any existing Flask processes...
taskkill /f /im python.exe >nul 2>&1

echo.
echo Starting Flask server with updated forms...
cd /d "c:\Users\H P\odoo hacathon round 1.vscode\quickdesk"
"C:/Users/H P/odoo hacathon round 1.vscode/.venv/Scripts/python.exe" run.py
pause
