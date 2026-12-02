gana_por_fila = [["X","X","X"], ["-", "O", "-"], ["-", "-", "O"]]
gana_por_columna = [["X", "O", "-"], ["X", "O", "-"], ["X", "-", "-"]]

def fila_completa(t, ficha):
    gana = False
    for i in range (len(t)):
        sum = 0
        for x in range (len(t)) :
            if t[i][x] == ficha :
                sum = sum + 1

            if sum == 3 :
                gana = True

    if gana:
        print(gana)
    return (gana)

fila_completa(gana_por_fila, "X")
fila_completa(gana_por_fila, "O")
fila_completa(gana_por_columna, "X")