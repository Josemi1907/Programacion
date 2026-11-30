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
            fase = faseElegida ()
            faseInicial = False
            faseSemifinal = False
            faseFinal = False
            registroPuntuaciones(fase, faseInicial, faseSemifinal, faseFinal)

        case "L":
            print("caso L")

        case "C":
            print("caso C")

        case "S":
            sal = True

        case _ :
            print ("Opcion incorrecta")
    return (sal)

#Definicion para elegir la fase
def faseElegida():
    fase = input("Dime la fase (Inicial, semifinal, final): ").upper()
    while fase != "INICIAL" and fase != "SEMIFINAL" and fase != "FINAL":
        fase = input("Fase incorrecta. Dime la fase (Inicial, semifinal, final): ").upper()

    return fase

#Esta definicion esta registrando los equipos y las puntuaciones dependiendo de cada fase
def registroPuntuaciones(fase, faseInicial, faseSemifinal, faseFinal):
    match fase :
        case "INICIAL":
            equiposInicial = []
            inicial = []
            print ("Te voy a pedir 8 equipos y sus datos")
            for i in range (8):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                equiposInicial.append (nombreEquipos)
                inicial.append (datosEquipos)

            print ("===============================")
            for i in range (8):
                print (equiposInicial[i], ":", inicial[i])
            faseInicial = True

        case "SEMIFINAL":
            equiposSemifinal = []
            semifinal = []
            print ("Te voy a pedir 4 equipos y sus datos")
            for i in range (4):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                equiposSemifinal.append (nombreEquipos)
                semifinal.append (datosEquipos)

            print ("===============================")
            for i in range (4):
                print (equiposSemifinal[i], ":", semifinal[i])
            faseSemifinal = True

        case "FINAL":
            equiposFinal = []
            final = []
            print ("Te voy a pedir 2 equipos y sus datos")
            for i in range (2):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                equiposFinal.append (nombreEquipos)
                final.append (datosEquipos)

            print ("===============================")
            for i in range (2):
                print (equiposFinal[i], ":", final[i])

            faseFinal = True

    print ("===============================")
    print ("Datos registrados correctamente")
    print ("===============================")
    return faseInicial, faseSemifinal, faseFinal

salir = Menu()
while salir != True:
    salir = Menu()