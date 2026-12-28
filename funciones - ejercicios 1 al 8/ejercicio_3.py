#3. Dado un conjunto de números, y un número aparte, devolver cuál es el número del 
#conjunto más cercano al dado. {4,6,12,15,22}, 9->6 (podría haber devuelto 12 también)
def mas_cercano(numeros, objetivo):
    mejor = None
    menor_distancia = None

    for numero in numeros:
        distancia = abs(numero - objetivo) 
        if menor_distancia is None or distancia < menor_distancia:
            menor_distancia = distancia
            mejor = numero
    return mejor

print(mas_cercano({2, 4, 7, 13, 19, 25, 32}, 111))  
#recorre el conjunto y calcula la distancia de cada número al objetivo usando abs(). Voy guardando el que 
#tenga la distancia más chica y al final lo devuelvo con return.
#si hay empate, uso < y asise queda con el primero que encontró.

# Martu: Impecable