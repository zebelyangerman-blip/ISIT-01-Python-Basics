"""Проверки поведения заданий, включая ввод и математические границы."""

import contextlib
import io
import keyword
import unittest
from unittest.mock import patch

from exercise_1_5 import greeting, product_with_word
from exercise_1_6 import main as syntax_main
from exercise_1_7 import main as power_main, power
from input_helpers import read_int, read_text


class FirstProgramsTests(unittest.TestCase):
    def test_greeting_russian_name(self):
        self.assertEqual(greeting("Герман"), "Hello Герман")

    def test_greeting_latin_name(self):
        self.assertEqual(greeting("Ilya"), "Hello Ilya")

    def test_product_example(self):
        self.assertEqual(product_with_word(2, 3, "яблоки"), "6 яблоки")

    def test_word_spacing(self):
        self.assertEqual(product_with_word(2, 3, " яблоки "), "6 яблоки")

    def test_product_zero(self):
        self.assertEqual(product_with_word(0, 3, "предметов"), "0 предметов")

    def test_product_negative(self):
        self.assertEqual(product_with_word(-2, 3, "единиц"), "-6 единиц")

    def test_read_int_retries(self):
        with patch("builtins.input", side_effect=["abc", "2.5", "-3"]):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(read_int("Число: "), -3)
        self.assertEqual(output.getvalue().count("Ошибка:"), 2)

    def test_empty_text_retries(self):
        with patch("builtins.input", side_effect=["", "   ", " Герман "]):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(read_text("Имя: "), "Герман")

    def test_original_syntax_program(self):
        with patch("builtins.input", return_value=" яблок"):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                syntax_main()
        self.assertEqual(output.getvalue(), "5 яблок\n")

    def test_original_syntax_empty_string(self):
        with patch("builtins.input", return_value=""):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                syntax_main()
        self.assertEqual(output.getvalue(), "5\n")

    def test_builtin_names_are_not_keywords(self):
        for name in ("int", "str", "input", "print", "a", "b"):
            self.assertFalse(keyword.iskeyword(name))


class PowerTests(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(power(2, 3), 8)

    def test_negative_base_even(self):
        self.assertEqual(power(-2, 4), 16)

    def test_negative_base_odd(self):
        self.assertEqual(power(-2, 3), -8)

    def test_zero_exponent(self):
        self.assertEqual(power(7, 0), 1)

    def test_negative_exponent(self):
        self.assertAlmostEqual(power(2, -3), 0.125)

    def test_zero_base(self):
        self.assertEqual(power(0, 4), 0)

    def test_python_zero_to_zero(self):
        self.assertEqual(power(0, 0), 1)

    def test_undefined_operation(self):
        with self.assertRaises(ValueError):
            power(0, -1)

    def test_invalid_power_cli(self):
        with patch("builtins.input", side_effect=["0", "-2"]):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                power_main()
        self.assertIn("Нельзя возводить ноль", output.getvalue())

    def test_input_eof(self):
        with patch("builtins.input", side_effect=EOFError):
            with contextlib.redirect_stdout(io.StringIO()) as output:
                power_main()
        self.assertIn("Ввод прерван", output.getvalue())


if __name__ == "__main__":
    unittest.main()
