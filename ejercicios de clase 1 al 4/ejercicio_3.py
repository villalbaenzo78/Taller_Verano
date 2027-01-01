#3. Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. 
#Crear un método que calcule el área. Crear un método que calcule el perímetro.
import math
#3. Crear la clase Circulo, con el atributo radio. Crear el constructor que recibe el radio. 
#Crear un método que calcule el área. Crear un método que calcule el perímetro.
import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * (self.radio ** 2)

    def perimetro(self):
        return 2 * math.pi * self.radio


circulo1 = Circulo(5)
print(f"Area: {circulo1.area():.2f}")
print(f"Perimetro: {circulo1.perimetro():.2f}")

circulo2 = Circulo(2)
print(f"Area: {circulo2.area():.2f}")
print(f"Perimetro: {circulo2.perimetro():.2f}")

#importe el modulo math asi no tengo qeu andar escribiendo el numero pi directamente.

# Martu: Impecable! Solo por una cuestión de formato, podrías redondear los resultados a 2 decimales.
#lito profe