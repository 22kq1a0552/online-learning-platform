from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from models import db
from routes.auth_routes import auth, bcrypt
from routes.course_routes import course 
from routes.student_routes import student # NEW import

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///learning_platform.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'super-secret-key'

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Register Blueprints
app.register_blueprint(auth, url_prefix='/api/auth')
app.register_blueprint(course, url_prefix='/api/course')
app.register_blueprint(student, url_prefix='/api/student')  # NEW route group

@app.route('/')
def home():
    return jsonify({"message": "Backend with course management ready!"})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database ready with instructor routes!")
    app.run(debug=True, host='0.0.0.0', port=5001)
