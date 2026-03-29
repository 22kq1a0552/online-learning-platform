from flask import Blueprint, jsonify
from models import db, Course, Lecture, Question, Progress

student = Blueprint('student', __name__)


# 🎓 Get all lectures of a course
@student.route('/course/<int:course_id>/lectures', methods=['GET'])
def get_lectures(course_id):

    course = Course.query.get(course_id)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    lectures = Lecture.query.filter_by(course_id=course_id).all()

    result = []

    for lec in lectures:
        result.append({
            "id": lec.id,
            "title": lec.title,
            "type": lec.type,
            "content": lec.content if lec.type == "reading" else None
        })

    return jsonify({
        "course": course.title,
        "lectures": result
    }), 200
from flask import request
from models import Question

# 🎓 Attempt Quiz
@student.route('/quiz/<int:lecture_id>/attempt', methods=['POST'])
def attempt_quiz(lecture_id):

    data = request.get_json()
    user_answers = data.get('answers')

    # Get questions of this lecture
    questions = Question.query.filter_by(lecture_id=lecture_id).all()

    if not questions:
        return jsonify({"error": "No questions found for this lecture"}), 404

    correct = 0
    total = len(questions)

    correct_answers = []

    for q in questions:
        correct_answers.append(q.correct_answer)

    # Compare answers
    for i in range(min(len(user_answers), total)):
        if user_answers[i] == correct_answers[i]:
            correct += 1

    # Calculate score
    score = (correct / total) * 100

    # Pass / Fail logic
    result = "PASS" if score >= 70 else "FAIL"

    return jsonify({
        "score": score,
        "correct_answers": correct,
        "total_questions": total,
        "result": result
    }), 200
from models import Progress
from flask_jwt_extended import jwt_required, get_jwt_identity

# 🎓 Mark lecture as completed
@student.route('/lecture/<int:lecture_id>/complete', methods=['POST'])
@jwt_required()
def complete_lecture(lecture_id):

    user_id = int(get_jwt_identity())

    data = request.get_json()
    course_id = data.get('course_id')

    # Check existing progress
    progress = Progress.query.filter_by(
        student_id=user_id,
        course_id=course_id
    ).first()

    if not progress:
        progress = Progress(
            student_id=user_id,
            course_id=course_id,
            completed_lectures=0
        )
        db.session.add(progress)

    # Increment completed lectures
    progress.completed_lectures += 1

    db.session.commit()

    return jsonify({"message": "Lecture marked as completed!"}), 200
# 🎓 Get student progress
@student.route('/progress/<int:course_id>', methods=['GET'])
@jwt_required()
def get_progress(course_id):

    user_id = int(get_jwt_identity())

    progress = Progress.query.filter_by(
        student_id=user_id,
        course_id=course_id
    ).first()

    if not progress:
        return jsonify({
            "completed": 0,
            "total": 0,
            "progress": "0/0"
        }), 200

    total_lectures = Lecture.query.filter_by(course_id=course_id).count()

    return jsonify({
        "completed": progress.completed_lectures,
        "total": total_lectures,
        "progress": f"{progress.completed_lectures}/{total_lectures}"
    }), 200