# Problema 3 · Trabajo con conjuntos
# Autor: Sergio Aranda de la Cruz



def operaciones_conjuntos(lista1, lista2):
    """ Qué recibe: dos listas de números enteros (lista1 y lista2).
        Qué devuelve: un diccionario con tres claves: 'interseccion' (elementos comunes),
                                                      'union' (todos los elementos sin repetir) y
                                                      'diferencia_simetrica' (elementos que están solo en una de las dos listas)
        Pasos: 1) Se convierten las dos listas en conjuntos.
               2) Se calculan las tres operaciones con los métodos de conjuntos. Los cálculos se hacen con conjuntos (set), como exige el enunciado.
               3) Se crea el diccionario con las claves.
               """
  
    # Paso 1: convertir las dos listas en conjuntos

    conjunto_a = set(lista1)
    conjunto_b = set(lista2)
    
    # Paso 2: calcular las tres operaciones con los métodos de conjuntos

    interseccion = conjunto_a.intersection(conjunto_b)
    union = conjunto_a.union(conjunto_b)
    dif_simetrica = conjunto_a.symmetric_difference(conjunto_b)

    # Paso 3: crear un diccionario y guardar cada resultado con su nombre

    datos = {"interseccion": interseccion,"union": union,"diferencia_simetrica":dif_simetrica}

    return datos

listaa = [1, 2, 2, 3, 4]
listab = [3, 4, 4, 5, 6]

resultado = operaciones_conjuntos(listaa, listab)

print("Lista A:", listaa, "Lista B:",listab)
for datos in resultado:
    print(datos, "→", resultado[datos])
