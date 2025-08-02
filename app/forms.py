from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SelectField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length
from .models import TicketCategory, UrgencyLevel, UserRole

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=25)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    # Allow both student and admin registration, but hide admin links from student pages
    role = SelectField('Register as', 
                      choices=[('student', 'Student'), ('admin', 'Administrator')],
                      validators=[DataRequired()],
                      default='student')
    room_number = StringField('Room Number (Students only)', validators=[])
    hostel_block = StringField('Hostel Block (Students only)', validators=[])
    submit = SubmitField('Register')

class TicketForm(FlaskForm):
    subject = StringField('Subject', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(max=1000)])
    category = SelectField('Category', 
                          choices=[(cat.value, cat.name.replace('_', ' ').title()) for cat in TicketCategory],
                          validators=[DataRequired()])
    urgency = SelectField('Urgency Level',
                         choices=[(urg.value, urg.name.title()) for urg in UrgencyLevel],
                         validators=[DataRequired()])
    attachment = FileField('Attachment (optional)', 
                          validators=[FileAllowed(['jpg', 'jpeg', 'png', 'pdf', 'doc', 'docx'], 
                                                'Only images and documents allowed!')])
    submit = SubmitField('Submit Ticket')

class TicketUpdateForm(FlaskForm):
    status = SelectField('Status', 
                        choices=[('open', 'Open'), ('in_progress', 'In Progress'), 
                               ('resolved', 'Resolved'), ('closed', 'Closed')],
                        validators=[DataRequired()])
    resolution_notes = TextAreaField('Resolution Notes', validators=[Length(max=500)])
    submit = SubmitField('Update Ticket')

class CommentForm(FlaskForm):
    content = TextAreaField('Add Comment', validators=[DataRequired(), Length(max=500)])
    submit = SubmitField('Add Comment')
