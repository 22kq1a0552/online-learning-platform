from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from models import db
from routes.auth_routes import auth, bcrypt

app = Flask(__name__)
CORS(app)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///learning_platform.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'super-secret-key'  # change later for production

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# Register Blueprints (route groups)
app.register_blueprint(auth, url_prefix='/api/auth')

@app.route('/')
def home():
    return jsonify({"message": "Backend with authentication ready!"})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database ready with authentication routes!")
        app.run(debug=True, host='0.0.0.0', port=5001)

