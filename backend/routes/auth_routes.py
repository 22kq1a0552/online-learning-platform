from flask import Blueprint, request, jsonify
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token, jwt_required, JWTManager
from models import db, User

# Create Blueprint (like a mini app for routes)
auth = Blueprint('auth', __name__)

bcrypt = Bcrypt()

# SIGNUP route
@auth.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()

    name = data.get('name')
    email = data.get('email')
    password = data.get('password')
    role = data.get('role')

    # Check for missing fields
    if not all([name, email, password, role]):
        return jsonify({"error": "Please fill all fields"}), 400

    # Check if user already exists
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({"error": "Email already registered"}), 400

    # Hash the password
    hashed_pw = bcrypt.generate_password_hash(password).decode('utf-8')

    # Create a new user
    new_user = User(name=name, email=email, password=hashed_pw, role=role)
    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "User registered successfully!"}), 201


# LOGIN route
@auth.route('/login', methods=['POST'])
def login():

    data = request.get_json()

    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({"error": "User not found"}), 404

    if not bcrypt.check_password_hash(user.password, password):
        return jsonify({"error": "Incorrect password"}), 401

    token = create_access_token(
        identity=str(user.id),
        additional_claims={
            "role": user.role,
            "name": user.name
        }
    )

    return jsonify({
        "message": "Login successful!",
        "token": token,
        "user": {"id": user.id, "name": user.name, "role": user.role}
    }), 200
