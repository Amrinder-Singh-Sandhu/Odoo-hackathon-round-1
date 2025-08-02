from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app, send_from_directory
from ..models import *
from ..forms import LoginForm, RegistrationForm, TicketForm, CommentForm
from ..utils import save_file, get_priority_tickets
import os

user_bp = Blueprint('user', __name__)

@user_bp.route('/')
@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        username = form.username.data
        # Simple authentication (in real app, use proper password hashing)
        user = None
        for u in users.values():
            if u.username == username:
                user = u
                break
        
        if user:
            session['user_id'] = user.user_id
            session['username'] = user.username
            session['role'] = user.role.value
            
            if user.role == UserRole.ADMIN:
                return redirect(url_for('admin.admin_dashboard'))
            elif user.role == UserRole.SUPPORT_AGENT:
                return redirect(url_for('agent.agent_dashboard'))
            else:
                return redirect(url_for('user.dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html', form=form)

@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        # Check if username already exists
        existing_user = None
        for u in users.values():
            if u.username == form.username.data:
                existing_user = u
                break
        
        if existing_user:
            flash('Username already exists', 'error')
        else:
            # Determine role based on form selection
            if form.role.data == 'admin':
                user_role = UserRole.ADMIN
                room_number = None
                hostel_block = None
            else:
                user_role = UserRole.STUDENT
                room_number = form.room_number.data
                hostel_block = form.hostel_block.data
                
                # Validate required fields for students
                if not room_number or not hostel_block:
                    flash('Room number and hostel block are required for students', 'error')
                    return render_template('register.html', form=form)
            
            user = create_user(
                form.username.data,
                form.email.data,
                user_role,
                room_number,
                hostel_block
            )
            
            success_message = f'Registration successful as {user_role.name.title()}! Please login.'
            flash(success_message, 'success')
            return redirect(url_for('user.login'))
    
    return render_template('register.html', form=form)

@user_bp.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('user.login'))
    
    user_id = session['user_id']
    user_tickets = get_tickets_by_user(user_id)
    user_tickets = get_priority_tickets(user_tickets)
    
    # Statistics
    total_tickets = len(user_tickets)
    open_tickets = len([t for t in user_tickets if t.status == TicketStatus.OPEN])
    resolved_tickets = len([t for t in user_tickets if t.status == TicketStatus.RESOLVED])
    urgent_tickets = len([t for t in user_tickets if t.urgency == UrgencyLevel.URGENT])
    
    stats = {
        'total': total_tickets,
        'open': open_tickets,
        'resolved': resolved_tickets,
        'urgent': urgent_tickets
    }
    
    return render_template('dashboard.html', tickets=user_tickets, stats=stats)

@user_bp.route('/create_ticket', methods=['GET', 'POST'])
def create_ticket_route():
    if 'user_id' not in session:
        return redirect(url_for('user.login'))
    
    form = TicketForm()
    if form.validate_on_submit():
        user_id = session['user_id']
        
        # Handle file upload
        attachment_filename = None
        if form.attachment.data:
            attachment_filename = save_file(form.attachment.data)
        
        # Create ticket
        ticket = create_ticket(
            user_id,
            form.subject.data,
            form.description.data,
            TicketCategory(form.category.data),
            UrgencyLevel(form.urgency.data),
            attachment_filename
        )
        
        flash(f'Ticket #{ticket.ticket_id} created successfully!', 'success')
        return redirect(url_for('user.dashboard'))
    
    return render_template('create_ticket.html', form=form)

@user_bp.route('/ticket/<int:ticket_id>')
def view_ticket(ticket_id):
    if 'user_id' not in session:
        return redirect(url_for('user.login'))
    
    ticket = tickets.get(ticket_id)
    if not ticket:
        flash('Ticket not found', 'error')
        return redirect(url_for('user.dashboard'))
    
    # Check if user owns this ticket or is authorized to view it
    user_id = session['user_id']
    user_role = session.get('role')
    
    if ticket.user_id != user_id and user_role not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.dashboard'))
    
    # Get comments for this ticket
    ticket_comments = [c for c in comments.values() if c.ticket_id == ticket_id]
    ticket_comments.sort(key=lambda x: x.created_at)
    
    # Get comment authors
    comment_authors = {}
    for comment in ticket_comments:
        comment_authors[comment.comment_id] = users.get(comment.user_id)
    
    form = CommentForm()
    
    return render_template('ticket_detail.html', ticket=ticket, comments=ticket_comments, comment_authors=comment_authors, form=form)

@user_bp.route('/ticket/<int:ticket_id>/comment', methods=['POST'])
def add_comment(ticket_id):
    if 'user_id' not in session:
        return redirect(url_for('user.login'))
    
    form = CommentForm()
    if form.validate_on_submit():
        global comment_counter
        comment = Comment(comment_counter, ticket_id, session['user_id'], form.content.data)
        comments[comment_counter] = comment
        comment_counter += 1
        
        # Auto-save data
        try:
            from app.data_persistence import auto_save
            auto_save()
        except ImportError:
            pass
        
        flash('Comment added successfully!', 'success')
    
    return redirect(url_for('user.view_ticket', ticket_id=ticket_id))

@user_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('user.login'))

@user_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    try:
        return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
    except FileNotFoundError:
        flash('Attachment not found', 'error')
        return redirect(request.referrer or url_for('user.dashboard'))
