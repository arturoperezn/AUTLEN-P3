# Integrantes: Bea Gallo y Arturo Perez Noves. Grupo 1322, pareja 15.
"""Casos nuevos: al menos dos por apartado de programación (E1-E5, E6.1-E6.2)."""
import unittest
from src.grammar import Grammar, LL1Table, ParseTree, SyntaxError as LL1SyntaxError
from src.g1_parser import parser as g1
from src.json_parser import parser as json_parser


class TestAdicionales(unittest.TestCase):
    def test_e1_order_and_nullable_child(self):
        """E1: conserva el orden de hermanos y la hoja vacía intermedia."""
        table = LL1Table({'S', 'A'}, {'a', 'b', '$'})
        table.add_cell('S', 'a', 'aAb')
        table.add_cell('A', 'b', '')
        self.assertEqual(table.analyze('ab$', 'S'), ParseTree('S', [
            ParseTree('a'), ParseTree('A', [ParseTree('')]), ParseTree('b')]))

    def test_e1_terminal_mismatch(self):
        """E1: una casilla válida no basta si después falla un terminal."""
        table = LL1Table({'S'}, {'a', 'b', '$'})
        table.add_cell('S', 'a', 'ab')
        with self.assertRaises(LL1SyntaxError):
            table.analyze('aa$', 'S')

    def test_e2_unproductive_cycle(self):
        """E2: un ciclo sin base terminal converge a FIRST vacío."""
        grammar = Grammar(set(), {'S', 'A'}, {'S': ['A'], 'A': ['S']}, 'S')
        self.assertEqual(grammar.compute_first('S'), set())

    def test_e2_nullable_prefix_before_terminal(self):
        """E2: atraviesa dos no terminales anulables y se detiene en c."""
        grammar = Grammar({'a', 'b', 'c'}, {'S', 'A', 'B'},
                          {'S': ['ABc'], 'A': ['', 'a'], 'B': ['', 'b']}, 'S')
        self.assertEqual(grammar.compute_first('S'), {'a', 'b', 'c'})

    def test_e3_left_recursion(self):
        """E3: la recursión izquierda aporta a y el axioma aporta $."""
        grammar = Grammar({'a', 'b'}, {'S'}, {'S': ['Sa', 'b']}, 'S')
        self.assertEqual(grammar.compute_follow('S'), {'a', '$'})

    def test_e3_repeated_nullable_suffix(self):
        """E3: las dos apariciones de A aportan FIRST(A) y FOLLOW(S)."""
        grammar = Grammar({'a'}, {'S', 'A'}, {'S': ['AA'], 'A': ['a', '']}, 'S')
        self.assertEqual(grammar.compute_follow('A'), {'a', '$'})

    def test_e4_indirect_nullable_production(self):
        """E4: se guarda A, no la cadena vacía, si S -> A es anulable."""
        grammar = Grammar(set(), {'S', 'A'}, {'S': ['A'], 'A': ['']}, 'S')
        self.assertEqual(grammar.get_ll1_table().cells,
                         {'S': {'$': 'A'}, 'A': {'$': ''}})

    def test_e4_two_nullable_alternatives(self):
        """E4: dos alternativas anulables distintas colisionan en $."""
        grammar = Grammar(set(), {'S', 'A', 'B'},
                          {'S': ['A', 'B'], 'A': [''], 'B': ['']}, 'S')
        self.assertIsNone(grammar.get_ll1_table())

    def test_e5_boundary_and_surplus(self):
        """E5: n=3 acepta el mínimo k=4 y también un exceso de c."""
        self.assertIs(g1.parse('aaabbbcccc'), True)
        self.assertIs(g1.parse('aaabbbcccccc'), True)
        self.assertIs(g1.parse('aaabbbccc'), False)

    def test_e5_order_error_then_reuse(self):
        """E5: rechaza el orden incorrecto y reinicia tras el error."""
        self.assertIs(g1.parse('abcbcc'), False)
        self.assertIs(g1.parse('\tcccc\n'), True)

    def test_e61_empty_unicode_key(self):
        """E6.1: admite claves vacías, Unicode y contenedores anidados."""
        self.assertEqual(json_parser.parse('{"": {"漢字": [[], {}, ""]}}'),
                         {'': {'漢字': [[], {}, '']}})

    def test_e61_types_and_order(self):
        """E6.1: preserva el orden y distingue int, float, bool y None."""
        result = json_parser.parse('[-0, 0.0, false, null, "ñ"]')
        self.assertEqual(result, [0, 0.0, False, None, 'ñ'])
        self.assertEqual([type(x) for x in result],
                         [int, float, bool, type(None), str])

    def test_e62_nested_duplicate_then_reuse(self):
        """E6.2: un duplicado anidado falla sin contaminar otros objetos."""
        with self.assertRaises(ValueError):
            json_parser.parse('{"x": {"": 1, "": 2}}')
        self.assertEqual(json_parser.parse('[{"x": 1}, {"x": 2}]'),
                         [{'x': 1}, {'x': 2}])

    def test_e62_forbidden_forms(self):
        """E6.2: rechaza números truncados, escapes, controles y comentarios."""
        for text in ['.5', '1.', '--1', '00', 'true false', '"a\\t"',
                     '"a\n"', '[1 /* comentario */]', '\u00a0null']:
            with self.subTest(text=text), self.assertRaises(SyntaxError):
                json_parser.parse(text)
        self.assertEqual(json_parser.parse('42'), 42)


if __name__ == '__main__':
    unittest.main()
