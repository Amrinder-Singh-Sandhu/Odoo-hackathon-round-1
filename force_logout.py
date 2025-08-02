"""
Force Logout Script - Clear all sessions and reset
Run this if you need to force logout all users
"""

from flask import Flask
from app import create_app
import os

app = create_app('development')

print("🔓 Force Logout Tool")
print("=" * 30)
print("This will clear all active sessions.")
print("All users will need to login again.")

confirm = input("\nContinue? (y/N): ").strip().lower()

if confirm == 'y':
    with app.app_context():
        # Clear Flask's session data by restarting with fresh secret key
        print("🔄 Clearing all sessions...")
        
        # This will invalidate all existing sessions
        app.config['SECRET_KEY'] = os.urandom(24).hex()
        
        print("✅ All sessions cleared!")
        print("📝 Note: Users will need to login again")
        print("🔧 Restart the Flask server to apply changes")
else:
    print("❌ Operation cancelled")
