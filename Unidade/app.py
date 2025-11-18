# app.py
from calculadora import somar, dividir

def calcular_media(lista):
    if not lista:
        raise ValueError("Lista vazia")
    total = 0
    for numero in lista:
        total = somar(total, numero)
    return dividir(total, len(lista))