#Es el menu del programa que se repite hasta que se introduce s
equiposInicial = []
inicial = []
equiposSemifinal = []
semifinal = []
equiposFinal = []
final = []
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
            registroPuntuaciones(fase)

        case "L":
            fase = faseElegida ()
            listarPuntuacionesEquipo (fase)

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
def registroPuntuaciones(fase):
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
            #faseInicial = True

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
            #faseSemifinal = True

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

            #faseFinal = True

    print ("===============================")
    print ("Datos registrados correctamente")
    print ("===============================")

def listarPuntuacionesEquipo (fase):
    match fase :
        case "INICIAL":
            if len(equiposInicial) < 0:
                print("===========================")
                print ("Fase Inicial")
                print("===========================")
                for i in range (8) :
                    print("El equipo", equiposInicial[i], "ha obtenido", inicial[i], "puntos")

            else :
                noValido (fase)

        case "SEMIFINAL":
            if len(equiposSemifinal) < 0 :
                print("===========================")
                print ("Fase Semifinal")
                print("===========================")
                for i in range (4) :
                    print("El equipo", equiposSemifinal[i], "ha obtenido", semifinal[i], "puntos")
            
            else :
                noValido (fase)

        case "FINAL":
            if len(equiposFinal) < 0 :
                print("===========================")
                print ("Fase Inicial")
                print("===========================")
                for i in range (2) :
                    print("El equipo", equiposFinal[i], "ha obtenido", final[i], "puntos")
            
            else :
                noValido (fase)


def noValido(fase) :
    print("===================================================")
    print("La Fase", fase, "no ha sido registrada en el sistema")
    print("===================================================")

salir = Menu()
while salir != True:
    salir = Menu()