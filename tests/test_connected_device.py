import unittest
from models.connected_device import ConnectedDevice
from models.device_list_result import DeviceListResult

class TestConnectedDevice(unittest.TestCase):
    def test_display_label(self):
        dev = ConnectedDevice(name="Telefon", ip_address="192.168.0.105", mac_address="00:11:22:33:44:55")
        self.assertEqual(dev.display_label, "Telefon (192.168.0.105)")

    def test_device_list_result_count(self):
        d1 = ConnectedDevice(name="D1", ip_address="192.168.0.2", mac_address="M1")
        d2 = ConnectedDevice(name="D2", ip_address="192.168.0.3", mac_address="M2")
        res = DeviceListResult(devices=[d1, d2], success=True)
        self.assertEqual(res.count, 2)

if __name__ == '__main__':
    unittest.main()
