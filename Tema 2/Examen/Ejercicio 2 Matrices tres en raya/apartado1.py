gana_por_fila = [["X","X","X"], ["-", "O", "-"], ["-", "-", "O"]]
gana_por_columna = [["X", "O", "-"], ["X", "O", "-"], ["X", "-", "-"]]

def crear_tablero():
    fila1 = []
    fila2 = []
    fila3 = []
    for i in range (3):
        fila1.append ("-")
        fila2.append ("-")
        fila3.append ("-")

    return fila1, fila2, fila3

def mostrar_tablero(gana_por_fila) :
    for i in range (3):
        print (gana_por_fila[i])

tablero = crear_tablero()
mostrar_tablero(tablero)
print ("============")
mostrar_tablero(gana_por_fila)