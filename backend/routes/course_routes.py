from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import db, User, Course, Lecture, Question

# Create Blueprint
course = Blueprint('course', __name__)


# 🧑‍🏫 Create a new course (Instructor only)
@course.route('/create-course', methods=['POST'])
@jwt_required()
def create_course():

    # Get logged-in user id from JWT
    user_id = int(get_jwt_identity())

    # Fetch full user from database
    user = User.query.get(user_id)

    # Allow only instructors
    if user.role != 'instructor':
        return jsonify({"error": "Access denied: Only instructors can create courses."}), 403

    data = request.get_json()

    title = data.get('title')
    description = data.get('description')

    if not title or not description:
        return jsonify({"error": "Please provide title and description."}), 400

    # Create course
    new_course = Course(
        title=title,
        description=description,
        instructor_id=user.id
    )

    db.session.add(new_course)
    db.session.commit()

    return jsonify({"message": "Course created successfully!"}), 201


# 📘 Add a lecture to a course
@course.route('/add-lecture/<int:course_id>', methods=['POST'])
@jwt_required()
def add_lecture(course_id):

    user_id = int(get_jwt_identity())
    user = User.query.get(user_id)

    # Only instructors allowed
    if user.role != 'instructor':
        return jsonify({"error": "Only instructors can add lectures."}), 403

    data = request.get_json()

    title = data.get('title')
    lecture_type = data.get('type')
    content = data.get('content')
    questions = data.get('questions')

    # Check course ownership
    course = Course.query.get(course_id)

    if not course:
        return jsonify({"error": "Course not found"}), 404

    if course.instructor_id != user.id:
        return jsonify({"error": "Permission denied"}), 403

    # Create lecture
    new_lecture = Lecture(
        title=title,
        type=lecture_type,
        content=content,
        course_id=course_id
    )

    db.session.add(new_lecture)
    db.session.commit()

    # Add quiz questions
    if lecture_type == "quiz" and questions:

        for q in questions:

            new_question = Question(
                lecture_id=new_lecture.id,
                question_text=q['question_text'],
                options=",".join(q['options']),
                correct_answer=q['correct_answer']
            )

            db.session.add(new_question)

        db.session.commit()

    return jsonify({"message": "Lecture added successfully!"}), 201


# 📋 List all courses
@course.route('/courses', methods=['GET'])
def list_courses():

    courses = Course.query.all()

    output = []

    for c in courses:
        output.append({
            "id": c.id,
            "title": c.title,
            "description": c.description,
            "instructor": c.instructor.name
        })

    return jsonify({"courses": output}), 200