from datetime import date
from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, DateField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, NumberRange, ValidationError


class TravelEnquiryForm(FlaskForm):
    enquiry_type = SelectField(
        'Enquiry type',
        choices=[
            ('airport_transfer', 'Airport Transfer (Demo)'),
            ('city_pass', 'City Transit Pass Enquiry (Demo)'),
            ('tour', 'Orientation City Tour (Demo)'),
        ],
        validators=[DataRequired()],
    )
    airport = StringField('Airport (if applicable)', validators=[Optional(), Length(max=100)])
    arrival_date = DateField('Arrival / travel date', validators=[DataRequired()])
    arrival_time = StringField('Arrival time (e.g. 14:30)', validators=[Optional(), Length(max=10)])
    destination = StringField('Destination address / hall', validators=[DataRequired(), Length(max=200)])
    passengers = IntegerField('Passengers', default=1, validators=[DataRequired(), NumberRange(min=1, max=20)])
    notes = TextAreaField('Notes', validators=[Optional(), Length(max=500)])
    submit = SubmitField('Submit Demo Enquiry')

    def validate_arrival_date(self, field):
        if field.data and field.data < date.today():
            raise ValidationError('Please choose today or a future date.')
