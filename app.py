from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///planner.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# 🧠 Task model based on hourly planner
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(20), nullable=False)
    time_slot = db.Column(db.String(10), nullable=False)  # e.g. "09:00 AM"
    content = db.Column(db.String(200), nullable=True)
    color = db.Column(db.String(20), default='gray')
    complete = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f"<Task {self.date} {self.time_slot}>"

# 🏠 Homepage: shows planner for selected date
@app.route('/', methods=['GET', 'POST'])
def index():
    selected_date = request.form.get('date') or datetime.today().strftime('%Y-%m-%d')
    tasks = Task.query.filter_by(date=selected_date).order_by(Task.time_slot).all()

    # If no tasks exist for the date, prefill empty slots
    if not tasks:
        time_slots = [f"{hour:02d}:00 {'AM' if hour < 12 else 'PM'}" for hour in range(9, 22)]
        for slot in time_slots:
            db.session.add(Task(date=selected_date, time_slot=slot))
        db.session.commit()
        tasks = Task.query.filter_by(date=selected_date).order_by(Task.time_slot).all()

    return render_template('index.html', tasks=tasks, selected_date=selected_date)

# ✅ Update task content, color, or completion
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    task = Task.query.get_or_404(id)
    task.content = request.form.get('content', '').strip()
    task.color = request.form.get('color', task.color)
    task.complete = 'complete' in request.form
    db.session.commit()
    return redirect('/')

# 🗑️ Delete a task (optional)
@app.route('/delete/<int:id>')
def delete(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect('/')

# 🧭 Custom 404 page
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

# 🚀 Run the app
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
