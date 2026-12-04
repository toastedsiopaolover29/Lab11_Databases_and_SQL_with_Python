from flask_wtf import FlaskForm
from flask_wtf.file import (
    FileField,
    FileAllowed,
    FileRequired
)
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired


class ProfileForm(FlaskForm):

    display_name = StringField(
        "Display Name",
        validators=[DataRequired()]
    )

    image = FileField(
        "Profile Picture",
        validators=[
            FileRequired(),
            FileAllowed(
                ["jpg", "jpeg", "png"],
                "Images only!"
            )
        ]
    )

    submit = SubmitField(
        "Save Profile"
    )
