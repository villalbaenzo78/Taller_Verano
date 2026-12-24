#17. Diferencias entre mediciones
#Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista que contenga las diferencias entre cada medición y la anterior.
#Ejemplo:
#[100, 85, 70, 75, 50]
#Resultado:
#[-15, -15, 5, -25]
mediciones= [35, 40, 100, 75, 65, 80, 90, 85]
diferencias= []
for i in range(1, len(mediciones)): 
    dif= mediciones[i] - mediciones[i-1] 
    diferencias.append(dif)

print("las mediciones del robotito son: ",mediciones)
print("y las diferencia entre ellas: ",diferencias)
# arranca leyendo desde el indice 1 ya que el elemento del indice 0 no tiene una medicion previa con quien compararlo
#luego  lo que hago es restarle al valor actual o al indice actual el valor anterior, eso me da las diferencias 
#entre las mediciones, osea si da negativo el robot se acerco o si da positivo el robot se alejo y etc

#este estuvo bueno, me parecio a cuando programo mis robots, al que bueno el mismo constantemente tiene que andar
#evaluando las diferencias de distancia que hay entre diferentes medidas que va tomando, para que tome aparte las deciciones
#de que hacer

# Martu: Muy bien!! Este ejercicio muestra de manera bastante sencilla operaciones que se suelen hacer en la práctica :)