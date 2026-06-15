import pytest
from app import app
import api.register as reg_module

@pytest.fixture(autouse=True)
def clear_registered_emails():
    reg_module._registered_emails.clear()

def test_register_user():
    client = app.test_client()
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'TestPassword123'})
    assert response.status_code == 201

def test_bad_email():
    client = app.test_client()
    response = client.post('/api/register', json={'email': 'invalid', 'password': 'TestPassword123'})
    assert response.status_code == 400

def test_bad_password():
    client = app.test_client()
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'short'})
    assert response.status_code == 400

def test_duplicate_email():
    client = app.test_client()
    client.post('/api/register', json={'email': 'test@example.com', 'password': 'TestPassword123'})
    response = client.post('/api/register', json={'email': 'test@example.com', 'password': 'TestPassword123'})
    assert response.status_code == 409