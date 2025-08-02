#!/usr/bin/env python3
"""
Test script for data persistence functionality
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.models import *
    from app.data_persistence import save_data, load_data
    print("✅ All imports successful")
    
    # Test data creation
    print("\n🔧 Testing data creation...")
    
    # Create a test user
    test_user = create_user("test_user", "test@example.com", UserRole.STUDENT, "A100", "Block A")
    print(f"Created user: {test_user.username}")
    
    # Create a test ticket
    test_ticket = create_ticket(
        test_user.user_id,
        "Test Ticket",
        "This is a test ticket for data persistence",
        TicketCategory.MAINTENANCE,
        UrgencyLevel.MEDIUM
    )
    print(f"Created ticket: {test_ticket.subject}")
    
    # Save data
    print("\n💾 Saving data...")
    save_data()
    print("Data saved successfully!")
    
    # Clear data
    print("\n🗑️ Clearing in-memory data...")
    users.clear()
    tickets.clear()
    comments.clear()
    print(f"Users: {len(users)}, Tickets: {len(tickets)}, Comments: {len(comments)}")
    
    # Load data
    print("\n📁 Loading data...")
    load_data()
    print(f"Loaded - Users: {len(users)}, Tickets: {len(tickets)}, Comments: {len(comments)}")
    
    # Verify data
    if users and tickets:
        print("✅ Data persistence test successful!")
        print(f"User: {list(users.values())[0].username}")
        print(f"Ticket: {list(tickets.values())[0].subject}")
    else:
        print("❌ Data persistence test failed!")
        
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
