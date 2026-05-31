from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField, EmailField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
from app.models import User
from app import db
import sqlalchemy as sa

class RegistrationForm(FlaskForm):
    username = StringField('Kullanıcı Adı', validators=[DataRequired(message="Kullanıcı adı zorunludur."), Length(min=2, max=20, message="2 ile 20 karakter arasında olmalıdır.")])
    email = EmailField('E-posta', validators=[DataRequired(message="E-posta zorunludur.")])
    password = PasswordField('Şifre', validators=[DataRequired(message="Şifre zorunludur.")])
    confirm_password = PasswordField('Şifre Tekrar', validators=[DataRequired(message="Şifre tekrarı zorunludur."), EqualTo('password', message="Şifreler eşleşmiyor.")])
    submit = SubmitField('Kayıt Ol')

    def validate_username(self, username):
        user = db.session.scalar(sa.select(User).where(User.username == username.data))
        if user is not None:
            raise ValidationError('Lütfen farklı bir kullanıcı adı seçin.')

    def validate_email(self, email):
        user = db.session.scalar(sa.select(User).where(User.email == email.data))
        if user is not None:
            raise ValidationError('Lütfen farklı bir e-posta adresi kullanın.')


class LoginForm(FlaskForm):
    username = StringField('Kullanıcı Adı', validators=[DataRequired(message="Kullanıcı adı zorunludur.")])
    password = PasswordField('Şifre', validators=[DataRequired(message="Şifre zorunludur.")])
    remember_me = BooleanField('Beni Hatırla')
    submit = SubmitField('Giriş Yap')

class ChangePasswordForm(FlaskForm):
    old_password = PasswordField('Mevcut Şifre', validators=[DataRequired(message="Mevcut şifrenizi giriniz.")])
    new_password = PasswordField('Yeni Şifre', validators=[DataRequired(message="Yeni şifrenizi giriniz.")])
    confirm_new_password = PasswordField('Yeni Şifre (Tekrar)', validators=[DataRequired(message="Yeni şifrenizi tekrar giriniz."), EqualTo('new_password', message="Şifreler eşleşmiyor.")])
    submit = SubmitField('Şifreyi Değiştir')
