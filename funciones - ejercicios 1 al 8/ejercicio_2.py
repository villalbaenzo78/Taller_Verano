#2. Dada una cadena, devolver la cantidad de . que tiene al comienzo la cadena. ".....casa"->5.
def contar_puntos_iniciales(texto):
    contador = 0
    for caracter in texto:
        if caracter == ".":
            contador += 1
        else:
            break #con esto corto el blucle si ya no hay mas punto, ademas asi no sigue contando los que hay despues en caso de aver otro punto despue sde un caracter diferente
    return contador


print(contar_puntos_iniciales(".......messi"))  
print(contar_puntos_iniciales("...hola.como.tan?"))    

# Martu: Muy bien!!