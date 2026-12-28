#8. Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez que 
#aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None.
# "Esto es una estatua", "st"->13 / "Esto es una estatua", "una" -> None

def segundaAparicion(c1, c2):
    primera = c1.find(c2)
    if primera == -1:
        return None

    segunda = c1.find(c2, primera + 1)
    if segunda == -1:
        return None

    return segunda


print(segundaAparicion("Esto es una estatua", "st"))   #
print(segundaAparicion("Esto es una estatua", "una"))  
print(segundaAparicion("robot sensor robot", "robot"))     
print(segundaAparicion("Esto es una estatua", "es"))     
print(segundaAparicion("Esto es una estatua", "motor"))  

#este si me costo un poco mucho.

# Martu: Muy bien resuelto!!
