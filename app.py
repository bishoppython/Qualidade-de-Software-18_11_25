from flask import Flask, jsonify
from calculadora import somar, dividir

app = Flask(__name__)

# ---------------------------------------------------------
# FUNCIONAL - ROTA PARA TESTE
# ---------------------------------------------------------
@app.get("/saudacao/<nome>")
def saudacao(nome):
    return jsonify({"mensagem": f"Olá, {nome}!"}), 200

# Erro
# @app.get("/saudacao")
# def saudacao():
#     return jsonify({"mensagem": "Olá, Ana!"}), 200

# ---------------------------------------------------------
# INTEGRAÇÃO - CALCULAR MÉDIA
# ---------------------------------------------------------
def calcular_media(lista):
    total = 0
    for numero in lista:
        total = somar(total, numero)
    return dividir(total, len(lista))

# ---------------------------------------------------------
# SEGURANÇA - VALIDAÇÃO SIMPLES
# ---------------------------------------------------------
def buscar_dados(usuario=None):
    return 200    # SUCESSO

# def buscar_dados(usuario=None):
#     if usuario == "admin":
#         return 200     
#     return 401          # FALHA / ACESSO NEGADO
