#18. Descarga de una batería
#El programa genera un número secreto entre 1 y 100. 
#import random # poner esta línea al principio para importar la librería de generación de números aleatorios.
#nume=random.randint(1, 100) # Esta línea genera un número aleatorio entre 1 y 100, curiosamente, incluido el 100!
#El usuario debe intentar adivinarlo ingresando números.
#Después de cada intento, el programa debe indicar si el número secreto es mayor o menor que el ingresado.
#Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.
import random

num = random.randint(1, 100)
adiv_num = 0
intentos = 0

while num != adiv_num:
    adiv_num = int(input("trata de adivinar el numero secreto entre 1 y 100, ingresa el numero: "))

    if adiv_num < num:
        print("el numero secreto es mayor.")# NOTE (Martu): Acá, restale un espacio al código, así te queda bien indentado (4 espacios)
    elif adiv_num > num:
        print("el numero secreto es menor.")# NOTE (Martu): Acá también, restale un espacio al código, así te queda bien indentado (4 espacios)
    intentos += 1

print("numero acertado!!!, la cantidad de intentos fue: ", intentos)
# Martu: Excelente!! Lo único para revisar es la indentación :) 

#asi profe?? 

# Martu: Casi. Fijate que el VSC te marca una línea blanca dentro de cada bloque de código (bucle o condición) cada vez que el código de un
# bloque no está correctamente indentado... :). La indentación correcta sería de 4 espacios a partir del inicio del bloque de código (while, 
# if, elif, else).