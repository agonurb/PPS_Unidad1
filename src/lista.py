
def estaEnRango(valor, minimo, maximo):
    if valor >= minimo and valor <= maximo:
        return True
    else:
        return False

def estaEnLista(valor, lista):
    if valor in lista:
        return True
    else:
        return False

if __name__ == "__main__":
    lista = [6, 14, 11, 3, 2, 1, 15, 19]

    numero = int(input("Introduce un numero del 1 al 20: "))

    if estaEnRango(numero, 1, 20):
        if estaEnLista(numero, lista):
            print("El numero esta dentro de la lista")
        else:
            print("El numero no esta dentro de la lista")
    else:
        print("El numero esta fuera del rango")
