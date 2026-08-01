import unittest
from utils.icon_generator import IconGenerator
from PIL import Image

class TestIconGenerator(unittest.TestCase):
    def test_create_connected_icon(self):
        img = IconGenerator.create_status_icon(is_connected=True, width=32, height=32)
        self.assertIsInstance(img, Image.Image)
        self.assertEqual(img.size, (32, 32))

    def test_create_disconnected_icon(self):
        img = IconGenerator.create_status_icon(is_connected=False, width=64, height=64)
        self.assertIsInstance(img, Image.Image)
        self.assertEqual(img.size, (64, 64))

if __name__ == '__main__':
    unittest.main()
