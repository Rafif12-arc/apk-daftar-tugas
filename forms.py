from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Length

class AddTaskForm(FlaskForm):
    # Inputan nama tugas
    task_name = StringField(
        'Nama Tugas', 
        validators=[
            DataRequired(message="Nama tugas tidak boleh kosong."),
            Length(min=3, max=100, message="Nama tugas harus antara 3 dan 100 karakter.")
        ]
    )
    submit = SubmitField('Tambah Tugas')