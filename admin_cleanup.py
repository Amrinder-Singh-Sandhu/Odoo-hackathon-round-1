#!/usr/bin/env python3
"""
Admin Cleanup Script - Remove unauthorized admin users
Use this script to identify and demote unauthorized admin users
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.abspath('.'))

from app.models import users, UserRole

def list_all_admins():
    """List all current admin users"""
    print("🔍 Current Admin Users:")
    print("-" * 50)
    
    admin_users = [user for user in users.values() if user.role == UserRole.ADMIN]
    
    if not admin_users:
        print("No admin users found.")
        return []
    
    for user in admin_users:
        print(f"ID: {user.user_id} | Username: {user.username} | Email: {user.email}")
    
    return admin_users

def demote_user(user_id):
    """Demote a user from admin to student"""
    user = users.get(user_id)
    if user and user.role == UserRole.ADMIN:
        user.role = UserRole.STUDENT
        user.room_number = 'UNASSIGNED'
        user.hostel_block = 'UNASSIGNED'
        print(f"✅ User {user.username} (ID: {user_id}) demoted from admin to student")
        return True
    else:
        print(f"❌ User ID {user_id} not found or not an admin")
        return False

def cleanup_unauthorized_admins():
    """Interactive cleanup of unauthorized admin users"""
    print("🧹 QuickDesk Admin Cleanup Tool")
    print("=" * 50)
    
    # List authorized admin usernames (update this list as needed)
    authorized_admins = ['admin']  # Add legitimate admin usernames here
    
    admin_users = list_all_admins()
    
    if not admin_users:
        return
    
    print(f"\n📋 Authorized admins: {', '.join(authorized_admins)}")
    
    unauthorized_admins = [user for user in admin_users if user.username not in authorized_admins]
    
    if not unauthorized_admins:
        print("\n✅ No unauthorized admin users found!")
        return
    
    print(f"\n⚠️  Found {len(unauthorized_admins)} potentially unauthorized admin(s):")
    for user in unauthorized_admins:
        print(f"   - {user.username} (ID: {user.user_id})")
    
    print("\nWhat would you like to do?")
    print("1. Demote all unauthorized admins")
    print("2. Demote specific admin(s)")
    print("3. Just list and exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == '1':
        print(f"\n🔄 Demoting {len(unauthorized_admins)} unauthorized admin(s)...")
        for user in unauthorized_admins:
            demote_user(user.user_id)
        print(f"\n✅ Cleanup complete! Demoted {len(unauthorized_admins)} users.")
        
    elif choice == '2':
        print("\nEnter user IDs to demote (comma-separated):")
        user_ids_input = input("User IDs: ").strip()
        try:
            user_ids = [int(uid.strip()) for uid in user_ids_input.split(',')]
            demoted_count = 0
            for user_id in user_ids:
                if demote_user(user_id):
                    demoted_count += 1
            print(f"\n✅ Demoted {demoted_count} user(s).")
        except ValueError:
            print("❌ Invalid input. Please enter numeric user IDs.")
            
    elif choice == '3':
        print("\n👍 No changes made. Exiting...")
    else:
        print("❌ Invalid choice. Exiting...")

if __name__ == "__main__":
    cleanup_unauthorized_admins()
