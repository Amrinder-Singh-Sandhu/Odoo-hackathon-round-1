#!/usr/bin/env python3
"""
Debug script to test Flask app startup
"""
import sys
import os

# Add the quickdesk directory to the path
sys.path.insert(0, r"c:\Users\H P\odoo hacathon round 1.vscode\quickdesk")

try:
    print("Testing Flask app import...")
    from app import create_app
    print("✓ App module imported successfully")
    
    print("Creating Flask app...")
    app = create_app('development')
    print("✓ Flask app created successfully")
    
    print("Testing app configuration...")
    with app.app_context():
        print(f"✓ Secret key configured: {bool(app.config.get('SECRET_KEY'))}")
        print(f"✓ Debug mode: {app.config.get('DEBUG')}")
        print(f"✓ Upload folder: {app.config.get('UPLOAD_FOLDER')}")
    
    print("Testing route registration...")
    print(f"✓ Number of routes: {len(list(app.url_map.iter_rules()))}")
    
    print("\n🚀 Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
