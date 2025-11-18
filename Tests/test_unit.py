import unittest
from calculadora import somar, dividir

class TestCalculadoraUnit(unittest.TestCase):

    def test_somar(self):
        self.assertEqual(somar(2, 3), 5)
        # self.assertEqual(somar(2, 3), 4)     # ❌ FAZER FALHAR
        # self.assertEqual(somar("a", 3), 5)   # ⚠️ GERA ERRO (TypeError)
        self.assertEqual(somar(-1, 1), 0)

    def test_dividir(self):
        self.assertEqual(dividir(10, 2), 5)
        # self.assertEqual(dividir(10, 2), 4)  # ❌ FAZER FALHAR
        with self.assertRaises(ValueError): # OK
            dividir(10, 0)