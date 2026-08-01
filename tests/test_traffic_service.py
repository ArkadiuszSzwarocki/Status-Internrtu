import unittest
from unittest.mock import MagicMock
from services.traffic_service import TrafficService
from models.traffic_log_result import TrafficLogResult
from models.traffic_log_entry import TrafficLogEntry

class TestTrafficService(unittest.TestCase):
    def test_get_traffic_logs(self):
        mock_repo = MagicMock()
        entry = TrafficLogEntry(timestamp="12:00", device_ip="192.168.0.2", device_name="PC", target_destination="example.com")
        mock_repo.fetch_traffic_logs.return_value = TrafficLogResult(entries=[entry], success=True)
        
        service = TrafficService(repository=mock_repo)
        result = service.get_traffic_logs(MagicMock())
        
        self.assertTrue(result.success)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.entries[0].target_destination, "example.com")
        mock_repo.fetch_traffic_logs.assert_called_once()

if __name__ == '__main__':
    unittest.main()
