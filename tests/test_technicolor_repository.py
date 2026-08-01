import unittest
from unittest.mock import MagicMock
from repositories.technicolor_repository import TechnicolorRepository
from models.router_config import RouterConfigModel
from models.credentials import Credentials

class TestTechnicolorRepository(unittest.TestCase):
    def setUp(self):
        self.mock_session = MagicMock()
        self.repository = TechnicolorRepository(session=self.mock_session)
        self.config = RouterConfigModel(
            router_ip="192.168.0.1",
            login_url="http://192.168.0.1/login.jst",
            status_url="http://192.168.0.1/basicUX.html",
            timeout=5
        )
        self.credentials = Credentials(username="admin", password="W2402")

    def test_login_success(self):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = "Logged in"
        self.mock_session.post.return_value = mock_response

        result = self.repository.login(self.config, self.credentials)
        self.assertTrue(result.success)
        self.assertEqual(result.status_code, 200)

    def test_login_failure(self):
        mock_response = MagicMock()
        mock_response.status_code = 401
        self.mock_session.post.return_value = mock_response

        result = self.repository.login(self.config, self.credentials)
        self.assertFalse(result.success)
        self.assertEqual(result.status_code, 401)

    def test_fetch_status_success(self):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = "<html>Status Page</html>"
        self.mock_session.get.return_value = mock_response

        result = self.repository.fetch_status(self.config)
        self.assertTrue(result.success)
        self.assertEqual(result.content, "<html>Status Page</html>")

if __name__ == '__main__':
    unittest.main()
