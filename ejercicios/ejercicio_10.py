#10. Dado un número entero, imprimir la cantidad de ceros que hay al final del número.
numero=104350000
ceros_al_final=0
if numero == 0:
    ceros_al_final=1 
else:
    while numero > 0 and numero % 10==0:         
        ceros_al_final +=1 
        numero //= 10 
print(ceros_al_final)
#se hace un bucle que se repite mientras el numero sea mayor a 0 y el ultimo digito del numero sea 0
#se suma uno cada que se detecta un 0
#y por ultimo se divide el numero entre 10 para eliminar el ultimo digito y seguir contando los ceros al final

# Martu: Excelente! 