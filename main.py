import matematicas
import validaciones


def main() -> None:
    """Solicita datos al usuario, ejecuta ambos módulos y muestra resultados."""
    print("=== SISTEMA INTEGRADO DE MATEMÁTICAS Y VALIDACIONES ===")

    radio = float(input("Ingresa el radio del círculo: "))
    numero_primo = int(input("Ingresa un número entero para verificar si es primo: "))
    numero_fact = int(input("Ingresa un entero no negativo para calcular su factorial: "))

    edad = int(input("Ingresa tu edad: "))
    frase = input("Ingresa una palabra o frase para verificar si es palíndromo: ")
    correo = input("Ingresa un correo electrónico: ")

    print("\n--- RESULTADOS MATEMÁTICOS ---")
    print(f"Área del círculo         : {matematicas.area_circulo(radio):.2f}")
    print(f"Perímetro del círculo    : {matematicas.perimetro_circulo(radio):.2f}")
    print(f"¿{numero_primo} es primo?            : {matematicas.es_primo(numero_primo)}")
    print(f"Factorial de {numero_fact}           : {matematicas.factorial(numero_fact)}")

    print("\n--- RESULTADOS DE VALIDACIÓN ---")
    print(f"¿Puede votar (edad {edad})?  : {validaciones.puede_votar(edad)}")
    print(f"¿Es palíndromo?          : {validaciones.es_palindromo(frase)}")
    print(f"¿Email válido?           : {validaciones.es_email_valido(correo)}")


if __name__ == "__main__":
    main()
