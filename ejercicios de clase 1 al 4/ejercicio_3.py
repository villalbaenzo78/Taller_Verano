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
print("Area:", circulo1.area())
print("Perimetro:", circulo1.perimetro())

circulo2 = Circulo(2)
print("Area:", circulo2.area())
print("Perimetro:", circulo2.perimetro())
#importe el modulo math asi no tengo qeu andar escribiendo el numero pi directamente.

# Martu: Impecable! Solo por una cuestión de formato, podrías redondear los resultados a 2 decimales.