import unittest

class TestRounding(unittest.TestCase):
    def setUp(self):
        self.high_precision = 0.12345678987654

    def test_basic_equals(self):
        self.assertEqual(0.12345678987654, self.high_precision)

    def test_rounded_to_high_precision(self):
        self.assertEqual(0.12345678987654, self.high_precision)
        self.assertEqual(0.1234567899, round(self.high_precision, 10))

    def test_several_roundings(self):
        for round_level, expected in [
            (15, 0.12345678987654),
            (14, 0.12345678987654),
            (13, 0.12345678987650),
            (12, 0.12345678987700),
            (11, 0.12345678988000),
            (10, 0.12345678990000),
            (9, 0.123456790000),
            (8, 0.12345679000),
            (7, 0.1234568000),
            (6, 0.123457000),
            (5, 0.12346000),
            (4, 0.1235000),
            (3, 0.12300000000000),
            (2, 0.12000000000000),
            (1, 0.10000000000000),
        ]:
            with self.subTest(msg=f'{round_level} digits'):
                actual = round(self.high_precision, round_level)
                self.assertEqual(expected, actual)
