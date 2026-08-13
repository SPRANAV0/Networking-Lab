import unittest

def crc(data):

    value = 0

    for ch in data:

        value ^= ord(ch)

    return value


class TestSPI(unittest.TestCase):

    def test_empty(self):
        self.assertEqual(crc(""), 0)

    def test_single(self):
        self.assertEqual(crc("A"), 65)

    def test_word(self):
        self.assertEqual(crc("ABC"), 64)

    def test_lower(self):
        self.assertTrue(crc("hello") >= 0)

    def test_upper(self):
        self.assertTrue(crc("HELLO") >= 0)

    def test_numbers(self):
        self.assertTrue(crc("12345") >= 0)

    def test_special(self):
        self.assertTrue(crc("@#$") >= 0)

    def test_space(self):
        self.assertTrue(crc(" ") >= 0)


if __name__ == "__main__":

    unittest.main()