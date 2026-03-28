estudiantes=[]

for i in range(3):
    nombre=input ("escribe un nombre:")
    estudiantes.append (nombre)

print("lista inicial:",estudiantes)

def agregar_estudiante():
    nombre=input("nuevo estudiante:" )
    estudiantes.append(nombre)
    print("estudiante agregado.\n")

def buscar_estudiante():
    nombre=input("nombre a buscar :")
    if nombre in estudiantes:
        print("si esta en la lista.\n")
    else:
        print("no se encontro.\n")

def eliminar_estudiante():
    nombre=input(" nombre a eliminar :")
    if nombre in estudiantes:
        estudiantes.remove(nombre)
        print("eliminado.lista actual: ",estudiantes,"\n")
    else:
        print("no existe ese estudiante.\n")

def mostrar_estudiantes():
    print("\n lista de estudiantes-")
    for e in estudiantes:
     print(e)
print()

while True:
    print("menu")
    print("1.agregar estudiante")
    print("2.buscar estudiante")
    print("3.eliminar estudiante")
    print("4.mostrar todos los estudiantes")
    print("5.salir")
    
    opcion=input("elige una opcion: ")
    if opcion=="1":
        agregar_estudiante()
    elif opcion=="2":
        buscar_estudiante()
    elif opcion=="3":
        eliminar_estudiante()
    elif opcion=="4":
        mostrar_estudiantes()
    elif opcion=="5":
        print("saliendo del sistema")
        break
    
    else:
      print("opcion invalida\n")

         