import unittest
from calculadora import somar, dividir
from app import calcular_media

class TestIntegracao(unittest.TestCase):

    def test_fluxo_calculo_media(self):
        resultado = calcular_media([10, 20, 30])
        self.assertEqual(resultado, 20)
        # self.assertEqual(resultado, 25)           # ❌ FAZER FALHAR

        # resultado = calcular_media([])            # ⚠️ GERA ERRO (divisão por zero)
        # self.assertEqual(resultado, 0)

# if __name__ == "__main__":
#     unittest.main()