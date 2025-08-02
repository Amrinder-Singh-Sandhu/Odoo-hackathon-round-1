# QuickDesk - Hostel Complaint Management System

QuickDesk is a simple, easy-to-use help desk solution designed specifically for hostel management where students can raise support tickets, and support staff can manage and resolve them efficiently.

## Features

### For Students (End Users)
- Create and track support tickets
- Report various hostel issues:
  - **Room Maintenance**: Broken fans, dirty toilets, plumbing issues
  - **Food Quality**: Poor food quality in mess hall
  - **Theft**: Security-related incidents
  - **Power Outage**: Electrical issues and power failures
- Set urgency levels (Low, Medium, High, **Urgent** for critical issues like water leakage)
- Attach files to tickets (images, documents)
- View ticket status and updates
- Comment on tickets

### For Support Agents
- View and manage all support tickets
- Filter tickets by status, category, and urgency
- Assign tickets to themselves
- Update ticket status and add resolution notes
- Priority-based ticket queue (urgent tickets first)

### For Administrators
- Complete system overview and analytics
- User management (promote students to support agents)
- Detailed reports and statistics
- Monitor ticket trends and hostel block performance

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd quickdesk
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python run.py
   ```

4. **Access the application**
   - Open your web browser
   - Go to `http://localhost:5000`
   - Use the demo credentials provided below

## Demo Credentials

The application comes with pre-loaded demo data:

### Admin Account
- **Username**: `admin`
- **Password**: `password`
- **Access**: Full system administration

### Support Agent Account
- **Username**: `agent1`
- **Password**: `password`
- **Access**: Ticket management and resolution

### Student Accounts
- **Username**: `john_doe` or `jane_smith`
- **Password**: `password`
- **Access**: Create and track personal tickets

## Sample Tickets

The system includes sample tickets demonstrating different scenarios:

1. **Broken Fan in Room A101** (High urgency)
2. **Water Leakage in Bathroom** (Urgent - demonstrates bonus twist)
3. **Poor Food Quality in Mess** (Medium urgency)
4. **Power Outage in Block B** (Urgent)
5. **Laptop Stolen from Room** (High urgency)

## Urgency Levels

- **Low**: Minor issues that can wait
- **Medium**: Standard issues requiring attention
- **High**: Important issues needing quick resolution
- **Urgent**: Critical issues requiring immediate attention (e.g., water leakage, power outage)

## Ticket Categories

1. **Room Maintenance**: Broken fans, faulty plumbing, room repairs
2. **Food Quality**: Mess hall complaints, food safety issues
3. **Theft**: Security incidents, stolen items
4. **Power Outage**: Electrical failures, power supply issues
5. **Other**: Miscellaneous complaints

## File Structure

```
quickdesk/
├── app/
│   ├── templates/          # HTML templates
│   ├── static/            # CSS, JS, uploads
│   ├── routes/            # Application routes
│   ├── models.py          # Data models
│   ├── forms.py           # Web forms
│   ├── utils.py           # Utility functions
│   └── __init__.py        # Flask app factory
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── run.py                # Application entry point
└── README.md             # This file
```

## Key Features Implementation

### Bonus Twist: Urgency Tags
- **Urgent** priority level for critical issues like water leakage
- Visual indicators with color coding
- Priority-based sorting (urgent tickets appear first)
- Special handling for urgent tickets in dashboard

### Hostel-Specific Categories
- Room maintenance for typical hostel issues
- Food quality for mess hall complaints
- Theft for security concerns
- Power outage for utility issues

### User Roles
- **Students**: Create and track tickets
- **Support Agents**: Manage and resolve tickets
- **Administrators**: System oversight and user management

## Usage Instructions

### For Students:
1. Register with room number and hostel block
2. Login and access the dashboard
3. Click "Create Ticket" to report issues
4. Select appropriate category and urgency
5. Add description and optional attachments
6. Track ticket progress in dashboard

### For Support Staff:
1. Login with agent credentials
2. View urgent tickets first in dashboard
3. Assign tickets to yourself
4. Update ticket status as you work
5. Add resolution notes when completing tickets

### For Administrators:
1. Login with admin credentials
2. Monitor overall system statistics
3. View reports by category and urgency
4. Manage users and promote agents
5. Analyze hostel block performance

## Technical Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Forms**: Flask-WTF with WTForms
- **Icons**: Font Awesome
- **Storage**: In-memory (for demo purposes)

## Future Enhancements

- Database integration (PostgreSQL/MySQL)
- Email notifications
- Mobile app
- Real-time chat support
- File upload size limits
- Advanced reporting and analytics
- Multi-language support

## Support

For questions or issues with the application, please create a ticket through the system or contact the development team.

---

**QuickDesk** - Making hostel life easier, one ticket at a time! 🏠✨
