from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length


class SupportTicketForm(FlaskForm):
    subject = StringField('Subject', validators=[DataRequired(), Length(min=3, max=200)])
    category = SelectField(
        'Category',
        choices=[
            ('general', 'General'),
            ('housing', 'Housing'),
            ('groceries', 'Groceries'),
            ('kits', 'First-Night Kits'),
            ('events', 'Events'),
            ('account', 'Account & Settings'),
        ],
    )
    body = TextAreaField('Message', validators=[DataRequired(), Length(min=10, max=2000)])
    submit = SubmitField('Submit Ticket')


class TicketReplyForm(FlaskForm):
    body = TextAreaField('Reply', validators=[DataRequired(), Length(min=2, max=2000)])
    submit = SubmitField('Send Reply')
