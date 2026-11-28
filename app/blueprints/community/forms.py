from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Optional, Length, NumberRange


class CommunityGroupForm(FlaskForm):
    name = StringField('Group name', validators=[DataRequired(), Length(min=2, max=200)])
    description = TextAreaField('Description', validators=[DataRequired(), Length(max=2000)])
    category = SelectField(
        'Category',
        choices=[
            ('study', 'Study'),
            ('cultural', 'Cultural'),
            ('sports', 'Sports'),
            ('social', 'Social'),
            ('other', 'Other'),
        ],
    )
    university = StringField('University', validators=[Optional(), Length(max=200)])
    max_members = IntegerField('Max members (optional)', validators=[Optional(), NumberRange(min=2, max=5000)])
    submit = SubmitField('Create Group')
