"""Módulo de funciones de validación de datos en Python.

Incluye utilidades para verificar mayoría de edad para votar, detectar
palíndromos y validar el formato básico de direcciones de correo electrónico.
"""

import re


def puede_votar(edad: int) -> bool:
    """Verifica si una persona cumple con la edad mínima para votar.

    Args:
        edad: Edad de la persona en años.

    Returns:
        True si la edad es mayor o igual a 18, False en caso contrario.
    """
    return edad >= 18


def es_palindromo(texto: str) -> bool:
    """Determina si una cadena es un palíndromo ignorando espacios y mayúsculas.

    Args:
        texto: Cadena de texto a evaluar.

    Returns:
        True si el texto se lee igual de izquierda a derecha y viceversa.
    """
    limpio = "".join(texto.lower().split())
    if not limpio:
        return False
    return limpio == limpio[::-1]


def es_email_valido(email: str) -> bool:
    """Valida si una dirección de correo electrónico tiene un formato básico válido.

    Args:
        email: Cadena con la dirección de correo electrónico.

    Returns:
        True si cumple el patrón básico usuario@dominio.ext, False en caso contrario.
    """
    patron = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return bool(re.match(patron, email.strip()))
