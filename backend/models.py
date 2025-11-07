from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# 1️⃣ User Model
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # 'instructor' or 'student'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    courses = db.relationship('Course', backref='instructor', lazy=True)
    progress_records = db.relationship('Progress', backref='student', lazy=True)

# 2️⃣ Course Model
class Course(db.Model):
    __tablename__ = 'courses'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    instructor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    lectures = db.relationship('Lecture', backref='course', lazy=True)

# 3️⃣ Lecture Model
class Lecture(db.Model):
    __tablename__ = 'lectures'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # 'reading' or 'quiz'
    content = db.Column(db.Text, nullable=True)  # for reading type
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)

    questions = db.relationship('Question', backref='lecture', lazy=True)

# 4️⃣ Question Model
class Question(db.Model):
    __tablename__ = 'questions'
    id = db.Column(db.Integer, primary_key=True)
    lecture_id = db.Column(db.Integer, db.ForeignKey('lectures.id'), nullable=False)
    question_text = db.Column(db.String(300), nullable=False)
    options = db.Column(db.Text, nullable=False)  # comma-separated options
    correct_answer = db.Column(db.String(100), nullable=False)

# 5️⃣ Progress Model
class Progress(db.Model):
    __tablename__ = 'progress'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('courses.id'), nullable=False)
    completed_lectures = db.Column(db.Integer, default=0)
    score = db.Column(db.Float, default=0.0)
