import unittest
from unittest.mock import MagicMock
from services.auth_service import AuthService
from services.status_service import StatusService
from models.connection_result import ConnectionResult

class TestServices(unittest.TestCase):
    def test_auth_service(self):
        mock_repo = MagicMock()
        mock_repo.login.return_value = ConnectionResult(success=True, status_code=200, message="OK")
        service = AuthService(repository=mock_repo)
        
        result = service.authenticate(MagicMock(), MagicMock())
        self.assertTrue(result.success)
        mock_repo.login.assert_called_once()

    def test_status_service(self):
        mock_repo = MagicMock()
        mock_repo.fetch_status.return_value = ConnectionResult(success=True, status_code=200, message="OK", content="HTML")
        service = StatusService(repository=mock_repo)
        
        result = service.get_status(MagicMock())
        self.assertTrue(result.success)
        self.assertEqual(result.content, "HTML")

if __name__ == '__main__':
    unittest.main()
