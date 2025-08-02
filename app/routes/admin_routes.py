from flask import Blueprint, render_template, request, redirect, url_for, flash, session, jsonify
from ..models import *
from ..utils import get_priority_tickets
from datetime import datetime, timedelta

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
def admin_dashboard():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    # Overall statistics
    all_tickets = list(tickets.values())
    all_users = list(users.values())
    
    # Ticket statistics
    total_tickets = len(all_tickets)
    open_tickets = len([t for t in all_tickets if t.status == TicketStatus.OPEN])
    in_progress_tickets = len([t for t in all_tickets if t.status == TicketStatus.IN_PROGRESS])
    resolved_tickets = len([t for t in all_tickets if t.status == TicketStatus.RESOLVED])
    urgent_tickets = len([t for t in all_tickets if t.urgency == UrgencyLevel.URGENT])
    
    # User statistics
    total_users = len(all_users)
    students = len([u for u in all_users if u.role == UserRole.STUDENT])
    agents = len([u for u in all_users if u.role == UserRole.SUPPORT_AGENT])
    
    # Recent activity (last 7 days)
    week_ago = datetime.now() - timedelta(days=7)
    recent_tickets = [t for t in all_tickets if t.created_at >= week_ago]
    
    # Category breakdown
    category_stats = {}
    for category in TicketCategory:
        category_stats[category.name] = len([t for t in all_tickets if t.category == category])
    
    # Urgency breakdown
    urgency_stats = {}
    for urgency in UrgencyLevel:
        urgency_stats[urgency.name] = len([t for t in all_tickets if t.urgency == urgency])
    
    # Agent performance
    agent_stats = {}
    for user in all_users:
        if user.role == UserRole.SUPPORT_AGENT:
            assigned_tickets = [t for t in all_tickets if t.assigned_agent == user.user_id]
            resolved_by_agent = [t for t in assigned_tickets if t.status == TicketStatus.RESOLVED]
            agent_stats[user.username] = {
                'assigned': len(assigned_tickets),
                'resolved': len(resolved_by_agent)
            }
    
    stats = {
        'tickets': {
            'total': total_tickets,
            'open': open_tickets,
            'in_progress': in_progress_tickets,
            'resolved': resolved_tickets,
            'urgent': urgent_tickets
        },
        'users': {
            'total': total_users,
            'students': students,
            'agents': agents
        },
        'recent_activity': len(recent_tickets),
        'categories': category_stats,
        'urgency': urgency_stats,
        'agents': agent_stats
    }
    
    # Get recent urgent tickets
    urgent_tickets_list = [t for t in all_tickets if t.urgency == UrgencyLevel.URGENT and t.status != TicketStatus.RESOLVED]
    urgent_tickets_list = get_priority_tickets(urgent_tickets_list)[:5]
    
    return render_template('admin_dashboard.html', stats=stats, urgent_tickets=urgent_tickets_list, users=users)

@admin_bp.route('/users')
def manage_users():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    all_users = list(users.values())
    
    # Filter by role if specified
    role_filter = request.args.get('role', 'all')
    if role_filter != 'all':
        all_users = [u for u in all_users if u.role.value == role_filter]
    
    return render_template('admin_users.html', users=all_users, role_filter=role_filter, UserRole=UserRole)

@admin_bp.route('/user/<int:user_id>/promote')
def promote_user(user_id):
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    user = users.get(user_id)
    if user and user.role == UserRole.STUDENT:
        user.role = UserRole.SUPPORT_AGENT
        flash(f'User {user.username} promoted to Support Agent', 'success')
    else:
        flash('User not found or already an agent', 'error')
    
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/user/<int:user_id>/promote-to-admin')
def promote_to_admin(user_id):
    """Promote a user to admin - only existing admins can do this"""
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    user = users.get(user_id)
    if user and user.role != UserRole.ADMIN:
        user.role = UserRole.ADMIN
        # Clear room/hostel info for admin users
        user.room_number = None
        user.hostel_block = None
        flash(f'User {user.username} promoted to Administrator', 'success')
    else:
        flash('User not found or already an admin', 'error')
    
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/user/<int:user_id>/demote-from-admin')
def demote_from_admin(user_id):
    """Demote an admin to student - for security purposes"""
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    user = users.get(user_id)
    current_admin_id = session.get('user_id')
    
    # Prevent self-demotion
    if user_id == current_admin_id:
        flash('Cannot demote yourself from admin role', 'error')
        return redirect(url_for('admin.manage_users'))
    
    if user and user.role == UserRole.ADMIN:
        user.role = UserRole.STUDENT
        # Set default room info for demoted admin
        user.room_number = 'UNASSIGNED'
        user.hostel_block = 'UNASSIGNED'
        flash(f'User {user.username} demoted from Administrator to Student', 'warning')
    else:
        flash('User not found or not an admin', 'error')
    
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/reports')
def view_reports():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Admin access required', 'error')
        return redirect(url_for('user.login'))
    
    all_tickets = list(tickets.values())
    
    # Generate reports
    reports = {
        'total_tickets': len(all_tickets),
        'tickets_by_status': {},
        'tickets_by_category': {},
        'tickets_by_urgency': {},
        'resolution_time': {},
        'busiest_hostel_blocks': {}
    }
    
    # Status breakdown
    for status in TicketStatus:
        reports['tickets_by_status'][status.name] = len([t for t in all_tickets if t.status == status])
    
    # Category breakdown
    for category in TicketCategory:
        reports['tickets_by_category'][category.name] = len([t for t in all_tickets if t.category == category])
    
    # Urgency breakdown
    for urgency in UrgencyLevel:
        reports['tickets_by_urgency'][urgency.name] = len([t for t in all_tickets if t.urgency == urgency])
    
    # Hostel block analysis
    hostel_blocks = {}
    for ticket in all_tickets:
        user = users.get(ticket.user_id)
        if user and user.hostel_block:
            block = user.hostel_block
            hostel_blocks[block] = hostel_blocks.get(block, 0) + 1
    
    reports['busiest_hostel_blocks'] = dict(sorted(hostel_blocks.items(), key=lambda x: x[1], reverse=True))
    
    return render_template('admin_reports.html', reports=reports)

@admin_bp.route('/api/stats')
def api_stats():
    """API endpoint for dashboard charts"""
    if 'user_id' not in session or session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 401
    
    all_tickets = list(tickets.values())
    
    # Daily ticket creation for the last 30 days
    daily_stats = {}
    for i in range(30):
        date = (datetime.now() - timedelta(days=i)).date()
        daily_stats[date.isoformat()] = len([t for t in all_tickets if t.created_at.date() == date])
    
    return jsonify({
        'daily_tickets': daily_stats,
        'status_breakdown': {status.name: len([t for t in all_tickets if t.status == status]) for status in TicketStatus},
        'category_breakdown': {cat.name: len([t for t in all_tickets if t.category == cat]) for cat in TicketCategory}
    })
