# test_api.py
from api import app

def test_saudacao():
    cliente = app.test_client()
    resposta = cliente.get('/saudacao/Ana')
    
    assert resposta.status_code == 200
    assert resposta.json == {"mensagem": "Olá, Ana!"}

    # pytest test_api.py -v