print("\033c")
# #Ejemplo 1 Crear una lista de numeros e imprimir el contenido
numeros = [23,45,23,33,25,100,-100]

lista = "["
for i in numeros:
    lista+=f"{i}, "
print(f"{lista}]")

lista = "["
for i in range(0, len(numeros)):
    lista+=f"{numeros[i]}, "
print(f"{lista}]")

lista = "["
n = 0
while n < len(numeros):
    lista+=f"{numeros[n]}, "
    n += 1
print(f"{lista}]")


#Ejemplo 2 Crear una lista de palabras y posteriormente buscar la coincidencia de una palabra 
# palabras = ["hola", "NBA", "Ganador", "Perdedor"]
# palabra = input("Ingresa la palabra a buscar: ")
# print(palabras)
#1RA FORMA

# if palabra in palabras:
#     print(f"La palabra {palabra} si esta en la lista")
# else:
#     print(f"La palabra {palabra} no esta en la lista")

#2DA FORMA
# buscar = False
# for i in palabras:
#     if i == palabra:
#       buscar = True
# if buscar:
#      print(f"La palabra {palabra} si esta en la lista")
# else:    
#      print(f"La palabra {palabra} no esta en la lista")

#3er FORMA
# buscar = False
# i = 0
# while i < len(palabras):
#     if palabra == palabras[i]:  
#         buscar = True
#     i += 1
# if buscar:
#     print(f"La palabra {palabra} si esta en la lista")
# else:
#     print(f"La palabra {palabra} no esta en la lista")

# #Ejemplo 3 Añadir elementos a la lista
# lista = []
# true = "S"

# while true == "S":
#     lista.append(input("Ingresa un valor de la lista: ").upper().strip())
#     true = input("¿Deseas añadir otro elemento? S/N: ").upper().strip()

#Ejemplo 4 Crear una lista multidimensional que permita almacenar el nombre y telefono de una agenda

# agenda = [
#         ["Juan", "6189203746"],
#         ["Maria", "6182736490"],
#         ["Pedro", "6182736450"]
# ]

# for r in range (0,3):
#     for c in range (0,2):
#         print(agenda[r][c])

# lista = ""
# for r in range (0,3):
#     for c in range (0,2):
#         lista+=f"{agenda[r][c]} "
#     lista+="\n"
# print(f"[{lista}]")