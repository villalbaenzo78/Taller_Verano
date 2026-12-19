#12. Dada una cadena, generar una nueva cadena colocando primero los caracteres de las posiciones pares y luego los de las posiciones impares.
#A partir de la cadena cifrada, reconstruir la cadena original. Debe funcionar tanto para cadenas de longitud par como impar.
#Ejemplo: "ABCDEFG" → "ACEGBDF" → "ABCDEFG"

cadena="ABCDEFGHIJKLMNO"
pares = cadena[::2]    #  Salta de dos en en dos empezando desde el primer elemento
impares = cadena[1::2]  #y en este salta de dos en dos empezando desde el segundo elemento

cifrada = pares + impares
print("cadena cifrada: ", cifrada)  

#y para reconstruirla:
mitad = len(pares) 
pares_rec = cifrada[:mitad]
impares_rec = cifrada[mitad:]
original = ""

for i in range(len(impares_rec)):
    original += pares_rec[i] + impares_rec[i]   #intercala uno de pares y uno de impares usando "for".
if len(pares_rec) > len(impares_rec):
    original += pares_rec[-1]   #si sobró un caracter en pares_rec (osea unalongitud impar) lo agregamos al final.
    # NOTE (Martu): Acá podrías usar .append() sin problema!
print("cadena original: ", original)

#este si que costo estuvo medio dificil, estuve un buen rato

# Martu: Muy bien resuelto! Quizás es un poco complejo el ejercicio de pensar en desordenar una estructura de datos para luego reconstruirla... 
# Lo que te puedo recomendar, es que siempre dividas los problemas en subproblemas, y que, usando lenguaje natural, plantees una solución
# paso a paso. Es la manera en la que, por lo menos yo, suelo abordar problemas complejos (y no solo en robótica :) ). Verbalizar las soluciones
# también es muy útil, recomiendo muuuuuuchísimo el uso de cuadernos!!!!! :)