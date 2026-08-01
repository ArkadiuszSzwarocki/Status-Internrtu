import unittest
from models.traffic_log_entry import TrafficLogEntry
from models.traffic_log_result import TrafficLogResult

class TestTrafficLogEntry(unittest.TestCase):
    def test_display_line(self):
        entry = TrafficLogEntry(
            timestamp="12:00:00",
            device_ip="192.168.0.105",
            device_name="Laptop",
            target_destination="google.com",
            protocol="HTTPS"
        )
        line = entry.display_line
        self.assertIn("12:00:00", line)
        self.assertIn("Laptop", line)
        self.assertIn("google.com", line)

    def test_traffic_log_result_count(self):
        e1 = TrafficLogEntry(timestamp="12:00", device_ip="192.168.0.2", device_name="D1", target_destination="site1.com")
        e2 = TrafficLogEntry(timestamp="12:01", device_ip="192.168.0.3", device_name="D2", target_destination="site2.com")
        res = TrafficLogResult(entries=[e1, e2], success=True)
        self.assertEqual(res.count, 2)

if __name__ == '__main__':
    unittest.main()
