from app import create_app
from app.models import *
from app.forms import *  # Force reload of forms
import webbrowser
import threading
import time

app = create_app('development')

# Load existing data from files
with app.app_context():
    try:
        from app.data_persistence import load_data
        load_data()
        print(f"📁 Loaded existing data: {len(users)} users, {len(tickets)} tickets")
    except ImportError:
        print("⚠️  Data persistence not available - using in-memory storage only")
    except Exception as e:
        print(f"❌ Error loading data: {e}")

# Initialize with some sample data (only if no data exists)
with app.app_context():
    # Check if we already have users (to avoid overwriting real data)
    if not users:
        print("🔧 Initializing fresh system...")
        
        # Only create essential admin user - no sample tickets
        admin_user = create_user('admin', 'admin@quickdesk.com', UserRole.ADMIN)
        agent_user = create_user('agent1', 'agent1@quickdesk.com', UserRole.SUPPORT_AGENT)
        
        print("✅ Essential users created:")
        print(f"👤 Admin credentials: username='admin', password='password'")
        print(f"🎧 Agent credentials: username='agent1', password='password'")
        print("📝 No sample tickets created - system ready for real data!")
    else:
        print(f"📊 Using existing data - {len(users)} users and {len(tickets)} tickets loaded")
        
        # Check if admin user exists
        admin_exists = any(user.role == UserRole.ADMIN for user in users.values())
        if admin_exists:
            print(f"👤 Admin login: username='admin', password='password'")

def open_browser():
    """Open the browser after a short delay to ensure server is running"""
    time.sleep(1.5)  # Wait for server to start
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    # Start browser in a separate thread
    threading.Timer(1, open_browser).start()
    
    print("\n🚀 Starting QuickDesk Hostel Complaint Management System...")
    print("📱 Server will be running at: http://localhost:5000")
    print("🌐 Browser will open automatically in a moment...")
    print("⏹️  Press Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
