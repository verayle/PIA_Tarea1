
# Problema 2 · Frecuencia de palabras en un texto
# Autor: Sergio Aranda de la Cruz

import string


def frecuencia_palabras(palabras, ruta):
    """ Qué recibe: una lista de palabras a buscar (parámetro 'palabras') y la ruta de un fichero de texto (parámetro 'ruta').
        Qué devuelve: un diccionario con cada palabra buscada, en minúsculas, como clave
                      y el número de veces que aparece en el texto como valor. Las palabras que no aparecen quedan con 0.
        Pasos: 1) Se lee el fichero completo.
               2) Se pasa el texto a minúsculas y se quitan los signos de puntuación.
               3) Se trocea el texto en palabras.
               4) Se crea un diccionario con cada palabra buscada a 0.
               5) Se recorren las palabras del texto y se suma 1 a las que están en el diccionario. """
  

    # Paso 1. Leer el fichero completo
    with open(ruta, "r", encoding="utf-8") as f:
        texto = f.read()

    # Paso 2: Palabras a minúsculas y quitar signos
    texto = texto.lower()
    signos = string.punctuation + "¿¡«»"
    for s in signos:
        texto = texto.replace(s, " ")

    # Paso 3: Se trocea en palabras
    palabras_texto = texto.split()
   

    # Paso 4: Se crea diccionario con cada palabra buscada a 0
    frecuencias = {}
    for p in palabras:
        frecuencias[p.lower()] = 0
   

    # Paso 5: Recorrer las palabras del texto → si está en el diccionario, sumar 1
    for p in palabras_texto:
        if p in frecuencias:
            frecuencias[p] +=1

    return frecuencias

# Programa de prueba se buscan palabras y se ordenan con el número de repeticiones

buscar = ["dehesa", "encinas", "Extremadura", "olivo", "la"]
resultado = frecuencia_palabras(buscar, "texto_prueba.txt")

for palabra in sorted(resultado):
    print(palabra, "→", resultado[palabra])



