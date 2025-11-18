# test_mock.py
from unittest.mock import patch

@patch("requests.get")
def test_buscar_usuario(mock_get):
    mock_get.return_value.status_code = 200
    
    from servico import buscar_usuario
    resultado = buscar_usuario("bishoppython")
    
    assert resultado == 200
    mock_get.assert_called_once()

# pytest test_mock.py -v