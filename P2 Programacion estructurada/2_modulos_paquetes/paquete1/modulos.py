# Un módulo es simplemente un archivo con extensión .py que contiene código de Python (funciones, clases, variables, etc.).


def borrarPantalla():
   print("\033c")


def funcion1():
   borrarPantalla()
   nombre=input("Escribe el nombre: ").strip().upper()
   apellidos=input("Escribir los apellidos: ").strip().upper()
   print(f"El nombre completo del alumno es:  {nombre} {apellidos}")
def funcion3(nom,ape):
  
   nombre=nom
   apellidos=ape
   print(f"El nombre completo del alumno es:  {nombre} {apellidos}")
def funcion2():
   
   nombre=input("Escribe el nombre: ").strip().upper()
   apellido=input("Escribir los apellidos: ").strip().upper()
   return nombre,apellido
def funcion4(nom,ape):
    nom=nombre
    ape=apellido
    return nom,ape
  
borrarPantalla()