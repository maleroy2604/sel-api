import unittest
from libs.image_helper import (
    is_filename_safe,
    get_basename,
    get_extension,
    get_filename,
)


class ImageHelperTest(unittest.TestCase):
    def test_is_filename_safe(self):
        self.assertTrue(is_filename_safe("test.jpg"))
        self.assertTrue(is_filename_safe("test_123.png"))
        self.assertTrue(is_filename_safe("test-123.jpeg"))
        self.assertFalse(is_filename_safe("../../../etc/passwd"))
        self.assertFalse(is_filename_safe("test.txt"))
        self.assertFalse(is_filename_safe("test"))

    def test_get_basename(self):
        self.assertEqual(get_basename("images/test.jpg"), "test.jpg")
        self.assertEqual(get_basename("test.jpg"), "test.jpg")

    def test_get_extension(self):
        self.assertEqual(get_extension("test.jpg"), ".jpg")
        self.assertEqual(get_extension("test"), "")

    def test_get_filename(self):
        self.assertEqual(get_filename("test.jpg"), "test")
        self.assertEqual(get_filename("test.tar.gz"), "test.tar")
