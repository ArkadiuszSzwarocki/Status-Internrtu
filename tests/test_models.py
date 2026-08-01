import unittest
from models.credentials import Credentials
from models.connection_result import ConnectionResult

class TestModels(unittest.TestCase):
    def test_credentials(self):
        cred = Credentials(username="admin", password="password")
        self.assertEqual(cred.username, "admin")
        self.assertEqual(cred.password, "password")

    def test_connection_result(self):
        res = ConnectionResult(success=True, status_code=200, message="OK", content="<html></html>")
        self.assertTrue(res.success)
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.content, "<html></html>")

if __name__ == '__main__':
    unittest.main()
