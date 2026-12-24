#21. Decisiones de un robot
#Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho. Un obstáculo se considera cercano cuando está a menos de 20 cm.
#Generar aleatoriamente para cada sensor un nro entre 1 y 40 (frontal, izquierdo, derecho).
#Determinar qué acción debe realizar el robot según las siguientes reglas:
#- Si no tiene un obstáculo cercano adelante, avanzar.
#- Si tiene un obstáculo adelante y ambos lados tienen obstáculo, retroceder.
#- Si tiene un obstáculo adelante y ambos lados están libres, girar hacia el lado que tenga mayor distancia. En caso de empate, girar a la derecha.
#- Si tiene un obstáculo adelante y sólo uno de los lados está libre, girar hacia ese lado.
#Ejemplo: frontal = 10 cm, izquierdo = 35 cm, derecho = 60 cm.
#Resultado: "Girar a la derecha".
#Esta acción se debe repetir 20 veces (que genere los nros aleatorios y que luego imprima hacia dónde va).
import random
lim_cem=20

for paso in range (1, 21):
    sen_frontal= random.randint(1, 40)
    sen_derecho= random.randint(1, 40)
    sen_izquierdo= random.randint(1, 40)

    obsta_frente= sen_frontal < lim_cem
    obsta_izquierdo= sen_izquierdo < lim_cem
    obsta_derecho= sen_derecho < lim_cem

    if not obsta_frente:
        accion= "Avanzar"
    elif obsta_izquierdo and obsta_derecho:
        accion= "Retroceder"
    elif not obsta_izquierdo and not obsta_derecho:
        if sen_derecho >= sen_izquierdo:
            accion= "Girar a la derecha"
        else:
            accion = "Girar a la izquierda"
    elif not obsta_izquierdo:
        accion = "Girar a la izquierda"
    else:
        accion = "Girar a la derecha"

    print(f"[{paso}/20] F={sen_frontal}cm, I={sen_izquierdo}cm, D={sen_derecho}cm -> {accion}")
    
    #este ejercicio me parecio muy entretenido y nuevamente parecido
    #a programar robots de sumo o laberinto y tener que imprimir la salida y que hace el robot
    #por el monitor serie

    #profe consulta, prefiere que cada ejercicio los siga poniendo en esta  misma carpeta asi como estan ahora? o que los divida en carpetas a como ustedes 
    # dan los ejercicios? osea en una carpeta ejercicios del 1 al 10, y luego otra carpetas del 11 al 15 y etc?.

# Martu: Excelente!! Me gusta mucho que hayas simplificado la lógica de decisiones del robot. Con respecto a tu consulta, yo prefiero que los separes 
# en carpetas por tandas de ejercicios, pero no es obligatorio!!!