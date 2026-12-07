"""Pruebas públicas de ejemplo; no constituyen una batería exhaustiva.

Añade al menos cuatro casos nuevos por ejercicio (1-8).
Las pruebas fallarán hasta que completes regular_expressions.py.
"""

import re
import unittest

import P1_AUTLEN_26_27_G22_P15.regular_expressions as solution


class TestP1(unittest.TestCase):
    def check_language(self, pattern, valid, invalid):
        for expected, cases in ((True, valid), (False, invalid)):
            for text in cases:
                with self.subTest(text=text, expected=expected):
                    self.assertEqual(re.fullmatch(pattern, text) is not None, expected)

    def check_groups(self, pattern, text, expected):
        match = re.fullmatch(pattern, text)
        self.assertIsNotNone(match)
        self.assertEqual(match.groups(), expected)





    def test_exercise_0(self):
        self.check_language(solution.RE0, ["a", "abba"], ["", "ba"])

    def test_exercise_1(self):
        self.check_language(solution.RE1,
                            ["0", "10", "000", "1010101", "01111", "1110", "101", "00000"],
                            ["", "1", "00", "010", "10a", "1111", "0000", "1001", "001100"],)

    def test_exercise_2(self):
        self.check_language(solution.RE2,
                            ["", "0", "1", "00100", "10101", "0101", "00", "10", "01"],
                            ["11", "0110", "1011", "102", "011", "110", "111", "0011"])

    def test_exercise_3(self):
        self.check_language(solution.RE3,
                            ["0", "-12", "+3,14", "42,00", "-0,50", "+0", "-1,99", "123456", "9,99"],
                            ["00", "012,30", "3,", "3,1", "3,141", "3.14", "+01", "1,9", "+-3", "0,1"])

    def test_exercise_4(self):
        self.check_language(solution.RE4,
                            ["ana_lopez.txt", "datos/luis_gil.csv", "a_b.csv", "datos/a_b.txt", "x_y.csv", "carmen_ruiz.txt", "datos/z_w.csv"],
                            ["Ana_lopez.txt", "ana__lopez.txt", "ana_lopez.pdf",
                             "datos/ana_lopezXcsv", "otros/ana_lopez.csv", "datos/a_.txt", "_b.csv", "datos/a_b", "a_b.txt "])

    def test_exercise_5(self):
        self.check_language(solution.RE5,
                            ["00:00:00", "09:07:05", "23:59:59", "19:59:00", "00:00:59", "12:34:56", "20:20:20"],
                            ["24:00:00", "12:60:00", "12:00:60", "9:07:05", "09:07", "0:00:00", "00:60:00", "23:59:60", "25:00:00"])
        self.check_groups(solution.RE5, "09:07:05", ("09", "07", "05"))

    def test_exercise_6(self):
        self.check_language(solution.RE6,
                            ["rgb(0,0,0)", "rgb(255,128,7)", "rgb(10,20,255)", "rgb(255,255,255)", "rgb(0,10,100)", "rgb(9,99,199)", "rgb(123,45,6)"],
                            ["rgb(256,0,0)", "rgb(01,2,3)", "rgb(-1,2,3)",
                             "rgb(1, 2,3)", "RGB(1,2,3)", "rgb(1,2,3,4)", "rgb(00,0,0)", "rgb(256,1,1)", "rgb(1,1,)", "rgb( ,1,1)"])
        self.check_groups(solution.RE6, "rgb(255,128,7)", ("255", "128", "7"))

    def test_exercise_7(self):
        cases = [("uno   dos\ttres", "uno dos tres"),
                 ("  hola\t ", " hola "), ("a\n\t b", "a\n b"),
                 ("sin_cambios", "sin_cambios"), ("", ""), ("a  b", "a b"), ("\t", " "), ("   \t  ", " "), ("a \n b", "a \n b")]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(re.sub(solution.RE7, solution.SUB7, text), expected)

    def test_exercise_8(self):
        cases = [("lopez, ana", "ana lopez"), ("gil, luis", "luis gil"),
                 ("lopez,ana", "lopez,ana"), ("lopez,  ana", "lopez,  ana"),
                 ("x lopez, ana", "x lopez, ana"), ("lopez, ana\n", "lopez, ana\n"), ("garcia, pepe", "pepe garcia"), ("a, b", "b a"), ("Garcia, pepe", "Garcia, pepe"), ("garcia,pepe", "garcia,pepe")]
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(re.sub(solution.RE8, solution.SUB8, text), expected)
        self.check_groups(solution.RE8, "lopez, ana", ("lopez", "ana"))


if __name__ == "__main__":
    unittest.main()
