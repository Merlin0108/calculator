import unittest

from calculator import calculate_rpn, power, to_rpn, tokenize


class CalculatorTests(unittest.TestCase):
    def test_tokens(self):
        self.assertEqual(
            tokenize(" 12.5 + .25 * (3 - 1) "),
            ["12.5", "+", ".25", "*", "(", "3", "-", "1", ")"],
        )

    def test_rpn(self):
        cases = {
            "2+3*4": "2 3 4 * +",
            "(2+3)*4": "2 3 + 4 *",
            "2^3^2": "2 3 2 ^ ^",
            "-2^2": "2 2 ^ u-",
            "(-2)^2": "2 u- 2 ^",
            "2^-3": "2 3 u- ^",
            "8/4/2": "8 4 / 2 /",
        }

        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                self.assertEqual(" ".join(to_rpn(expression)), expected)

    def test_results(self):
        cases = {
            "2+3*4": 14,
            "(2+3)*4": 20,
            "10-3-2": 5,
            "8/4/2": 1,
            "2^3^2": 512,
            "-2^2": -4,
            "(-2)^2": 4,
            "2^-3": 0.125,
            "--2": 2,
            "2*-3": -6,
            "-(2+3)": -5,
            "1.5+.25": 1.75,
            "0^0": 1,
            "2^-3^2": 1 / 512,
            "+2": 2,
            "2--3": 5,
            "0.1+0.2": 0.3,
        }

        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                result = calculate_rpn(to_rpn(expression))
                self.assertAlmostEqual(result, expected)

    def test_invalid_expressions(self):
        expressions = (
            "",
            " ",
            "()",
            "1+",
            "*2",
            "1 2",
            "2(3)",
            "(1)2",
            "1)",
            "(1",
            "1+)",
            "2**3",
            "a+1",
            "1,5",
            "1.2.3",
            "(1)(2)",
        )

        for expression in expressions:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    to_rpn(expression)

    def test_calculation_errors(self):
        expressions = (
            "1/0",
            "0^-1",
            "4^0.5",
        )

        for expression in expressions:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    calculate_rpn(to_rpn(expression))

    def test_invalid_rpn(self):
        cases = (
            [],
            ["1", "2"],
            ["+"],
            ["u-"],
            ["1", "?"],
            ["1", "+"],
        )

        for tokens in cases:
            with self.subTest(tokens=tokens):
                with self.assertRaises(ValueError):
                    calculate_rpn(tokens)

    def test_power(self):
        self.assertEqual(power(2.0, 10.0), 1024)
        self.assertEqual(power(-2.0, 3.0), -8)
        self.assertEqual(power(2.0, -2.0), 0.25)


if __name__ == "__main__":
    unittest.main()
