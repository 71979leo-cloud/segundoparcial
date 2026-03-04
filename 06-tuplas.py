tupla= (1,2,3,4,5,2,3,2)

print(type(tupla))
print (tupla)
print("el elemento de la tupla es: ",tupla[2])

for i in tupla:
    print(i)

print("la cantidad de elememtos de la tupla son:",len(tupla))
print ("la cantidad de las veces que se repite el numero 2 es: ",tupla.count(2))
print("el indice del numero 3 es: ",tupla.index(3))

tupla[1]=30  #marcara error porque en las tuplas no se puede cambiar valores ya definidos 