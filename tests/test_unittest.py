
import unittest

from src.binario import esBinario
from src.lista import estaEnRango, estaEnLista


class TestEsBinario(unittest.TestCase):

    def test_binario_correcto(self):
        self.assertTrue(esBinario("1001"))

    def test_binario_incorrecto(self):
        self.assertFalse(esBinario("Hola"))

    def test_binario_vacio(self):
        self.assertFalse(esBinario(""))


class TestEstaEnRango(unittest.TestCase):

    def test_numero_dentro_del_rango(self):
        self.assertTrue(estaEnRango(10, 1, 20))

    def test_numero_en_limite(self):
        self.assertTrue(estaEnRango(1, 1, 20))
        self.assertTrue(estaEnRango(20, 1, 20))

    def test_numero_fuera_del_rango(self):
        self.assertFalse(estaEnRango(25, 1, 20))


class TestEstaEnLista(unittest.TestCase):

    def test_numero_en_lista(self):
        lista = [6, 14, 11, 3, 2, 1, 15, 19]
        self.assertTrue(estaEnLista(6, lista))

    def test_numero_no_en_lista(self):
        lista = [6, 14, 11, 3, 2, 1, 15, 19]
        self.assertFalse(estaEnLista(8, lista))

    def test_lista_vacia(self):
        self.assertFalse(estaEnLista(6, []))


if __name__ == "__main__":
    unittest.main()
