import os
os.system("cls")

def suma(n1, n2):
    res = abs(n1 + n2)
    print("El resultado de la suma es:", res)

def resta(n1, n2):
    res = abs(n1 - n2)
    print("El resultado de la resta es:", res)

def multiplicacion(n1, n2):
    res = abs(n1 * n2)
    print("El resultado de la multiplicacion es:", res)

def division(n1, n2):
    if n2 == 0:
    
        print("Error: No se puede dividir entre cero")
    else:

        res = abs(n1 / n2)
        print("El resultado de la division es:", res)

opcion = 0

while opcion != 5:
    os.system("cls")
    print("---- Menu de Operaciones ----")
    print("1.- Suma (+)")
    print("2.- Resta (-)")
    print("3.- Multiplicación (*)")
    print("4.- División (/)")
    print("5.- Salir")
    
    try:
        opcion = int(input("Elige una opcion: "))
    except ValueError:
        print("Entrada no válida. Por favor, ingresa un número del 1 al 5.")
        input("Presiona ENTER para reintentar...")
        continue

    if 1 <= opcion <= 4:
        try:
            num1 = float(input("Dame el primer número: "))
            num2 = float(input("Dame el segundo número: "))
            
            if opcion == 1:
                suma(num1, num2)
            elif opcion == 2:
                resta(num1, num2)
            elif opcion == 3:
                multiplicacion(num1, num2)
            elif opcion == 4:
                division(num1, num2)
        except ValueError:
            print("Error: Debes ingresar números válidos.")
        
        input("\nPresiona ENTER para volver al menú...")

    elif opcion == 5:
        print("¡Hasta luego!")
    else:
        print(f"La opción  no es válida.")
        input("Presiona ENTER para intentar de nuevo...")