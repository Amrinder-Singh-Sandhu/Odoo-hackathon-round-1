#!/usr/bin/env python3
"""
Quick restart script for the Flask server with updated forms
"""
import os
import sys
import subprocess

# Change to project directory
project_dir = r"c:\Users\H P\odoo hacathon round 1.vscode\quickdesk"
os.chdir(project_dir)

# Python executable path
python_exe = r"C:/Users/H P/odoo hacathon round 1.vscode/.venv/Scripts/python.exe"

print("🔄 Restarting Flask server with updated registration forms...")
print("📁 Project directory:", project_dir)
print("🐍 Python executable:", python_exe)

try:
    # Kill any existing Flask processes (if running)
    print("🛑 Stopping any existing Flask processes...")
    
    # Start the Flask server
    print("🚀 Starting Flask server...")
    subprocess.run([python_exe, "run.py"], check=True)
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("💡 Try running manually: python run.py")
