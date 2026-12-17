import unittest

from delay import delay_ms


class DelayTests(unittest.TestCase):
    def test_quarter_note(self):
        self.assertEqual(delay_ms(120), 500)

    def test_eighth_note(self):
        self.assertEqual(delay_ms(100, "1/8"), 300)

    def test_zero_bpm_fails(self):
        with self.assertRaises(ValueError):
            delay_ms(0)


if __name__ == "__main__":
    unittest.main()
