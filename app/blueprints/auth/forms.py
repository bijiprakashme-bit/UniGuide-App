from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, EmailField
from wtforms.validators import DataRequired, Length, EqualTo, Optional, Regexp, ValidationError
from wtforms import validators
import re as _re
from app.models.user import User


# Custom email validator that accepts any syntactically valid email including
# .local and other reserved/non-public TLDs used for demo accounts.
def _loose_email(form, field):
    val = (field.data or "").strip()
    if not val or not _re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", val):
        raise ValidationError("Please enter a valid email address.")


class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired(), _loose_email, Length(max=254)])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember me')
    submit = SubmitField('Sign In')


class RegistrationForm(FlaskForm):
    display_name = StringField('Full name', validators=[DataRequired(), Length(min=2, max=100)])
    email = EmailField('Email', validators=[DataRequired(), _loose_email, Length(max=254)])
    password = PasswordField(
        'Password',
        validators=[
            DataRequired(),
            Length(min=8),
            Regexp(r'(?=.*[A-Z])(?=.*[0-9])', message='Must have at least one uppercase letter and one digit.'),
        ],
    )
    confirm = PasswordField('Confirm password', validators=[DataRequired(), EqualTo('password', message='Passwords must match.')])
    university = StringField('University', validators=[Optional(), Length(max=200)])
    submit = SubmitField('Create Account')

    def validate_email(self, field):
        if User.query.filter_by(email=field.data.lower().strip()).first():
            raise ValidationError('An account with this email already exists.')
