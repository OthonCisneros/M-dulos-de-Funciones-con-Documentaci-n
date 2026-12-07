"""Pruebas unitarias para los módulos matematicas.py y validaciones.py."""

import math
import unittest

import matematicas
import validaciones


class TestMatematicas(unittest.TestCase):
    """Pruebas unitarias para las funciones matemáticas."""

    def test_area_circulo(self) -> None:
        self.assertAlmostEqual(matematicas.area_circulo(3), math.pi * 9)
        self.assertEqual(matematicas.area_circulo(0), 0.0)

    def test_perimetro_circulo(self) -> None:
        self.assertAlmostEqual(matematicas.perimetro_circulo(5), 2 * math.pi * 5)

    def test_es_primo(self) -> None:
        self.assertTrue(matematicas.es_primo(2))
        self.assertTrue(matematicas.es_primo(17))
        self.assertFalse(matematicas.es_primo(1))
        self.assertFalse(matematicas.es_primo(15))

    def test_factorial(self) -> None:
        self.assertEqual(matematicas.factorial(0), 1)
        self.assertEqual(matematicas.factorial(5), 120)


class TestValidaciones(unittest.TestCase):
    """Pruebas unitarias para las funciones de validación."""

    def test_puede_votar(self) -> None:
        self.assertTrue(validaciones.puede_votar(18))
        self.assertTrue(validaciones.puede_votar(25))
        self.assertFalse(validaciones.puede_votar(17))

    def test_es_palindromo(self) -> None:
        self.assertTrue(validaciones.es_palindromo("Anita lava la tina"))
        self.assertFalse(validaciones.es_palindromo("Python"))

    def test_es_email_valido(self) -> None:
        self.assertTrue(validaciones.es_email_valido("estudiante@aguascalientes.tecnm.mx"))
        self.assertFalse(validaciones.es_email_valido("correo_invalido"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
