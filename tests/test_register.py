import pytest
from api.app import app

@pytest.fixture
def client():
    return app.test_client()

def test_register_user(client):
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'password123'})
    assert response.status_code == 201
    assert response.json['message'] == 'User created successfully'

def test_register_user_invalid_email(client):
    response = client.post('/api/register', json={'email': 'invalid', 'password': 'password123'})
    assert response.status_code == 400
    assert response.json['error'] == 'Invalid email'

def test_register_user_invalid_password(client):
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'short'})
    assert response.status_code == 400
    assert response.json['error'] == 'Invalid password'

def test_register_user_duplicate_email(client):
    # First registration
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'password123'})
    assert response.status_code == 201
    # Second registration with same email
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'password123'})
    assert response.status_code == 409