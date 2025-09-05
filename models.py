from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(20))
    time = db.Column(db.String(10))
    content = db.Column(db.String(200))
    priority = db.Column(db.String(10))
    complete = db.Column(db.Boolean, default=False)
    color = db.Column(db.String(20))