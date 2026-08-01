import unittest
from models.speed_test_result import SpeedTestResult

class TestSpeedTestResult(unittest.TestCase):
    def test_formatted_summary_success(self):
        res = SpeedTestResult(
            download_mbps=320.54,
            upload_mbps=45.12,
            ping_ms=12.4,
            timestamp="12:00:00",
            server_name="Orange Warsaw",
            success=True
        )
        summary = res.formatted_summary
        self.assertIn("320.5", summary)
        self.assertIn("45.1", summary)
        self.assertIn("12", summary)

    def test_formatted_summary_failure(self):
        res = SpeedTestResult(
            download_mbps=0.0,
            upload_mbps=0.0,
            ping_ms=0.0,
            timestamp="12:05:00",
            server_name="Brak",
            success=False,
            error_message="Timeout"
        )
        summary = res.formatted_summary
        self.assertIn("Timeout", summary)

if __name__ == '__main__':
    unittest.main()
