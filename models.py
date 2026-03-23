from datetime import date
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class DailyEntry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, unique=True, nullable=False, default=date.today)
    physical_energy = db.Column(db.Integer, nullable=False, default=5)
    mental_load = db.Column(db.Integer, nullable=False, default=5)
    depression = db.Column(db.Integer, nullable=False, default=5)
    anxiety = db.Column(db.Integer, nullable=False, default=5)
    overwhelmed = db.Column(db.Integer, nullable=False, default=5)
    engagement = db.Column(db.Integer, nullable=False, default=5)
    hours_worked = db.Column(db.Float, nullable=False, default=0)
    km_jogged = db.Column(db.Float, nullable=False, default=0)
