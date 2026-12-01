#Es el menu del programa que se repite hasta que se introduce s
def Menu (lista) :      
    sal = False
    print("=================== MENU =====================")
    print("R) Registrar puntuaciones de equipo")
    print("L) Listar equipos y su puntuación por fase")
    print("C) Clasificados por fase")
    print("S) Salir")
    Opciones = opcionElegida (lista)
    if Opciones:
        sal = True
    else:
        sal = False
    return sal, lista

#Este def lo que hace es leer la opcion elegida por teclado y devolver la opcion elegida para hacer la funcion que se pide
def opcionElegida (lista):
    sal = False
    op = input("Elige una de las opciones: ").upper()
    match op :
        case "R" :
            fase = faseElegida ()
            lista = registroPuntuaciones(fase, lista)

        case "L":
            fase = faseElegida ()
            listarPuntuacionesEquipo (fase, lista)

        case "C":
            print("caso C")

        case "S":
            sal = True

        case _ :
            print ("Opcion incorrecta")
    return sal

#Definicion para elegir la fase
def faseElegida():
    fase = input("Dime la fase (Inicial, semifinal, final): ").upper()
    while fase != "INICIAL" and fase != "SEMIFINAL" and fase != "FINAL":
        fase = input("Fase incorrecta. Dime la fase (Inicial, semifinal, final): ").upper()

    return fase

#Esta definicion esta registrando los equipos y las puntuaciones dependiendo de cada fase
def registroPuntuaciones(fase, lista):
    match fase :
        case "INICIAL":
            lista[0] = []
            print ("Te voy a pedir 8 equipos y sus datos")
            for i in range (8):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                lista[0].append (nombreEquipos)
                lista[0].append (datosEquipos)

            print ("===============================")
            for i in range (0, 16, 2):
                print (lista[0][i], ":", lista[0][i+1])

        case "SEMIFINAL":
            lista[1] = []
            print ("Te voy a pedir 4 equipos y sus datos")
            for i in range (4):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                lista[1].append (nombreEquipos)
                lista[1].append (datosEquipos)

            print ("===============================")
            for i in range (0, 8, 2):
                print (lista[1][i], ":", lista[1][i+1])

        case "FINAL":
            lista[2] = []
            print ("Te voy a pedir 2 equipos y sus datos")
            for i in range (2):
                nombreEquipos = input ("Dame el nombre del equipo: ")
                datosEquipos = int(input("Dame los datos del equipo: "))
                lista[2].append (nombreEquipos)
                lista[2].append (datosEquipos)

            print ("===============================")
            for i in range (0, 4, 2):
                print (lista[2][i], ":", lista[2][i+1])

    print ("===============================")
    print ("Datos registrados correctamente")
    print ("===============================")
    return lista

def iniciarListas () :
    inicial = []
    semifinal = []
    final = []

    return [inicial, semifinal, final]

def listarPuntuacionesEquipo (fase, lista):
    match fase :
        case "INICIAL":
            if len(lista[0]) > 0:
                print("===========================")
                print ("Fase Inicial")
                print("===========================")
                for i in range (0,16,2) :
                    print("El equipo", lista[0][i], "ha obtenido", lista[0][i+1], "puntos")

            else :
                noValido (fase)

        case "SEMIFINAL":
            if len(lista[1]) > 0 :
                print("===========================")
                print ("Fase Semifinal")
                print("===========================")
                for i in range (0,8,2) :
                    print("El equipo", lista[1][i], "ha obtenido", lista[1][i+1], "puntos")
            
            else :
                noValido (fase)

        case "FINAL":
            if len(lista[2]) > 0 :
                print("===========================")
                print ("Fase Final")
                print("===========================")
                for i in range (0,4,2) :
                    print("El equipo", lista[2][i], "ha obtenido", lista[2][i+1], "puntos")
            
            else :
                noValido (fase)


def noValido(fase) :
    print("===================================================")
    print("La Fase", fase, "no ha sido registrada en el sistema")
    print("===================================================")

lista = iniciarListas()
salir = Menu(lista)
while salir != True:
    salir = Menu(lista)