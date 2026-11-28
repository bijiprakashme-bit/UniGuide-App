from datetime import date
from flask_wtf import FlaskForm
from wtforms import DateField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, ValidationError


class ViewingRequestForm(FlaskForm):
    preferred_date = DateField('Preferred date', validators=[DataRequired()])
    message = TextAreaField('Message', validators=[Optional(), Length(max=1000)])
    submit = SubmitField('Request Viewing')

    def validate_preferred_date(self, field):
        if field.data and field.data <= date.today():
            raise ValidationError('Please choose a future date.')
