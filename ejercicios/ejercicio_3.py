#3. Dada una lista y un elemento, imprimir la lista a partir de ese elemento. Por ejemplo, si la lista es [4, 8, 3, 2, 7, 5] y el elemento es 3, imprimir [3, 2, 7, 5]

#lista = [56, 45 ,4, 9, 2, 100, 34, 1 , 88, 12, 5]
#print("la lista es impresa a partir de", lista[4:])

# Martu: Rehacer. El ejercicio pide que se imprima la lista a partir de un elemento específico, no de un índice fijo. Además, fijate que 
# la solución no sea hardcodeada, es decir, que funcione para cualquier elemento que se elija, no solo para un índice fijo.


#aca rehago el ejercicio lueego de investigar la funcion que se utiliza en este caso que es index()
lista = [56, 45 ,4, 9, 2, 100, 34, 1 , 88, 12, 5]
elemento = 4

if elemento in lista:
    indice = lista.index(elemento)
    print("la lista es impresa a partir de", lista[indice:])
else:
    print("El elemento no está en la lista")

# Martu: Impecable!


