from flask import Blueprint, jsonify, request
from app.models.user import User
from app import db

register_blueprint = Blueprint('register', __name__)

@register_blueprint.route('/api/register', methods=['POST'])
def register_user():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    # Email validation using regex
    email_pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+.[a-zA-Z0-9-.]+$
    if not re.match(email_pattern, email):
        return jsonify({'error': 'Invalid email format'}), 400
    
    # Password validation
    if len(password) < 8 or not any(char.isdigit() for char in password):
        return jsonify({'error': 'Password must be at least 8 characters and contain one number'}), 400
    
    # Check for duplicate email registration
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'Email already registered'}), 409
    
    # Register the user
    user = User(email=email, password=password)
    db.session.add(user)
    db.session.commit()
    
    return jsonify({'message': 'User registered successfully'}), 201