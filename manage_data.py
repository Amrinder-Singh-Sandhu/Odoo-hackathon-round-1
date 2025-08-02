#!/usr/bin/env python3
"""
Data management utility for QuickDesk
Use this to reset/clean the data storage
"""

import os
import json
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'users.json')
TICKETS_FILE = os.path.join(DATA_DIR, 'tickets.json')
COMMENTS_FILE = os.path.join(DATA_DIR, 'comments.json')

def clear_all_data():
    """Clear all persisted data"""
    try:
        for file_path in [USERS_FILE, TICKETS_FILE, COMMENTS_FILE]:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"✅ Removed {file_path}")
        
        print("🗑️  All data cleared successfully!")
        print("💡 Next time you start the app, it will be completely fresh")
        
    except Exception as e:
        print(f"❌ Error clearing data: {e}")

def show_data_summary():
    """Show summary of current data"""
    try:
        users_count = 0
        tickets_count = 0
        comments_count = 0
        
        if os.path.exists(USERS_FILE):
            with open(USERS_FILE, 'r') as f:
                users_data = json.load(f)
                users_count = len(users_data)
        
        if os.path.exists(TICKETS_FILE):
            with open(TICKETS_FILE, 'r') as f:
                tickets_data = json.load(f)
                tickets_count = len(tickets_data)
        
        if os.path.exists(COMMENTS_FILE):
            with open(COMMENTS_FILE, 'r') as f:
                comments_data = json.load(f)
                comments_count = len(comments_data)
        
        print(f"📊 Current Data Summary:")
        print(f"   Users: {users_count}")
        print(f"   Tickets: {tickets_count}")
        print(f"   Comments: {comments_count}")
        
        return users_count, tickets_count, comments_count
        
    except Exception as e:
        print(f"❌ Error reading data: {e}")
        return 0, 0, 0

def main():
    print("🔧 QuickDesk Data Management Utility")
    print("=" * 40)
    
    show_data_summary()
    
    print("\nOptions:")
    print("1. Clear all data (fresh start)")
    print("2. Show data summary only")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        confirm = input("⚠️  Are you sure you want to clear ALL data? (yes/no): ").strip().lower()
        if confirm == "yes":
            clear_all_data()
        else:
            print("❌ Operation cancelled")
    elif choice == "2":
        print("📊 Data summary shown above")
    elif choice == "3":
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice")

if __name__ == "__main__":
    main()
