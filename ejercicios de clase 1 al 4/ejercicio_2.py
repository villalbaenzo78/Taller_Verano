#1. Crear la clase Perro, con los atributos color, nombre, edad, raza.
#Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0.
#Crear un método que imprima todos los atributos.
#Crear un método de instancia felizCumple, que aumenta la edad en 1.

#2. Agregar el atributo hambre, que va a tener un valor entre 0 y 5. 0 es no hambriento, 5 es muy hambriento. 
#Cuando se crea, arranca en nivel 3. Crear un método de instancia alimentar, que reciba una cantidad de 
#comida y disminuya el hambre en esa cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".

class Perro:
    def __init__(self, color, nombre, raza, edad=0):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.hambre = 3

    def mostrar_datos(self):
        print(
            f"Nombre: {self.nombre} | Raza: {self.raza} | "
            f"Color: {self.color} | Edad: {self.edad} | Hambre: {self.hambre}"
        )

    def felizCumple(self):
        self.edad += 1

    def alimentar(self, cantidad):
        self.hambre = self.hambre - cantidad
        if self.hambre <= 0:
            self.hambre = 0
            print("Estoy lleno!")


perro1 = Perro("marron", "patan", "mestizo")
perro1.mostrar_datos()
perro1.alimentar(-1)

perro1.mostrar_datos()
perro1.alimentar(4)

perro1.felizCumple()
perro1.mostrar_datos()

# Martu: Perfecto!