#Es el menu del programa que se repite hasta que se introduce s
def Menu () :
    sal = False
    print("=================== MENU =====================")
    print("R) Registrar puntuaciones de equipo")
    print("L) Listar equipos y su puntuación por fase")
    print("C) Clasificados por fase")
    print("S) Salir")
    Opciones = opcionElegida ()
    if Opciones:
        sal = True
    else:
        sal = False
    return(sal)

#Este def lo que hace es leer la opcion elegida por teclado y devolver la opcion elegida para hacer la funcion que se pide
def opcionElegida ():
    sal = False
    op = input("Elige una de las opciones: ").upper()
    match op :
        case "R" :
            print("caso r")

        case "L":
            print("caso L")

        case "C":
            print("caso C")

        case "S":
            sal = True

        case _ :
            print ("Opcion incorrecta")

    return (sal)

salir = Menu()
while salir != True:
    salir = Menu()