
def esBinario(strbinario):
    if strbinario == "":
        return False

    for caracter in strbinario:
        if caracter != "0" and caracter != "1":
            return False

    return True


if __name__ == "__main__":
    numero = input("Introduce un numero binario: ")

    if esBinario(numero):
        decimal = int(numero, 2)
        print("El numero en decimal es:", decimal)
    else:
        print("El numero introducido no es binario")
