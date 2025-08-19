from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, FloatField, SubmitField, PasswordField, EmailField, FileField
from wtforms.validators import DataRequired, Length, EqualTo



class RegisterForm(FlaskForm):
    username = StringField("Full Name", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    confirm_password = PasswordField("Confirm-Password", validators=[DataRequired(), EqualTo('password', message="password and Confirm PAssword Will same")])

    submit = SubmitField("Register")


class LoginForm(FlaskForm):
    email = EmailField("Email", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])

    submit = SubmitField("Login")


class UploadForm(FlaskForm):
    file = FileField("File")
    submit = SubmitField("Upload")