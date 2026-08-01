import unittest
from config.settings import AppConfig, load_config

class TestConfig(unittest.TestCase):
    def test_app_config_urls(self):
        config = AppConfig(
            router_ip="192.168.0.1",
            login_endpoint="/login.jst",
            status_endpoint="/basicUX.html",
            username="admin",
            password="password",
            timeout=5
        )
        self.assertEqual(config.login_url, "http://192.168.0.1/login.jst")
        self.assertEqual(config.status_url, "http://192.168.0.1/basicUX.html")

    def test_load_config_defaults(self):
        config = load_config()
        self.assertIsNotNone(config.router_ip)
        self.assertIsNotNone(config.username)

if __name__ == '__main__':
    unittest.main()
