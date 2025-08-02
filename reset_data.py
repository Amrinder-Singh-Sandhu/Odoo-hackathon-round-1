#!/usr/bin/env python3
"""
Quick reset script to clear sample data
"""

import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.data_persistence import clear_all_data
    print("🗑️  Clearing all sample data...")
    
    if clear_all_data():
        print("✅ Data cleared! Next app start will be fresh.")
        print("💡 Only admin and agent users will be created (no sample tickets)")
    else:
        print("❌ Failed to clear data")
        
except Exception as e:
    print(f"❌ Error: {e}")
    # Manual file deletion as backup
    import os
    data_files = ['data/users.json', 'data/tickets.json', 'data/comments.json']
    for file_path in data_files:
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"✅ Manually removed {file_path}")
        except Exception as fe:
            print(f"❌ Could not remove {file_path}: {fe}")
