#4. Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False, arranca en True). 
#Crear el constructor que recibe la fuerza. Crear un método agregarFuerza(valor), que aumenta la fuerza en ese valor, no 
#superando 10. Crear el método de instancia luchar(otroRobot), que recibe otro robot y devuelve True o False si 
#ganó el robot que recibió el método, y disminuye su fuerza en el valor de fuerza que tenía el otro robot. 
#El robot que pierde pasa su atributo vivo a False.
#r1=RobotLucha(8)
#r2=RobotLucha(6)
#print(r1.fuerza) #8
#print(r2.fuerza) #6
#print(r1.luchar(r2)) #True
#print(r1.fuerza) #2
#print(r2.vivo) #False
#4. Crear la clase RobotLucha, con el atributo fuerza (valor entre 1 y 10), y vivo (valor True o False, arranca en True). 
#Crear el constructor que recibe la fuerza. Crear un método agregarFuerza(valor), que aumenta la fuerza en ese valor, no 
#superando 10. Crear el método de instancia luchar(otroRobot), que recibe otro robot y devuelve True o False si 
#ganó el robot que recibió el método, y disminuye su fuerza en el valor de fuerza que tenía el otro robot. 
#El robot que pierde pasa su atributo vivo a False.

class RobotLucha:
    def __init__(self, fuerza):
        if fuerza < 1:
            self.fuerza = 1
        elif fuerza > 10:
            self.fuerza = 10
        else:
            self.fuerza = fuerza
        self.vivo = True

    def agregarFuerza(self, valor):
        self.fuerza += valor
        if self.fuerza > 10:
            self.fuerza = 10

    def luchar(self, otrRobot):
        fza_propia = self.fuerza
        fza_rival = otrRobot.fuerza

        if fza_propia >= fza_rival:
            self.fuerza = max(0, fza_propia - fza_rival)
            otrRobot.fuerza = max(0, fza_rival - fza_propia)
            otrRobot.vivo = False
            return True
        else:
            otrRobot.fuerza = max(0, fza_rival - fza_propia)
            self.fuerza = max(0, fza_propia - fza_rival)
            self.vivo = False
            return False


r1 = RobotLucha(5)
r2 = RobotLucha(9)

print(r1.fuerza)          #
print(r2.fuerza)      

print(r1.luchar(r2))   

print(r1.fuerza)         
print(r2.fuerza)        

print(r1.vivo)            



# Martu: Muy bien!! Como TODO, podrías tambier disminuir la fuerza del robot que pierde en la misma cantidad que la del ganador.
#lito