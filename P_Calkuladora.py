def sumar(a: float, b: float) -> float:
    return a + b


def restar(a: float, b: float) -> float:
    return a - b


def multiplicar(a: float, b: float) -> float:
    return a * b


def dividir(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b


def obtener_numero(mensaje: str) -> float:
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Entrada inválida. Por favor, escribe un número.")


def calculadora() -> None:
    operaciones = {
        "+": ("Suma", sumar),
        "-": ("Resta", restar),
        "*": ("Multiplicación", multiplicar),
        "/": ("División", dividir),
    }

    print("=== Calculadora en Python ===")

    while True:
        print("\nOperaciones disponibles:")
        for simbolo, (nombre, _) in operaciones.items():
            print(f"  {simbolo} -> {nombre}")
        print("  q -> Salir")

        opcion = input("Elige una operación: ").strip().lower()

        if opcion == "q":
            print("¡Hasta luego!")
            break

        if opcion not in operaciones:
            print("Operación no válida. Intenta de nuevo.")
            continue

        num1 = obtener_numero("Ingresa el primer número: ")
        num2 = obtener_numero("Ingresa el segundo número: ")

        _, funcion = operaciones[opcion]

        try:
            resultado = funcion(num1, num2)
            print(f"Resultado: {num1} {opcion} {num2} = {resultado}")
        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    calculadora()