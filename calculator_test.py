import unittest
from calculator_logic import SecureCalculator

'''IEEE Standard Compliance: Utilizing unit testing to ensure software reliability 
     and mathematical accuracy of the calculator logic'''
class TestSecureCalculator(unittest.TestCase):
    
    def setUp(self):
        self.calc = SecureCalculator()

    def test_add_2665(self):
        self.assertEqual(self.calc.add_2665(10, 5), 15)

    def test_subtract_2665(self):
        self.assertEqual(self.calc.subtract_2665(10, 5), 5)

    def test_multiply_2665(self):
        self.assertEqual(self.calc.multiply_2665(10, 5), 50)

    def test_divide_2665(self):
        self.assertEqual(self.calc.divide_2665(10, 2), 5)
        with self.assertRaises(ValueError):
            self.calc.divide_2665(10, 0)

    def test_security_injection_2665(self):
        # Ensures the calculator rejects every possible combination of invalid types that could be injection attempt.
        # Strings, None, Booleans, Lists, and Objects.
        bad_data = ["hack", None, True, False, [1,2], {"key": "val"}]

        for val_a in bad_data:
            for val_b in bad_data:
                # This tests every possible combination in bad_data
                with self.subTest(a=val_a, b=val_b):
                    with self.assertRaises(ValueError):
                        self.calc.add_2665(val_a, val_b)
                        self.calc.subtract_2665(val_a, val_b)
                        self.calc.multiply_2665(val_a, val_b)
                        self.calc.divide_2665(val_a, val_b)

    def test_mixed_security_2665(self):
        # Tests one valid number mixed with one invalid type.
        bad_data = ["hack", None, True, False, [1,2], {"key": "val"}]
        valid_num = 10

        for bad in bad_data:
            with self.subTest(mixed=bad):
                with self.assertRaises(ValueError):
                    self.calc.add_2665(valid_num, bad) # Int + Bad
                    self.calc.add_2665(bad, valid_num) # Bad + Int
                    self.calc.subtract_2665(valid_num, bad) # Int - Bad
                    self.calc.subtract_2665(bad, valid_num) # Bad - Int
                    self.calc.multiply_2665(valid_num, bad) # Int * Bad
                    self.calc.multiply_2665(bad, valid_num) # Bad * Int
                    self.calc.divide_2665(valid_num, bad) # Int / Bad
                    self.calc.divide_2665(bad, valid_num) # Bad / Int

if __name__ == "__main__":
    unittest.main()