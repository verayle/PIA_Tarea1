# Problema 1 · Procesamiento de una lista de enteros
# Autor: Sergio Aranda de la Cruz
numeros = [4, -1, 2, 4, 3, -5, 2]
# Esta lista guarda los numeros a introducir en la función
def procesar_lista(lista):
    """
    Qué recibe: Recibe una lista de enteros cualquiera (parámetro 'lista'). En el ejemplo se le pasa la lista 'numeros'.
    Qué devuelve: Devuelve una lista nueva con los números no negativos, sin repetidos y ordenados de menor a mayor
    Pasos: 1) Guardamos en positivos los numeros >= 0 los negativos no se guardan
           2) Comprobamos los numeros positivos que son unicos
           3) Ordenamos los unicos y los devolvemos
    """
    positivos = []
    unicos = []
    for n in lista:
        if n >= 0:
            positivos.append(n)
    for n in positivos:
        if n not in unicos:
            unicos.append(n)
    unicos.sort()
    return unicos

print("Original:", numeros, "→ Resultado:", procesar_lista(numeros))
print("Con ceros:", [0, -3, 0, 7], "→ Resultado:", procesar_lista([0, -3, 0, 7]))
