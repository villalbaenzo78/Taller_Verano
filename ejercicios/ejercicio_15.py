#15. Un robot explora un terreno representado por un diccionario cuyas claves son tuplas de coordenadas (x, y) y cuyos valores indican el contenido de cada posición.
#mapa = {(0, 0): "libre",(1, 0): "obstaculo",(2, 0): "libre",(0, 1): "victima",(1, 1): "libre"}
#Dada la posición actual del robot y un desplazamiento (dx, dy):
#- Calcular las coordenadas de destino.
#- Indicar si el destino pertenece a la zona explorada.
#- Indicar si es posible desplazarse hasta allí (la posición debe estar registrada y no contener un obstáculo).
#El programa debe funcionar también cuando el destino no existe en el diccionario, sin generar un error.


mapa = {(0, 0): "libre", (1, 0): "obstaculo", (2, 0): "libre", (0, 1): "victima",(1, 1): "libre", }
x, y = 0, 0  # Posición actual
dx, dy = 1, 0 #para que el robotito se mueva hay que modificar estos valores.

destino=(x + dx, y + dy)  #Calculo coordenadas de destino x + dx por un lado y y + dy por el otro lado
contenido_del_destino= mapa.get(destino, "desconocido")  #Obtengo el contenido de la posición destino, si no existe devuelve "desconocido"

explorado = destino in mapa
puede_avanzar = explorado and contenido_del_destino != "obstaculo" #el robotito avanza siempre que la posision destino esteexplorada y no contenga un obstáculo

print("destino: ", destino)
print("zona explorada: ", explorado)
print("puede desplazarse: ", puede_avanzar)

#parecia ser el mas complicado pero resulto no serlo tanto al final jaja

# Martu: Muy bien!! Este ejercicio plantea un problema más realista sobre la navegación de un robot, pero no es complejo si entendés 
# cada paso que hay que hacer antes de llegar a la solución!!!