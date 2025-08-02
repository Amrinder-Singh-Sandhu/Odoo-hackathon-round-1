from datetime import datetime
from enum import Enum

class TicketStatus(Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class TicketCategory(Enum):
    ROOM_MAINTENANCE = "room_maintenance"
    FOOD_QUALITY = "food_quality"
    THEFT = "theft"
    POWER_OUTAGE = "power_outage"
    OTHER = "other"

class UrgencyLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class UserRole(Enum):
    STUDENT = "student"
    SUPPORT_AGENT = "support_agent"
    ADMIN = "admin"

class User:
    def __init__(self, user_id, username, email, role, room_number=None, hostel_block=None):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.role = role
        self.room_number = room_number
        self.hostel_block = hostel_block
        self.created_at = datetime.now()

class Ticket:
    def __init__(self, ticket_id, user_id, subject, description, category, urgency=UrgencyLevel.MEDIUM, attachment=None):
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.subject = subject
        self.description = description
        self.category = category
        self.urgency = urgency
        self.status = TicketStatus.OPEN
        self.attachment = attachment
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
        self.assigned_agent = None
        self.resolution_notes = None
        self.resolved_at = None

    def update_status(self, new_status, agent_id=None, notes=None):
        self.status = new_status
        self.updated_at = datetime.now()
        if agent_id:
            self.assigned_agent = agent_id
        if notes:
            self.resolution_notes = notes
        if new_status == TicketStatus.RESOLVED:
            self.resolved_at = datetime.now()
        
        # Auto-save data
        try:
            from app.data_persistence import auto_save
            auto_save()
        except ImportError:
            pass

class Comment:
    def __init__(self, comment_id, ticket_id, user_id, content):
        self.comment_id = comment_id
        self.ticket_id = ticket_id
        self.user_id = user_id
        self.content = content
        self.created_at = datetime.now()

# In-memory storage (in a real app, this would be a database)
users = {}
tickets = {}
comments = {}
ticket_counter = 1
user_counter = 1
comment_counter = 1

def create_user(username, email, role, room_number=None, hostel_block=None):
    global user_counter
    user = User(user_counter, username, email, role, room_number, hostel_block)
    users[user_counter] = user
    user_counter += 1
    
    # Auto-save data
    try:
        from .data_persistence import auto_save
        auto_save()
    except ImportError:
        pass
    
    return user

def create_admin_user(username, email):
    """
    Create an admin user - can only be called programmatically, not through web interface
    This is the secure way to create admin accounts
    """
    return create_user(username, email, UserRole.ADMIN)

def create_ticket(user_id, subject, description, category, urgency=UrgencyLevel.MEDIUM, attachment=None):
    global ticket_counter
    ticket = Ticket(ticket_counter, user_id, subject, description, category, urgency, attachment)
    tickets[ticket_counter] = ticket
    ticket_counter += 1
    
    # Auto-save data
    try:
        from .data_persistence import auto_save
        auto_save()
    except ImportError:
        pass
    
    return ticket

def get_tickets_by_user(user_id):
    return [ticket for ticket in tickets.values() if ticket.user_id == user_id]

def get_tickets_by_urgency(urgency_level):
    return [ticket for ticket in tickets.values() if ticket.urgency == urgency_level]

def get_tickets_by_category(category):
    return [ticket for ticket in tickets.values() if ticket.category == category]

def get_open_tickets():
    return [ticket for ticket in tickets.values() if ticket.status == TicketStatus.OPEN]
