import unittest
from models.tray_status import TrayStatus
from models.speed_test_result import SpeedTestResult

class TestTrayStatus(unittest.TestCase):
    def test_tooltip_text_connected(self):
        status = TrayStatus(is_connected=True, last_check_time="12:00:00", message="OK")
        self.assertIn("Połączono", status.tooltip_text)
        self.assertIn("12:00:00", status.tooltip_text)

    def test_tooltip_text_disconnected(self):
        status = TrayStatus(is_connected=False, last_check_time="12:05:00", message="Error")
        self.assertIn("Błąd połączenia", status.tooltip_text)
        self.assertIn("12:05:00", status.tooltip_text)

    def test_tooltip_text_length_limit(self):
        res = SpeedTestResult(
            download_mbps=999.99,
            upload_mbps=888.88,
            ping_ms=123.4,
            timestamp="12:34:56",
            server_name="Very Long Server Name Description",
            success=True
        )
        status = TrayStatus(
            is_connected=True,
            last_check_time="12:34:56",
            message="OK",
            speed_result=res
        )
        self.assertLessEqual(len(status.tooltip_text), 125)

if __name__ == '__main__':
    unittest.main()
