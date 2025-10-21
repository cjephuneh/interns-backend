from flask import Flask, request, jsonify, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager, create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from config import Config
from models import db, User

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
bcrypt = Bcrypt(app)
jwt = JWTManager(app)


# Register a new user
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    bio = data.get('bio')
    if not username or not email or not password:
        return jsonify({'error': 'Missing required fields'}), 400
    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already exists'}), 400
    user = User(username=username, email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return jsonify({'message': 'User registered successfully'}), 201

# Login a user
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    if not username or not password:
        return jsonify({'error': 'Missing required fields'}), 400
    user = User.query.filter_by(username=username).first()
    if not user or not user.check_password(password):
        return jsonify({'error': 'Invalid username or password'}), 401
    access_token = create_access_token(identity=str(user.id))
    refresh_token = create_refresh_token(identity=str(user.id))
    return jsonify({'message': 'Login successful', 'access_token': access_token, 'refresh_token': refresh_token}), 200

# Update a user's profile
@app.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    data = request.json
    email = data.get('email')
    bio = data.get('bio')
    avatar = data.get('avatar')
    user = User.query.get_or_404(int(get_jwt_identity()))
    user.email = email
    user.bio = bio
    user.avatar = avatar
    db.session.commit()
    return jsonify({'message': 'Profile updated successfully'}), 200

# Get a user's profile
@app.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    user = User.query.get_or_404(int(get_jwt_identity()))    
    return jsonify({'username': user.username, 'email': user.email, 'bio': user.bio, 'avatar': user.avatar}), 200

# Delete a user's account
@app.route('/profile', methods=['DELETE'])
@jwt_required()
def delete_profile():
    user = User.query.get_or_404(int(get_jwt_identity()))
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'Account deleted successfully'}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)