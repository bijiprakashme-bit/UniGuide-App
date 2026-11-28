from datetime import datetime
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateTimeLocalField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, NumberRange, ValidationError


class EventForm(FlaskForm):
    title = StringField('Event title', validators=[DataRequired(), Length(max=200)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(max=2000)])
    event_date = DateTimeLocalField('Date & time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    venue = StringField('Venue', validators=[DataRequired(), Length(max=200)])
    city = StringField('City', validators=[DataRequired(), Length(max=100)])
    category = SelectField(
        'Category',
        choices=[
            ('mixer', 'Mixer'),
            ('cultural', 'Cultural'),
            ('workshop', 'Workshop'),
            ('trip', 'Trip'),
            ('sports', 'Sports'),
            ('other', 'Other'),
        ],
    )
    capacity = IntegerField('Capacity', validators=[Optional(), NumberRange(min=1, max=10000)])
    submit = SubmitField('Save Event')

    def validate_event_date(self, field):
        if field.data and field.data <= datetime.now():
            raise ValidationError('Event date must be in the future.')
