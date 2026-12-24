 #16. Análisis de palabras
#Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras y cuyos valores sean la cantidad de letras.
#Ejemplo:
#["robot", "sensor", "pala", "motor"]
#Resultado:
#{"robot": 5, "sensor": 6, "pala": 4, "motor": 5}

palabras = ["o", "messi", "pala", "computadora", "mate", "programacion"]
longitudes = {}
for palabra in palabras:
    longitudes[palabra] = len(palabra)

print(longitudes)
#aca use el bucle for para que pase por todas las palabras de la lista y que a cada una le asigne su longitud, y despues la imprimo

# Martu: Excelente!!