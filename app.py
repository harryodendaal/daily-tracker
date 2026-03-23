import os
from datetime import date, timedelta
from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, DailyEntry

app = Flask(__name__)
app.config['SECRET_KEY'] = 'tracker-local-secret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tracker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

FIELDS = [
    ('physical_energy', 'Physical Energy'),
    ('mental_load', 'Mental Load'),
    ('depression', 'Depression'),
    ('anxiety', 'Anxiety'),
    ('overwhelmed', 'Overwhelmed'),
    ('engagement', 'Engagement'),
    ('hours_worked', 'Hours Worked'),
    ('km_jogged', 'Km Jogged'),
]


@app.route('/')
def index():
    today = date.today()
    entry = DailyEntry.query.filter_by(date=today).first()
    return render_template('form.html', entry=entry, today=today, fields=FIELDS)


@app.route('/save', methods=['POST'])
def save():
    today = date.today()
    entry = DailyEntry.query.filter_by(date=today).first()
    if not entry:
        entry = DailyEntry(date=today)
        db.session.add(entry)

    entry.physical_energy = int(request.form.get('physical_energy', 5))
    entry.mental_load = int(request.form.get('mental_load', 5))
    entry.depression = int(request.form.get('depression', 5))
    entry.anxiety = int(request.form.get('anxiety', 5))
    entry.overwhelmed = int(request.form.get('overwhelmed', 5))
    entry.engagement = int(request.form.get('engagement', 5))
    entry.hours_worked = float(request.form.get('hours_worked', 0))
    entry.km_jogged = float(request.form.get('km_jogged', 0))

    db.session.commit()
    return redirect(url_for('dashboard'))


@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', fields=FIELDS)


@app.route('/api/data')
def api_data():
    entries = DailyEntry.query.order_by(DailyEntry.date.asc()).all()
    data = {
        'dates': [e.date.strftime('%d %b') for e in entries],
        'physical_energy': [e.physical_energy for e in entries],
        'mental_load': [e.mental_load for e in entries],
        'depression': [e.depression for e in entries],
        'anxiety': [e.anxiety for e in entries],
        'overwhelmed': [e.overwhelmed for e in entries],
        'engagement': [e.engagement for e in entries],
        'hours_worked': [e.hours_worked for e in entries],
        'km_jogged': [e.km_jogged for e in entries],
    }
    return jsonify(data)


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, port=5001)
