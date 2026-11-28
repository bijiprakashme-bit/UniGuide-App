from datetime import date
from flask_wtf import FlaskForm
from wtforms import TextAreaField, DateField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError


class KitCheckoutForm(FlaskForm):
    delivery_address = TextAreaField('Delivery address', validators=[DataRequired(), Length(max=500)])
    delivery_date = DateField('Delivery date', validators=[DataRequired()])
    delivery_window = SelectField(
        'Delivery window',
        choices=[
            ('9am-12pm', '9am–12pm'),
            ('12pm-5pm', '12pm–5pm'),
            ('5pm-9pm', '5pm–9pm'),
        ],
    )
    submit = SubmitField('Place Demo Order')

    def validate_delivery_date(self, field):
        if field.data and field.data <= date.today():
            raise ValidationError('Please choose a future date.')
