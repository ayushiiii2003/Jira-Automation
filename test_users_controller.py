import unittest
from users_controller import register_user
from validators import validate_email, validate_password
import json

class TestUsersController(unittest.TestCase):
    def test_register_user_valid_data(self):
        data = {'email': 'test@example.com', 'password': 'password123'}
        response = register_user()
        self.assertEqual(response.status_code, 200)
    def test_register_user_invalid_email(self):
        data = {'email': 'invalid_email', 'password': 'password123'}
        response = register_user()
        self.assertEqual(response.status_code, 400)
    def test_register_user_invalid_password(self):
        data = {'email': 'test@example.com', 'password': 'short'}
        response = register_user()
        self.assertEqual(response.status_code, 400)
if __name__ == '__main__':
    unittest.main()