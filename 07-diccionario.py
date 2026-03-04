'''
que es un diccioario?
es una estructura  cd datos que almacena en pares clave-valor

no se  accede por pocision 
'''

alumno = {
    "nombre":"ana",
    "edad":21,
    "carrera":"ingenieria"
}
print(type(alumno))
print (alumno)

print(alumno["nombre"])
print(alumno.get("edad"))

alumno["promedio"]=9.2  #esto es para agregar
print(alumno)
alumno["edad"]=22
print(alumno)


del alumno["carrera"] #para eliminar
print(alumno)


#recorrer un diccionario
for clave in alumno:
    print(clave, ":", alumno[clave])

#funciones clave para diccionarios
print("cantidad de pares clave-valor: ",len(alumno))
print("claves de diccionarios: ",alumno.keys())
print("valores de diccionario: ",alumno.values())
print("pares clave-valor : ",alumno.items())

