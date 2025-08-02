#!/usr/bin/env python3
"""
Debug and start script for QuickDesk Flask application
"""
import sys
import os

# Set up the environment
project_dir = r"c:\Users\H P\odoo hacathon round 1.vscode\quickdesk"
sys.path.insert(0, project_dir)
os.chdir(project_dir)

print("🔧 QuickDesk Debug & Start Script")
print("=" * 50)

try:
    print("📂 Project directory:", project_dir)
    print("🐍 Python version:", sys.version)
    
    # Test imports
    print("\n🧪 Testing imports...")
    
    print("  ✓ Importing Flask...")
    from flask import Flask
    
    print("  ✓ Importing app...")
    from app import create_app
    
    print("  ✓ Importing models...")
    from app.models import *
    
    print("  ✓ Importing forms...")
    from app.forms import *
    
    print("  ✓ All imports successful!")
    
    # Create and test app
    print("\n🏗️  Creating Flask app...")
    app = create_app('development')
    
    print("  ✓ App created successfully")
    print(f"  ✓ Secret key configured: {bool(app.config.get('SECRET_KEY'))}")
    
    # Test routes
    print("\n🛣️  Testing routes...")
    with app.app_context():
        rules = list(app.url_map.iter_rules())
        print(f"  ✓ Total routes registered: {len(rules)}")
        
        # Check specific routes
        login_routes = [r for r in rules if 'login' in str(r.rule)]
        print(f"  ✓ Login routes found: {len(login_routes)}")
        
        for route in login_routes:
            print(f"    - {route.rule} [{', '.join(route.methods)}]")
    
    print("\n🚀 Starting Flask development server...")
    print("📱 Server URL: http://localhost:5000")
    print("🛑 Press Ctrl+C to stop")
    print("=" * 50)
    
    # Initialize sample data
    with app.app_context():
        # Create sample users
        admin_user = create_user('admin', 'admin@quickdesk.com', UserRole.ADMIN)
        agent_user = create_user('agent1', 'agent1@quickdesk.com', UserRole.SUPPORT_AGENT)
        student1 = create_user('john_doe', 'john@student.com', UserRole.STUDENT, 'A101', 'Block A')
        student2 = create_user('jane_smith', 'jane@student.com', UserRole.STUDENT, 'B205', 'Block B')
        
        print("✅ Sample data initialized")
    
    # Start server
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    input("\nPress Enter to exit...")
