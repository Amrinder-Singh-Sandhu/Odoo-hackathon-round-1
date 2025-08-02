#!/usr/bin/env python3
"""
Admin Creation Script - Securely create admin accounts
Use this script to create new admin users when needed
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.abspath('.'))

from app.models import create_user, UserRole, users

def create_new_admin():
    """Interactive admin creation"""
    print("🔑 QuickDesk Admin Creation Tool")
    print("=" * 40)
    
    # Get admin details
    username = input("Enter admin username: ").strip()
    
    # Check if username already exists
    existing_user = None
    for user in users.values():
        if user.username == username:
            existing_user = user
            break
    
    if existing_user:
        print(f"❌ Username '{username}' already exists!")
        if existing_user.role == UserRole.ADMIN:
            print(f"ℹ️  User '{username}' is already an admin.")
        else:
            print(f"ℹ️  User '{username}' exists as {existing_user.role.name}.")
            promote = input("Would you like to promote them to admin? (y/N): ").strip().lower()
            if promote == 'y':
                existing_user.role = UserRole.ADMIN
                existing_user.room_number = None
                existing_user.hostel_block = None
                print(f"✅ User '{username}' promoted to admin!")
            else:
                print("❌ Operation cancelled.")
        return
    
    email = input("Enter admin email: ").strip()
    
    # Validate email format (basic check)
    if '@' not in email or '.' not in email:
        print("❌ Invalid email format!")
        return
    
    # Create the admin user
    try:
        new_admin = create_user(username, email, UserRole.ADMIN)
        print(f"✅ Admin user '{username}' created successfully!")
        print(f"📧 Email: {email}")
        print(f"🆔 User ID: {new_admin.user_id}")
        print(f"🔑 Default password: 'password' (user should change this)")
        print(f"⚠️  Remember to restart the Flask server to see changes!")
    except Exception as e:
        print(f"❌ Error creating admin: {e}")

def list_existing_admins():
    """List all current admin users"""
    print("👥 Current Admin Users:")
    print("-" * 30)
    
    admin_users = [user for user in users.values() if user.role == UserRole.ADMIN]
    
    if not admin_users:
        print("No admin users found.")
        return
    
    for user in admin_users:
        print(f"• {user.username} ({user.email}) - ID: {user.user_id}")

if __name__ == "__main__":
    print("Select an option:")
    print("1. Create new admin")
    print("2. List existing admins") 
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == '1':
        create_new_admin()
    elif choice == '2':
        list_existing_admins()
    elif choice == '3':
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice!")
