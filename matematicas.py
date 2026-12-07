"""Módulo de funciones matemáticas en Python.

Proporciona operaciones geométricas y aritméticas básicas con validación
de parámetros de entrada utilizando la biblioteca estándar `math`.
"""

import math


def area_circulo(radio: float) -> float:
    """Calcula el área de un círculo dado su radio.

    Args:
        radio: Longitud del radio del círculo (debe ser >= 0).

    Returns:
        Área del círculo redondeada o en punto flotante.

    Raises:
        ValueError: Si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * (radio ** 2)


def perimetro_circulo(radio: float) -> float:
    """Calcula el perímetro (circunferencia) de un círculo dado su radio.

    Args:
        radio: Longitud del radio del círculo (debe ser >= 0).

    Returns:
        Perímetro del círculo.

    Raises:
        ValueError: Si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n: int) -> bool:
    """Determina si un número entero es primo.

    Args:
        n: Número entero a evaluar.

    Returns:
        True si n es un número primo, False en caso contrario.
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limite = math.isqrt(n)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False
    return True


def factorial(n: int) -> int:
    """Calcula el factorial de un número entero no negativo.

    Args:
        n: Entero mayor o igual a 0.

    Returns:
        Valor entero de n!.

    Raises:
        ValueError: Si n es negativo.
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    return math.factorial(n)
