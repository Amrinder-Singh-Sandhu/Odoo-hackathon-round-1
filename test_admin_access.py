import requests
import json

# Test the admin access control
base_url = 'http://localhost:5000'

def test_admin_access():
    print("🔐 Testing Admin Access Control...")
    
    # Create a session
    session = requests.Session()
    
    # Test 1: Try accessing admin dashboard without login
    print("\n1. Testing unauthenticated access to admin dashboard...")
    response = session.get(f"{base_url}/admin/dashboard")
    print(f"Status: {response.status_code}")
    if "Admin access required" in response.text or response.status_code == 302:
        print("✅ Unauthenticated access blocked correctly")
    else:
        print("❌ Unauthenticated access allowed - SECURITY ISSUE")
    
    # Test 2: Login as student and try to access admin dashboard
    print("\n2. Testing student access to admin dashboard...")
    login_data = {
        'username': 'john_doe',
        'password': 'password',
        'csrf_token': 'test'  # This might fail but let's see
    }
    
    # Get login page first to get proper CSRF token
    login_page = session.get(f"{base_url}/login")
    
    # Try to login (this might fail due to CSRF but let's see)
    login_response = session.post(f"{base_url}/login", data=login_data)
    print(f"Login status: {login_response.status_code}")
    
    # Now try to access admin dashboard
    admin_response = session.get(f"{base_url}/admin/dashboard")
    print(f"Admin dashboard access status: {admin_response.status_code}")
    
    if "Admin access required" in admin_response.text or admin_response.status_code == 302:
        print("✅ Student access to admin dashboard blocked correctly")
    else:
        print("❌ Student can access admin dashboard - SECURITY ISSUE")
    
    print("\n3. Testing direct URL access patterns...")
    admin_urls = [
        "/admin/dashboard",
        "/admin/users", 
        "/admin/reports",
        "/admin/api/stats"
    ]
    
    for url in admin_urls:
        response = session.get(f"{base_url}{url}")
        if response.status_code in [302, 401, 403] or "Admin access required" in response.text:
            print(f"✅ {url} - Access blocked")
        else:
            print(f"❌ {url} - Access allowed - POTENTIAL ISSUE")

if __name__ == "__main__":
    try:
        test_admin_access()
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to Flask server at http://localhost:5000")
        print("Please make sure the server is running first.")
    except Exception as e:
        print(f"Error during testing: {e}")
