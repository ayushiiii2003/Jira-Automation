from flask import Blueprint, request, jsonify
from users import register_user
from validators import validate_email, validate_password
from errors import handle_duplicate_email

register_blueprint = Blueprint('register', __name__)

@register_blueprint.route('/api/register', methods=['POST'])
def register():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    if not validate_email(email):
        return jsonify({'error': 'Invalid email'}), 400
    if not validate_password(password):
        return jsonify({'error': 'Invalid password'}), 400
    try:
        register_user(email, password)
        return jsonify({'message': 'User created successfully'}), 201
    except Exception as e:
        if 'duplicate' in str(e):
            return handle_duplicate_email()
        return jsonify({'error': 'Internal server error'}), 500