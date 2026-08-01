import unittest
from unittest.mock import MagicMock
from services.speed_test_service import SpeedTestService
from models.speed_test_result import SpeedTestResult

class TestSpeedTestService(unittest.TestCase):
    def test_run_speed_test(self):
        mock_repo = MagicMock()
        expected = SpeedTestResult(
            download_mbps=100.0,
            upload_mbps=20.0,
            ping_ms=10.0,
            timestamp="12:00:00",
            server_name="Test",
            success=True
        )
        mock_repo.measure_speed.return_value = expected
        service = SpeedTestService(repository=mock_repo)

        result = service.run_speed_test()
        self.assertTrue(result.success)
        self.assertEqual(result.download_mbps, 100.0)
        mock_repo.measure_speed.assert_called_once()

if __name__ == '__main__':
    unittest.main()
