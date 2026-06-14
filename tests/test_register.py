import pytest
from api.app import app
from api.models.user import User

@pytest.fixture
def client():
    return app.test_client()

def test_register_user(client):
    # Test successful registration
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'password123'})
    assert response.status_code == 201
    assert response.json['message'] == 'User registered successfully'

    # Test duplicate email registration
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'password123'})
    assert response.status_code == 409
    assert response.json['error'] == 'Email already registered'

    # Test invalid email format
    response = client.post('/api/register', json={'email': 'invalid_email', 'password': 'password123'})
    assert response.status_code == 400
    assert response.json['error'] == 'Invalid email format'

    # Test weak password
    response = client.post('/api/register', json={'email': 'test2@example.com', 'password': 'weak'})
    assert response.status_code == 400
    assert response.json['error'] == 'Password must be at least 8 characters and contain one number'