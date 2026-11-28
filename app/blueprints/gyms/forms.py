from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Optional, Length


class GymEnquiryForm(FlaskForm):
    membership_option = StringField('Membership option', validators=[DataRequired(), Length(max=100)])
    message = TextAreaField('Message', validators=[Optional(), Length(max=1000)])
    submit = SubmitField('Send Enquiry')
