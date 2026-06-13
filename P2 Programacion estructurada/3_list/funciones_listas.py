
'''
 List (Array)
 son colleciones o conjunto de datos/valores bajo un mismo nombre, para acceder a los valores se hace con un indice numerico 

 Nota: sus valores si son modificables

 La lista es una colección ordenada y modificable. Permite miembros duplicados.

'''


print ("\033c")

#Funciones más comunes en las listas
#paises=["Mexico","Canada","EUA","Mexico","Brasil"]
# numeros=[23,45,8,24]
# varios=[33,3.14,"Hola",True]
# vacio=[]


# #Imprimir el contenido de una lista
# print(varios)
# print(paises)
# print(numeros)
# print(vacio)

# print(paises[0]+" "+paises[3]) 
# #1er forma 

# for i in paises:
#     print(i)
# #Recorrer la lista

# # #2do forma 
# for i in range (0,5):
#     print(paises[i])
borrarPantalla()
# paises=["Mexico","Canada","EUA","Mexicana","Brasil"]
# print(paises)
# ordenar elementos de una lista
# paises.sort() #sort forma ascendente y solo funciona cuando es un tipo de dato
# print(paises)

# #dar la vuelta a una lista
# paises.reverse() #Descendente
# print(paises)



#Agregar, insertar, Añadir un elemento a una lista
#1er forma 
# paises.append("Honduras") #Siempre agrega el elemento al ultimo
# print(paises)
#2da forma
# paises.insert(1,"Argentina") #Puedes elegir la posición
# print(paises)
# paises.insert(100,"Panama")
# print(paises)
# paises.append("23")
# paises.append("3")
# print(paises)




#Eliminar, borrar, suprimir, un elemento de una lista
#1er forma
#pop borra una posicion que no existe.
# paises.pop(4)
# print (paises)

#Len sirve para saber el tamaño de una lista
#2da forma 
#Debe de estar bien escrita la variable o elemento.
# paises.remove ("EUA")
# print (paises)

#Buscar un elemento dentro de la lista
# buscar="Brasil" in paises #in dentro de
# if buscar ==True:
#     print("Soy True")
# else:
#     print ("Soy False")

#Contar el numeros de veces que aparece un elemento dentro de una lista
#numeros = [23,45,24,8,23,50,23]
# num=int(input("Ingresa un numero: "))
# contador=numeros.count(num)
# print(f"El numero {num} aparece {contador} veces.")

#Conocer la posicion o indice en el que se encuentra un elemento de la lista
#Index busca la posicion, pero dice la primera posicion que encuentra
# num_pos=int(input("Ingresa un numero: "))
# posicion=numeros.index(num_pos)
# print(f"Estoy en la posicion{posicion}")


#Unir el contenido de una lista dentro de otra lista
numeros1 = [23,45,24,8,23,50,23]
print(numeros1)
numeros2 = [100,-100]
print(numeros2)
numeros1.extend(numeros2)
print(numeros1)
#Crear a partir de las listas de numeros 1 y 2 un resultante y mostar el contenid ordenado descendentemente

numeros1.sort()
numeros1.reverse()
print (numeros1)



