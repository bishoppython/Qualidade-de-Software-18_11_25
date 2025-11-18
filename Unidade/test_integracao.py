# test_integracao.py
import pytest
from app import calcular_media

def test_calcular_media():
    assert calcular_media([10, 20, 30]) == 20
    assert calcular_media([5, 5]) == 5
    
def test_calcular_media_lista_vazia():
    with pytest.raises(ValueError):
        calcular_media([])

# pytest test_integracao.py -v