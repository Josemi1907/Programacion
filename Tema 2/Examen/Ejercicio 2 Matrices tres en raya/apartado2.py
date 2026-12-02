def crear_tablero():
    fila1 = []
    fila2 = []
    fila3 = []
    for i in range (3):
        fila1.append ("-")
        fila2.append ("-")
        fila3.append ("-")

    return fila1, fila2, fila3

def mostrar_tablero(t) :
    for i in range (3):
        print (t [i])

def colocar(t, fila, columna, ficha) :
    bueno = False
    if fila <= 2 and fila >= 0 :
        if columna <= 2 and columna >= 0 :
            if t[fila][columna] == "-" :
                t[fila][columna] = ficha
                bueno = True
                print(t)

    else :
        bueno = False

    if bueno :
        print (bueno)
   

t = crear_tablero()
colocar (t, 0, 0, "X")
colocar (t, 0, 0, "O")
colocar (t, 3, 1, "X")
