import os

def suma():
    os.system("cls")
    a=int(input("num1: "))
    b=int(input("num2: "))
    rest=a+b
    print("la suma es: ",res)
    imput()
    

def resta():
    os.system("cls")
    a=int(input("num1: "))
    b=int(input("num2: "))
    rest=a+b
    print("la resta es: ",res)
    imput()
    
def menu():
    op=0
    while op != 5:
        os.system("cls")
        print("1.- +\n 2.- -\n 3.- *\n 4.- /\n 5.- salir\n")
        op=int(input("OPCION: "))
        if op==1:
            suma()
            if op==2:
                resta()
menu()            