#7. *Círculos en el mapa*

#En el mapa de un robot de rescate, cada zona peligrosa se representa con un círculo. Crear la clase Circulo, con los atributos x, y 
#(la posición del centro) y radio.

#a) Crear el constructor, que recibe x, y, radio.

#b) Crear los métodos area() y perimetro().

#c) Crear el método escalar(factor), que multiplica el radio por ese factor.

#d) Crear el método distancia(x, y), que devuelve la distancia entre el centro del círculo y ese punto. Se calcula como la raíz 
#cuadrada de (diferencia en x)² + (diferencia en y)². Se puede usar math.sqrt.

#e) Crear el método contienePunto(x, y), que devuelve True si el punto está dentro del círculo o justo en el borde.

#f) Crear el método relacion(otroCirculo), que compara la distancia entre los dos centros con los radios, y devuelve:

#"separados", si la distancia es mayor que la suma de los radios.
#"uno dentro del otro", si la distancia es menor o igual que la diferencia entre el radio más grande y el más chico.
#"se tocan", en cualquier otro caso.

#g) Fuera de la clase, crear la función esSeguro(x, y, zonas), que recibe un punto y una lista de círculos, y devuelve True si el 
#punto no está dentro de ninguno.

#h) Fuera de la clase, crear la función caminoSeguro(puntos, zonas), que recibe una lista de tuplas (x, y) y una lista de círculos, y devuelve 
#el primer punto peligroso del camino. Si todos son seguros, devuelve None.
#Ayuda: conviene dibujar los tres casos del punto f en papel antes de programarlos.



