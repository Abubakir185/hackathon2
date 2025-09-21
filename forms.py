from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, FileField
from wtforms.validators import InputRequired, Length, Email, EqualTo, DataRequired, Regexp
from flask_wtf.file import FileAllowed

class RegisterForm(FlaskForm):
    full_name = StringField('Foydalanuvchi toliq ismi', validators=[InputRequired(), Length(min=3, max=100)])
    email = StringField('Email', validators=[InputRequired(), Email()])
    contact = StringField("Telefon raqamingiz", validators=[DataRequired(message="Telefon raqamni kiriting"), Regexp(r'^\+998\d{9}$', message="Telefon raqam formati noto‘g‘ri! (+998901234567 shaklida kiriting)")])
    password = PasswordField('Parol', validators=[InputRequired(), Length(min=6)])
    confirm = PasswordField('Parolni tasdiqlang', validators=[EqualTo('password')])
    submit = SubmitField("Ro'yxatdan o'tish")


class LoginForm(FlaskForm):
    email = StringField('Email', validators=[InputRequired(), Email()])
    password = PasswordField('Parol', validators=[InputRequired()])
    submit = SubmitField('Kirish')


class ItemForm(FlaskForm):
    name = StringField('Sarlavha', validators=[InputRequired(), Length(min=3, max=100)])
    description = StringField('Tavsif', validators=[InputRequired(), Length(min=10)])
    category = SelectField('Kategoriya', coerce=int)
    image_path = FileField('Rasm', validators=[FileAllowed(['jpg', 'png', 'jpeg'], 'Faqat rasm yuklang!')])
    location_text = StringField('Joylashuv', validators=[Length(max=120)])
    submit = SubmitField("Yaratish")

