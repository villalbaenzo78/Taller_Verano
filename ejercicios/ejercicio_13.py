#13. Dada una cadena, imprimir True si cumple simultáneamente las siguientes condiciones, o False en caso contrario:
#- Tiene exactamente nueve caracteres.
#- Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
#- Los tres caracteres centrales son diferentes entre sí.
#Ejemplo: "ABC123CBA" → True.
 #Ejemplo: "ABC121CBA" → False.

cadena= "mes345Sem"
longitud= len(cadena)==9

primeros_tres= cadena[:3]
ultimos_tres_invert= cadena[-3:][::-1] #invierto los ultimos 3 para que queden como los 3 primeros para verificar si hay simetria luego
simetria= primeros_tres == ultimos_tres_invert

centro= cadena[3:6]
centro_distinto= (centro[0]!=centro[1] and centro[1]!=centro[2] and centro[0]!=centro[2]) #se verifica que los 3 del centro no sean iguales entre si.

resultado = longitud and simetria and centro_distinto  #verifica que las 3 condiciones se cumplan.
print(resultado)


#o una manera mas corta o compacta de hacerlo seria:
cadena = "ABC123CBA"
print(
    len(cadena)==9
    and cadena[:3] == cadena[-3:][::-1]
    and len(set(cadena[3:6])) == 3  #aqui set() verifica que no hayan repetidos, y si lo hay los elimina dejando uno, llo cual incumple la regla de tres caracteres distintos.
)

# Martu: Muy bien!! Ambas maneras son válidas, pero es verdad que la segunda es un poco más clara