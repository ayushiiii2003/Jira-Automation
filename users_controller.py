from flask import Blueprint, request
from validators import validate_email, validate_password

users_controller = Blueprint('users_controller', __name__)

@users_controller.route('/register', methods=['POST'])
def register_user():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not validate_email(email):
        return {'error': 'Invalid email'}, 400
    if not validate_password(password):
        return {'error': 'Invalid password'}, 400
    # Add user to database
    return {'message': 'User registered successfully'}