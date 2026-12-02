def mostrar_menu ():
    salida = False
    print("======ELECCIONES SINDICALES=======")
    print("1. Registrar votos")
    print("2. Sindicato más votado")
    print("3. Resultados agrupados")
    print("Introduce un número negativo para salir")
    opcion = opcionElegida()
    salida = opcion
    return salida

def opcionElegida ():
    op = int(input("-> "))
    if op == 1 :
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

salir = mostrar_menu ()
while salir != True :
    salir = mostrar_menu ()
print("Fin del programa")