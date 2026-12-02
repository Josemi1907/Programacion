def primeraDef(lista) :
    if len(str(lista[1])) > len(str(lista[0])) :
        lista[1] = int(input("segundo ->"))
        lista[0] = int(input("primero ->"))

    print ("True")

def segundoDef (lista) :
    suma = 0
    for i in range (len(str(lista[1]))):
        num = str(lista[0])[i]
        numVerd = int(num)
        suma = suma + numVerd

    print (suma)

lista = [1492, 1300]
primeraDef(lista)
segundoDef(lista)