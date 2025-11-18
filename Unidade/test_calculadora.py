# test_calculadora.py
import pytest
from calculadora import somar, dividir

def test_somar():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0
    assert somar(0, 0) == 0

def test_dividir():
    assert dividir(10, 2) == 5
    assert dividir(9, 3) == 3
    
def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)

# pytest test_calculadora.py -v