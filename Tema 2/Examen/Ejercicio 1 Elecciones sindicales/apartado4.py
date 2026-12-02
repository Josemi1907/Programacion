#def mostrar_menu muestra el menu
#def opcion_elegida recibe un numero por teclado para validar el 1,2,3, numero negativo(termina el programa) y cualquier numero(reinicia menu)
#def registrar_votos añade los sindicatos y sus votos a la lista
#def mas_votados coge las listas anteriores y busca que candidato tiene mas votos
#def agrupar_votos crea listas nuevas para descartar los sindicatos clonados para dejarlos en 1 solo con sus votos sumados y decir cuantos votos hubo en total


def mostrar_menu (sindicatos, votos):
    salida = False
    print("======ELECCIONES SINDICALES=======")
    print("1. Registrar votos")
    print("2. Sindicato más votado")
    print("3. Resultados agrupados")
    print("Introduce un número negativo para salir")
    opcion = opcionElegida(sindicatos, votos)
    salida = opcion
    return salida

def opcionElegida (sindicatos, votos):
    op = int(input("-> "))
    if op == 1 :
        registrar_votos(sindicatos, votos)
        print ("Registrado")
        sal = False
    elif op == 2 :
        mas_votado(sindicatos, votos)
        print ("Calculando el más votado")
        sal = False
    elif op == 3 :
        agrupar_votos(sindicatos, votos)
        print ("Presentando resultados agrupados")
        sal = False
    elif op < 0:
        sal = True
    else :
        print ("Numero equivocado")
        sal = False
    return sal

def registrar_votos(sindicatos, votos):
    nombreSindicato = input("Dime el nombre del sindicato: ").upper()
    votoSindicato = int (input("Dime su numero de votos registrados: "))
    while votoSindicato < 0 :
        votoSindicato = int (input("Numero de votos erroneo. Dime su numero de votos registrados: "))

    sindicatos.append(nombreSindicato)
    votos.append(votoSindicato)
    return sindicatos, votos

def mas_votado(sindicatos, votos):
    maximo = votos[0]
    for i in range (len(votos)) :
        if maximo < votos [i] :
            maximo = votos [i]
            x = i

    print ("Sindicato más votado:", sindicatos[x], "(", maximo, "votos )")

def agrupar_votos(sindicatos, votos):
    sindicatosFusionados = []
    votosFusionados = []
    sindicatosFusionados.append (sindicatos[0])
    valido = False
    for i in sindicatos :
        y = 0
        z = 0
        c = 0
        for x in sindicatosFusionados:
            if i == x :
                valido = False
                z = z + votos[c]
                c = c + 1
                
            else :
                valido = True

        if valido :
            sindicatosFusionados.append (i)
            votosFusionados.append (votos [y])

        else :
            votosFusionados.append(z)
    x = 0
    for i in range (len(sindicatosFusionados)):
        print (sindicatosFusionados[i], ":", votosFusionados[i])
        x = x + votosFusionados[i]

    print ("Total votos:", x)


sindicatos = [] 
votos = []
salir = mostrar_menu (sindicatos, votos)
while salir != True :
    salir = mostrar_menu (sindicatos, votos)
print("Fin del programa")