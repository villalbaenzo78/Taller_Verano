#19. El desafío de Collatz
#Dado un número entero positivo, realizar repetidamente las siguientes operaciones:
#- Si es par, dividirlo por 2.
#- Si es impar, multiplicarlo por 3 y sumarle 1.
#- Terminar cuando el número llegue a 1.
#Imprimir los valores obtenidos y la cantidad de operaciones realizadas.
#Ejemplo para el número 6:
#6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1
#Cantidad de operaciones: 8

num=int(input("ingrese un numero entero positivo: "))
oper_reali=0

while num != 1:
    if num % 2 == 0:

        num= num //2
    else:
        num= (3 * num) + 1

    print(f"-> {num}", end="")
    
    oper_reali+=1

print("cantidad de operaciones realizadas: ",oper_reali)

#la conjetura de collatz es un problema matematico que me parece muy interezante, porque al dia de hoy 
#no está demostrado si absolutamente todo entero positivo termina cayendo en 1

# Martu: Excelente!! Es un problema interesante...