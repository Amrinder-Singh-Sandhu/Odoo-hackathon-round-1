import os
from werkzeug.utils import secure_filename
from datetime import datetime
from .models import UrgencyLevel
from flask import current_app

def allowed_file(filename, allowed_extensions):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in allowed_extensions

def save_file(file, upload_folder=None):
    if file and allowed_file(file.filename, {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx'}):
        filename = secure_filename(file.filename)
        # Add timestamp to avoid filename conflicts
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        
        # Use the configured upload folder
        if upload_folder is None:
            upload_folder = current_app.config['UPLOAD_FOLDER']
        
        # Create upload directory if it doesn't exist
        os.makedirs(upload_folder, exist_ok=True)
        
        file_path = os.path.join(upload_folder, filename)
        file.save(file_path)
        return filename
    return None

def get_urgency_color(urgency):
    """Return CSS class for urgency level styling"""
    urgency_colors = {
        UrgencyLevel.LOW: 'success',
        UrgencyLevel.MEDIUM: 'warning',
        UrgencyLevel.HIGH: 'danger',
        UrgencyLevel.URGENT: 'dark'
    }
    return urgency_colors.get(urgency, 'secondary')

def format_datetime(dt):
    """Format datetime for display"""
    if dt:
        return dt.strftime('%Y-%m-%d %H:%M')
    return 'N/A'

def get_category_icon(category):
    """Return icon class for ticket category"""
    category_icons = {
        'room_maintenance': 'fas fa-tools',
        'food_quality': 'fas fa-utensils',
        'theft': 'fas fa-shield-alt',
        'power_outage': 'fas fa-bolt',
        'other': 'fas fa-question-circle'
    }
    return category_icons.get(category.value if hasattr(category, 'value') else category, 'fas fa-ticket-alt')

def is_urgent_ticket(urgency):
    """Check if ticket is urgent (water leakage, etc.)"""
    return urgency == UrgencyLevel.URGENT

def get_priority_tickets(tickets):
    """Sort tickets by urgency (urgent first)"""
    return sorted(tickets, key=lambda t: (
        t.urgency != UrgencyLevel.URGENT,
        t.urgency != UrgencyLevel.HIGH,
        t.urgency != UrgencyLevel.MEDIUM,
        t.created_at
    ), reverse=False)
