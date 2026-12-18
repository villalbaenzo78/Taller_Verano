#7. Dada una lista, el primer elemento debe pasar al final. Si la lista está vacía o tiene un único elemento, debe quedar igual.
lista=[110 ,20, 30 ,40]
if len(lista) > 1:
    elemento_1 = lista[0] #guarda el primer elemento
    del lista[0] # elimino el primer elemento de la lista
    lista.append(elemento_1) #y depues agrego el primer elemento al final de la lista

print(lista)

#investigando encontre el modulo .pop()que lo que hace es eliminar el elemento de la lista y devolverlo, entonces se puede hacer lo mismo que 
# arriba pero con menos codigo. ejemplo del uso para este ejercicio:
lista = [110, 20, 30, 40]

if len(lista) > 1:
    primero = lista.pop(0)
    lista.append(primero)

print(lista) 

# Martu: Genial!!!! Ambas soluciones funcionan, pero la segunda solución que propusiste es mucho más concisa y "realista", el método pop() es de 
# mucha utilidad!.