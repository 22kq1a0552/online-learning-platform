from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# Step 1: Initialize Flask app
app = Flask(__name__)

# Step 2: Allow frontend (React) to talk to backend
CORS(app)

# Step 3: Configure SQLite database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///learning_platform.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Step 4: Initialize database
db = SQLAlchemy(app)

# Step 5: Create a simple test route
@app.route('/')
def home():
    return jsonify({"message": "Backend is running successfully!"})

# Step 6: Run the Flask app
if __name__ == '__main__':
    app.run(debug=True)
