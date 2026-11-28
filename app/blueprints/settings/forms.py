from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SelectField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, EqualTo, Regexp


class ProfileForm(FlaskForm):
    display_name = StringField('Display name', validators=[DataRequired(), Length(min=2, max=100)])
    university = StringField('University', validators=[Optional(), Length(max=200)])
    course = StringField('Course', validators=[Optional(), Length(max=200)])
    city = StringField('City', validators=[Optional(), Length(max=100)])
    arrival_date = DateField('Arrival date', validators=[Optional()])
    bio = TextAreaField('Bio', validators=[Optional(), Length(max=500)])
    dietary_preference = SelectField(
        'Dietary preference',
        choices=[
            ('none', 'No preference'),
            ('vegetarian', 'Vegetarian'),
            ('vegan', 'Vegan'),
            ('halal', 'Halal'),
            ('kosher', 'Kosher'),
            ('gluten-free', 'Gluten-free'),
        ],
    )
    submit = SubmitField('Save changes')


class PasswordChangeForm(FlaskForm):
    current_password = PasswordField('Current password', validators=[DataRequired()])
    new_password = PasswordField(
        'New password',
        validators=[
            DataRequired(),
            Length(min=8),
            Regexp(r'(?=.*[A-Z])(?=.*[0-9])', message='Must have at least one uppercase letter and one digit.'),
        ],
    )
    confirm_password = PasswordField(
        'Confirm new password',
        validators=[DataRequired(), EqualTo('new_password', message='Passwords must match.')],
    )
    submit = SubmitField('Change password')


class NotificationPrefsForm(FlaskForm):
    notify_events = BooleanField('Event updates & reminders')
    notify_housing = BooleanField('Housing alerts & viewing updates')
    notify_orders = BooleanField('Grocery & kit order updates')
    submit = SubmitField('Save notification preferences')
