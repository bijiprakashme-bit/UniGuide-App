from datetime import date
from flask_wtf import FlaskForm
from wtforms import TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, ValidationError


class GroceryCheckoutForm(FlaskForm):
    delivery_address = TextAreaField('Delivery address', validators=[DataRequired(), Length(max=500)])
    delivery_date = DateField('Delivery date', validators=[DataRequired()])
    notes = TextAreaField('Delivery notes', validators=[Optional(), Length(max=500)])
    submit = SubmitField('Place Demo Order')

    def validate_delivery_date(self, field):
        if field.data and field.data <= date.today():
            raise ValidationError('Please choose a future date.')
