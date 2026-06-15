from flask import Blueprint, request, jsonify
import re

register_blueprint = Blueprint('register', __name__)
_registered_emails = set()

def _validate_email(email):
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(pattern, email):
        return False
    return True

def _validate_password(password):
    if len(password) < 8:
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not any(char.isupper() for char in password):
        return False
    return True

@register_blueprint.route('/api/register', methods=['POST'])
def register_user():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    if not _validate_email(email):
        return jsonify({'error': 'Invalid email'}), 400
    if not _validate_password(password):
        return jsonify({'error': 'Invalid password'}), 400
    if email in _registered_emails:
        return jsonify({'error': 'Email already registered'}), 409
    _registered_emails.add(email)
    return jsonify({'message': 'User registered successfully'}), 201