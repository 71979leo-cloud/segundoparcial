import os

os.system("cls")

def area_cuadrado():
    lado = float(input("Lado del cuadrado: "))
    print("El área es:", lado * lado)

def area_rectangulo():
    base = float(input("Base del rectángulo: "))
    altura = float(input("Altura del rectángulo: "))
    print("El área es:", base * altura)

def area_triangulo():
    base = float(input("Base del triángulo: "))
    altura = float(input("Altura del triángulo: "))
    print("El área es:", (base * altura) / 2)

def area_circulo():
    radio = float(input("Radio del círculo: "))
    # Usamos 3.1416 como valor de pi
    print("El área es:", 3.1416 * (radio ** 2))

def area_trapecio():
    base_m = float(input("Base mayor: "))
    base_n = float(input("Base menor: "))
    altura = float(input("Altura: "))
    print("El área es:", ((base_m + base_n) * altura) / 2)

opcion = ""

while opcion != "6":
    os.system("cls")
    print("---- CALCULADORA DE ÁREAS ----")
    print("1. Cuadrado")
    print("2. Rectángulo")
    print("3. Triángulo")
    print("4. Círculo")
    print("5. Trapecio")
    print("6. Salir")
    
    opcion = input("\nElige una opción: ")

    if opcion == "1":
        area_cuadrado()
        input("\nPresiona ENTER para continuar...")
    elif opcion == "2":
        area_rectangulo()
        input("\nPresiona ENTER para continuar...")
    elif opcion == "3":
        area_triangulo()
        input("\nPresiona ENTER para continuar...")
    elif opcion == "4":
        area_circulo()
        input("\nPresiona ENTER para continuar...")
    elif opcion == "5":
        area_trapecio()
        input("\nPresiona ENTER para continuar...")
    elif opcion == "6":
        print("Saliendo del programa...")
    else:
        print("Opción no válida. Por favor, intenta de nuevo.")
        input("Presiona ENTER para volver al menú...")