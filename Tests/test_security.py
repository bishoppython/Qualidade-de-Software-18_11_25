import unittest
from unittest.mock import patch
from app import buscar_dados

class TestSecurity(unittest.TestCase):

    @patch("requests.get")
    def test_buscar_dados_mockado(self, mock_get):
        mock_get.return_value.status_code = 200

        resultado = buscar_dados()
        self.assertEqual(resultado, 200)
