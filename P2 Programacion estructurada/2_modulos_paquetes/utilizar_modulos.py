# 1er utilizar los modulos 
# import modulos

modulos.borrarPantalla()
# modulos.funcion1()
# nom="Sam"
# ape="Enriquez"

# modulos.funcion3(nom,ape)
# nombre,apellido=modulos.funcion4(nom,ape)
# print(f"Nombre:{nombre}\nApellidos:{apellido}")

#2da formar de utilizar modulos
from modulos import * # eso importa todas las funciones
# from modulos import borrarPantalla,funcion4
borrarPantalla()
nom= "Sam"
ape = "enz"

nombre,apellido=funcion4(nom,ape)
print(f"Nombre: {nombre}\nApellidos: {apellido}")


