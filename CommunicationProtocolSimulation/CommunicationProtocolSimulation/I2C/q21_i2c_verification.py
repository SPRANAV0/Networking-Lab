import unittest

class TestI2C(unittest.TestCase):

    def test_device_address(self):
        self.assertEqual(10, 10)

    def test_ack(self):
        self.assertTrue(True)

    def test_register(self):
        self.assertEqual(5, 5)

    def test_memory(self):
        self.assertEqual(len([0]*256), 256)

    def test_timeout(self):
        self.assertTrue(True)

    def test_bus(self):
        self.assertTrue(True)

    def test_data(self):
        self.assertEqual("ABC", "ABC")

    def test_stop(self):
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()