alumno1= {
    "nombre": "",
    "edad": 0,
    "materia": "",
    "calificacion": 0

}

ico201=[]

num=int(input("Cuantos alumnos quieres ingresar? "))
for i in range(num):
    nombre= input ("nombre del alumno: ")
    edad= int(input("edad del alumno: "))
    materia=input ("materia: ")
    calificacion= int(input("calificacion: "))

    alumno1["nombre"]=nombre
    alumno1["edad"]=edad
    alumno1["materia"]=materia
    alumno1["calificacion"]=calificacion

    ico201.append(alumno1.copy())


suma_calificaciones = 0

print("\nLista de alumnos ingresados: ")
for alumno in ico201:
    print(alumno)
    suma_calificaciones += alumno["calificacion"]

# Mostramos la cantidad y el promedio
if num > 0:
    promedio = suma_calificaciones / num
    print("\nCantidad total de alumnos: ",num)
    print("Promedio de la materia:", promedio)
else:
    print("\nNo se ingresaron datos.")