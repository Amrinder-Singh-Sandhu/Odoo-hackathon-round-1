# Quick Admin Creation Commands
# Copy and paste these commands in Python console

# Import required modules
from app.models import create_user, UserRole

# Create admin user (replace with your details)
new_admin = create_user('your_username', 'your_email@example.com', UserRole.ADMIN)
print(f"Admin created: {new_admin.username} with ID: {new_admin.user_id}")

# Example:
# admin_john = create_user('john_admin', 'john@quickdesk.com', UserRole.ADMIN)
# admin_sarah = create_user('sarah_admin', 'sarah@quickdesk.com', UserRole.ADMIN)
