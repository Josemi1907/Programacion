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
        print ("Calculando el más votado")
        sal = False
    elif op == 3 :
        print ("Presentando resultados agrupados")
        sal = False
    elif op < 0:
        sal = True
    else :
        print ("Numero equivocado")
        sal = False
    return sal

def registrar_votos(sindicatos, votos):
    nombreSindicato = input("Dime el nombre del sindicato: ")
    votoSindicato = int (input("Dime su numero de votos registrados: "))
    while votoSindicato < 0 :
        votoSindicato = int (input("Numero de votos erroneo. Dime su numero de votos registrados: "))

    sindicatos.append(nombreSindicato)
    votos.append(votoSindicato)
    return sindicatos, votos

sindicatos = [] 
votos = []
salir = mostrar_menu (sindicatos, votos)
while salir != True :
    salir = mostrar_menu (sindicatos, votos)
print("Fin del programa")