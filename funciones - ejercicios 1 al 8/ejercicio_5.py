#5. Dado una cadena, devolver la cadena con cada palabra invertida. La cadena tiene sólo caracteres
#alfanuméricos y espacios. "Esto es ejemplo"->"otsE se olpmeje"
def invertir_palabras(texto):
    palabras = texto.split()
    invertidas = []

    for palabra in palabras:
        invertidas.append(palabra[::-1])
    return " ".join(invertidas)

print(invertir_palabras("aver si funciona :)"))

# Martu: Genial!!! 