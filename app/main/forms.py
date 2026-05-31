# pyrefly: ignore [missing-import]
from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Optional

class CatForm(FlaskForm):
    name = StringField('Kedi Adı', validators=[DataRequired(message="Kedinin adı zorunludur.")])
    age = IntegerField('Yaş', validators=[Optional()])
    breed = StringField('Cins/Irk', validators=[Optional()])
    submit = SubmitField('Kedi Ekle')

class InventoryForm(FlaskForm):
    item_name = StringField('Ürün Adı', validators=[DataRequired(message="Ürün adı zorunludur.")])
    quantity = IntegerField('Miktar', default=0, validators=[DataRequired(message="Miktar zorunludur.")])
    item_type = StringField('Kategori (Mama, Kum vb.)', validators=[Optional()])
    submit = SubmitField('Stok Ekle')
