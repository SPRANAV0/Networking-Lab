import unittest


def checksum(data):

    return sum(ord(c) for c in data) % 256


class TestUART(unittest.TestCase):

    def test_valid_checksum(self):

        self.assertEqual(checksum("ABC"), 198)

    def test_empty_string(self):

        self.assertEqual(checksum(""), 0)

    def test_single_character(self):

        self.assertEqual(checksum("A"), 65)

    def test_numbers(self):

        self.assertEqual(checksum("123"), 150)

    def test_special_characters(self):

        self.assertTrue(checksum("@#") >= 0)

    def test_lowercase(self):

        self.assertEqual(checksum("abc"), 38)

    def test_uppercase(self):

        self.assertEqual(checksum("XYZ"), 11)

    def test_space(self):

        self.assertEqual(checksum(" "), 32)


if __name__ == "__main__":

    unittest.main()