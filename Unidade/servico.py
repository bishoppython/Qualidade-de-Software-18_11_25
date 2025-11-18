# servico.py
import requests

def buscar_usuario(user_id):
    resposta = requests.get(f"https://api.github.com/users/{user_id}")
    return resposta.status_code