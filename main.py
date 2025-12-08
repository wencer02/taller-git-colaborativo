from fibonacci import fibonacci_first_n
from factorial import factorial
from primos import is_prime
from perfectos import first_n_perfect_numbers

def menu():
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Fibonacci (primeros N términos)")
        print("2. Factorial de un número")
        print("3. Determinar si un número es primo")
        print("4. Generar los primeros N números perfectos")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            n = int(input("Ingrese la cantidad de términos: "))
            print("Fibonacci:", fibonacci_first_n(n))

        elif opcion == "2":
            n = int(input("Ingrese un número entero: "))
            print("Factorial:", factorial(n))

        elif opcion == "3":
            n = int(input("Ingrese un número entero: "))
            print(f"¿{n} es primo?:", is_prime(n))

        elif opcion == "4":
            n = int(input("Ingrese la cantidad de números perfectos: "))
            print("Números perfectos:", first_n_perfect_numbers(n))

        elif opcion == "5":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente nuevamente.")

if __name__ == "__main__":
    menu()
