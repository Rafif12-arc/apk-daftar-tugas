from flask import Flask, render_template, redirect, url_for, request, flash
from forms import AddTaskForm
import os
from flask_sqlalchemy import SQLAlchemy

# Konfigurasi apk
app = Flask(__name__)

app.config['SECRET_KEY'] = 'kunci_rahasia_yang_kuat'

# Konfigurasi database 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db' 
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Model database
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    done = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Task {self.id}: {self.name}>'
    
@app.route('/', methods=['GET', 'POST'])
def index():
    form = AddTaskForm()
    
    
    if form.validate_on_submit():
        new_task = Task(name=form.task_name.data)
        db.session.add(new_task) 
        db.session.commit()
        flash('Tugas berhasil ditambahkan!','success')
        return redirect(url_for('index'))
        

    tasks = Task.query.all()
    return render_template('index.html',tasks=tasks,form=form)

@app.route('/toggle/<int:task_id>')
def toggle_task(task_id):
    task = db.get_or_404(Task, task_id) 
    task.done = not task.done
    db.session.commit()
    
    flash(f'Status tugas "{task.name}" berhasil diperbarui.', 'info') 
    return redirect(url_for('index'))
#Fitur hapus
@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    task = db.get_or_404(Task, task_id)
    task_name = task.name 
    db.session.delete(task)
    db.session.commit()

    flash(f'Tugas "{task_name}" berhasil dihapus.', 'danger')
    return redirect(url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)