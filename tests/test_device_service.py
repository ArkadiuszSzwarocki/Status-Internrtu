import unittest
from unittest.mock import MagicMock
from services.device_service import DeviceService
from models.device_list_result import DeviceListResult
from models.connected_device import ConnectedDevice

class TestDeviceService(unittest.TestCase):
    def test_get_connected_devices(self):
        mock_repo = MagicMock()
        d = ConnectedDevice(name="PC", ip_address="192.168.0.100", mac_address="AA:BB:CC")
        mock_repo.fetch_devices.return_value = DeviceListResult(devices=[d], success=True)
        
        service = DeviceService(repository=mock_repo)
        result = service.get_connected_devices(MagicMock())
        
        self.assertTrue(result.success)
        self.assertEqual(result.count, 1)
        self.assertEqual(result.devices[0].name, "PC")
        mock_repo.fetch_devices.assert_called_once()

if __name__ == '__main__':
    unittest.main()
