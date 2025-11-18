import unittest
from app import app

class TestFunctional(unittest.TestCase):

    def test_saudacao(self):
        cliente = app.test_client()
        resposta = cliente.get('/saudacao/Ana')

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.json, {"mensagem": "Olá, Ana!"})
