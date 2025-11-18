import unittest
import time
from calculadora import somar

class TestPerformance(unittest.TestCase):

    def test_somar_rapido(self):
        inicio = time.time()

        for _ in range(300000):
            somar(1, 2)

        fim = time.time()

        self.assertLess(fim - inicio, 0.5)
