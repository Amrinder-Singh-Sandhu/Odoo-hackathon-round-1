from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app, send_from_directory
from ..models import *
from ..forms import TicketUpdateForm, CommentForm
from ..utils import get_priority_tickets

agent_bp = Blueprint('agent', __name__, url_prefix='/agent')

@agent_bp.route('/dashboard')
def agent_dashboard():
    if 'user_id' not in session or session.get('role') not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.login'))
    
    # Get all tickets sorted by priority
    all_tickets = list(tickets.values())
    all_tickets = get_priority_tickets(all_tickets)
    
    # Filter tickets by status
    open_tickets = [t for t in all_tickets if t.status == TicketStatus.OPEN]
    in_progress_tickets = [t for t in all_tickets if t.status == TicketStatus.IN_PROGRESS]
    urgent_tickets = [t for t in all_tickets if t.urgency == UrgencyLevel.URGENT and t.status != TicketStatus.RESOLVED]
    
    # Statistics
    stats = {
        'total': len(all_tickets),
        'open': len(open_tickets),
        'in_progress': len(in_progress_tickets),
        'urgent': len(urgent_tickets),
        'resolved_today': len([t for t in all_tickets if t.resolved_at and t.resolved_at.date() == datetime.now().date()])
    }
    
    # Recent tickets (last 10)
    recent_tickets = sorted(all_tickets, key=lambda x: x.created_at, reverse=True)[:10]
    
    return render_template('agent_dashboard.html', 
                         open_tickets=open_tickets,
                         in_progress_tickets=in_progress_tickets,
                         urgent_tickets=urgent_tickets,
                         recent_tickets=recent_tickets,
                         stats=stats)

@agent_bp.route('/tickets')
def view_all_tickets():
    if 'user_id' not in session or session.get('role') not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.login'))
    
    # Filter parameters
    status_filter = request.args.get('status', 'all')
    category_filter = request.args.get('category', 'all')
    urgency_filter = request.args.get('urgency', 'all')
    
    # Get all tickets
    all_tickets = list(tickets.values())
    
    # Apply filters
    if status_filter != 'all':
        all_tickets = [t for t in all_tickets if t.status.value == status_filter]
    
    if category_filter != 'all':
        all_tickets = [t for t in all_tickets if t.category.value == category_filter]
    
    if urgency_filter != 'all':
        all_tickets = [t for t in all_tickets if t.urgency.value == urgency_filter]
    
    # Sort by priority
    all_tickets = get_priority_tickets(all_tickets)
    
    return render_template('agent_tickets.html', 
                         tickets=all_tickets,
                         status_filter=status_filter,
                         category_filter=category_filter,
                         urgency_filter=urgency_filter,
                         TicketStatus=TicketStatus,
                         TicketCategory=TicketCategory,
                         UrgencyLevel=UrgencyLevel)

@agent_bp.route('/ticket/<int:ticket_id>')
def view_ticket(ticket_id):
    if 'user_id' not in session or session.get('role') not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.login'))
    
    ticket = tickets.get(ticket_id)
    if not ticket:
        flash('Ticket not found', 'error')
        return redirect(url_for('agent.agent_dashboard'))
    
    # Get ticket owner info
    ticket_owner = users.get(ticket.user_id)
    
    # Get comments for this ticket
    ticket_comments = [c for c in comments.values() if c.ticket_id == ticket_id]
    ticket_comments.sort(key=lambda x: x.created_at)
    
    # Get comment authors
    comment_authors = {}
    for comment in ticket_comments:
        comment_authors[comment.comment_id] = users.get(comment.user_id)
    
    update_form = TicketUpdateForm()
    comment_form = CommentForm()
    
    return render_template('agent_ticket_detail.html', 
                         ticket=ticket,
                         ticket_owner=ticket_owner,
                         comments=ticket_comments,
                         comment_authors=comment_authors,
                         update_form=update_form,
                         comment_form=comment_form)

@agent_bp.route('/ticket/<int:ticket_id>/update', methods=['POST'])
def update_ticket(ticket_id):
    if 'user_id' not in session or session.get('role') not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.login'))
    
    ticket = tickets.get(ticket_id)
    if not ticket:
        flash('Ticket not found', 'error')
        return redirect(url_for('agent.agent_dashboard'))
    
    form = TicketUpdateForm()
    if form.validate_on_submit():
        # Update ticket status
        new_status = TicketStatus(form.status.data)
        ticket.update_status(new_status, session['user_id'], form.resolution_notes.data)
        
        flash(f'Ticket #{ticket_id} updated successfully!', 'success')
    
    return redirect(url_for('agent.view_ticket', ticket_id=ticket_id))

@agent_bp.route('/ticket/<int:ticket_id>/assign')
def assign_ticket(ticket_id):
    if 'user_id' not in session or session.get('role') not in ['support_agent', 'admin']:
        flash('Access denied', 'error')
        return redirect(url_for('user.login'))
    
    ticket = tickets.get(ticket_id)
    if ticket:
        ticket.assigned_agent = session['user_id']
        ticket.status = TicketStatus.IN_PROGRESS
        ticket.updated_at = datetime.now()
        flash(f'Ticket #{ticket_id} assigned to you!', 'success')
    
    return redirect(url_for('agent.view_ticket', ticket_id=ticket_id))

@agent_bp.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    try:
        return send_from_directory(current_app.config['UPLOAD_FOLDER'], filename)
    except FileNotFoundError:
        flash('Attachment not found', 'error')
        return redirect(request.referrer or url_for('agent.agent_dashboard'))
