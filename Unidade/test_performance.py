# test_performance.py
import time
from calculadora import somar

def test_performance_somar():
    inicio = time.time()
    
    for _ in range(1_000_000):
        somar(1, 2)
    
    fim = time.time()
    duracao = fim - inicio
    
    assert duracao < 1, f"Demorou {duracao:.2f}s (esperado < 1s)"

    #pytest test_performance.py -v