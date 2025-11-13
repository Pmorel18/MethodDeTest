from calculs import addition, soustraction, multiplication, division, moyenne
import pytest


def test_addition():
    assert addition(2, 3) == 5
    assert addition(-1, 1) == 0

def test_soustraction():
    assert soustraction(5, 2) == 3

def test_multiplication():
    assert multiplication(3, 4) == 12

def test_division():
    assert division(10, 2) == 5

""" def test_moyenne():
    assert moyenne([10, 20, 30]) == 20
    assert moyenne([5, 15]) == 10
    with pytest.raises(ZeroDivisionError):
        moyenne([]) """

def test_division_par_zero():
    with pytest.raises(ValueError):
        division(10, 0)

@pytest.mark.parametrize("a, b, resultat", [
    (2, 3, 5), 
    (-1, 5, 4),
    (0, 0, 0)])
def test_addition_parametrized(a, b, resultat):
    assert addition(a, b) == resultat
    
@pytest.fixture
def note_exemple():
    return [10, 12, 14, 16]

def test_moyenne_fixture(note_exemple):
    assert moyenne(note_exemple) == 13