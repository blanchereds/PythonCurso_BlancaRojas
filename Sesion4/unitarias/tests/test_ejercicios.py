import pytest

from Sesion4.unitarias.src.ejercicios import Calculadora
 
@pytest.fixture
def calc():
    return Calculadora()
 
def test_sumar(calc):
    assert calc.sumar(3, 5) == 8

def test_multiplicar(calc):
    assert calc.multiplicar(3, 5) == 15

def test_dividir(calc):
    assert calc.dividir(10, 2) == 5
    