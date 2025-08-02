import json
import os
from datetime import datetime
from .models import User, Ticket, Comment, UserRole, TicketStatus, TicketCategory, UrgencyLevel

# File paths for data persistence
DATA_DIR = 'data'
USERS_FILE = os.path.join(DATA_DIR, 'users.json')
TICKETS_FILE = os.path.join(DATA_DIR, 'tickets.json')
COMMENTS_FILE = os.path.join(DATA_DIR, 'comments.json')

def ensure_data_dir():
    """Ensure data directory exists"""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def serialize_datetime(obj):
    """Convert datetime objects to string for JSON serialization"""
    if isinstance(obj, datetime):
        return obj.isoformat()
    return obj

def deserialize_datetime(date_string):
    """Convert string back to datetime object"""
    if date_string:
        return datetime.fromisoformat(date_string)
    return None

def save_data():
    """Save all data to JSON files"""
    ensure_data_dir()
    
    from .models import users, tickets, comments
    
    # Save users
    users_data = {}
    for user_id, user in users.items():
        users_data[user_id] = {
            'user_id': user.user_id,
            'username': user.username,
            'email': user.email,
            'role': user.role.value,
            'room_number': user.room_number,
            'hostel_block': user.hostel_block,
            'created_at': serialize_datetime(user.created_at)
        }
    
    with open(USERS_FILE, 'w') as f:
        json.dump(users_data, f, indent=2)
    
    # Save tickets
    tickets_data = {}
    for ticket_id, ticket in tickets.items():
        tickets_data[ticket_id] = {
            'ticket_id': ticket.ticket_id,
            'user_id': ticket.user_id,
            'subject': ticket.subject,
            'description': ticket.description,
            'category': ticket.category.value,
            'urgency': ticket.urgency.value,
            'status': ticket.status.value,
            'attachment': ticket.attachment,
            'created_at': serialize_datetime(ticket.created_at),
            'updated_at': serialize_datetime(ticket.updated_at),
            'assigned_agent': ticket.assigned_agent,
            'resolved_at': serialize_datetime(getattr(ticket, 'resolved_at', None))
        }
    
    with open(TICKETS_FILE, 'w') as f:
        json.dump(tickets_data, f, indent=2)
    
    # Save comments
    comments_data = {}
    for comment_id, comment in comments.items():
        comments_data[comment_id] = {
            'comment_id': comment.comment_id,
            'ticket_id': comment.ticket_id,
            'user_id': comment.user_id,
            'content': comment.content,
            'created_at': serialize_datetime(comment.created_at)
        }
    
    with open(COMMENTS_FILE, 'w') as f:
        json.dump(comments_data, f, indent=2)

def load_data():
    """Load all data from JSON files"""
    from .models import users, tickets, comments
    import app.models as models
    
    # Load users
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, 'r') as f:
            users_data = json.load(f)
            
        for user_id_str, user_data in users_data.items():
            user_id = int(user_id_str)
            user = User(
                user_id,
                user_data['username'],
                user_data['email'],
                UserRole(user_data['role']),
                user_data.get('room_number'),
                user_data.get('hostel_block')
            )
            user.created_at = deserialize_datetime(user_data.get('created_at'))
            users[user_id] = user
            
            # Update counter
            if user_id >= models.user_counter:
                models.user_counter = user_id + 1
    
    # Load tickets
    if os.path.exists(TICKETS_FILE):
        with open(TICKETS_FILE, 'r') as f:
            tickets_data = json.load(f)
            
        for ticket_id_str, ticket_data in tickets_data.items():
            ticket_id = int(ticket_id_str)
            ticket = Ticket(
                ticket_id,
                ticket_data['user_id'],
                ticket_data['subject'],
                ticket_data['description'],
                TicketCategory(ticket_data['category']),
                UrgencyLevel(ticket_data['urgency']),
                ticket_data.get('attachment')
            )
            ticket.status = TicketStatus(ticket_data['status'])
            ticket.created_at = deserialize_datetime(ticket_data.get('created_at'))
            ticket.updated_at = deserialize_datetime(ticket_data.get('updated_at'))
            ticket.assigned_agent = ticket_data.get('assigned_agent')
            ticket.resolved_at = deserialize_datetime(ticket_data.get('resolved_at'))
            tickets[ticket_id] = ticket
            
            # Update counter
            if ticket_id >= models.ticket_counter:
                models.ticket_counter = ticket_id + 1
    
    # Load comments
    if os.path.exists(COMMENTS_FILE):
        with open(COMMENTS_FILE, 'r') as f:
            comments_data = json.load(f)
            
        for comment_id_str, comment_data in comments_data.items():
            comment_id = int(comment_id_str)
            comment = Comment(
                comment_id,
                comment_data['ticket_id'],
                comment_data['user_id'],
                comment_data['content']
            )
            comment.created_at = deserialize_datetime(comment_data.get('created_at'))
            comments[comment_id] = comment
            
            # Update counter
            if comment_id >= models.comment_counter:
                models.comment_counter = comment_id + 1

def auto_save():
    """Automatically save data after operations"""
    try:
        save_data()
    except Exception as e:
        print(f"Warning: Could not save data - {e}")

def clear_all_data():
    """Clear all persisted data files"""
    try:
        for file_path in [USERS_FILE, TICKETS_FILE, COMMENTS_FILE]:
            if os.path.exists(file_path):
                os.remove(file_path)
        print("✅ All data files cleared successfully!")
        return True
    except Exception as e:
        print(f"❌ Error clearing data: {e}")
        return False
