
from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista


def test_binario_correcto():
    assert esBinario("1001") == True


def test_binario_incorrecto():
    assert esBinario("Hola") == False


def test_binario_vacio():
    assert esBinario("") == False


def test_numero_dentro_del_rango():
    assert estaEnRango(10, 1, 20) == True


def test_numero_en_limite():
    assert estaEnRango(1, 1, 20) == True
    assert estaEnRango(20, 1, 20) == True


def test_numero_fuera_del_rango():
    assert estaEnRango(25, 1, 20) == False


def test_numero_en_lista():
    lista = [6, 14, 11, 3, 2, 1, 15, 19]
    assert estaEnLista(6, lista) == True


def test_numero_no_en_lista():
    lista = [6, 14, 11, 3, 2, 1, 15, 19]
    assert estaEnLista(8, lista) == False


def test_lista_vacia():
    assert estaEnLista(6, []) == False
