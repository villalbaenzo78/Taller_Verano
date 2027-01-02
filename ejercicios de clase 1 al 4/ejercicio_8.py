#8. *Torneo de robots*

#Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"), fuerza (valor entre 1 y 10), vivo (arranca en True) y victorias (arranca en 0).

#a) Crear estos atributos decidiendo si son de clase o de instancia0:

#fuerzaMaxima, con valor 10.
#bonus, con valor 3.
#ventajas, con el diccionario {"fuego": "planta", "planta": "agua", "agua": "fuego"}. Significa que fuego le gana a planta, planta le gana a agua y agua le gana a fuego.

#b) Crear el constructor, que recibe nombre, tipo y fuerza. Si la fuerza es menor a 1, queda en 1. Si supera la máxima, queda en la máxima.

#c) Crear el método agregarFuerza(valor), que aumenta la fuerza sin superar la máxima. Si el robot no está vivo, no hace nada.

#d) Crear el método poder(otroRobot), que devuelve la fuerza con la que pelea contra ese rival: su fuerza, más el bonus si su tipo le gana al tipo del otro.

#e) Crear el método luchar(otroRobot), que devuelve el robot ganador, con estas reglas:

#Si alguno de los dos no está vivo, o si es el mismo robot, no hay pelea: devuelve None y no cambia nada.
#Gana el que tiene más poder. Al ganador se le resta de su fuerza el poder del perdedor (pero nunca baja de 1) y suma una victoria. El perdedor deja de estar vivo.
#Si tienen el mismo poder, los dos dejan de estar vivos y devuelve None.

#f) Fuera de la clase, crear la función torneo(robots), que recibe una lista de robots. El primero pelea con el segundo, el que gana pelea con el tercero, y así sucesivamente. Después de cada pelea, el ganador recupera 4 de fuerza. Si hay empate, el siguiente robot de la lista ocupa el lugar vacío y espera rival. Devuelve el campeón, o None si no quedó ninguno.

#Para pensar: si después de crear los robots escribo RobotLucha.fuerzaMaxima=20, ¿qué robots cambian? ¿Y si escribo r1.fuerzaMaxima=20?

class RobotLucha:
    fuerzaMaxima = 10
    bonus = 3
    ventajas = {
        "fuego": "planta",
        "planta": "agua",
        "agua": "fuego",
    }

    def __init__(self, nombre, tipo, fuerza):
        self.nombre= nombre
        self.tipo= tipo
        if fuerza < 1: # NOTE (Martu): Podés usar las funciones max y min para simplificar esto!
            self.fuerza= 1 # NOTE (Martu): Este '1' está hardcodeado, es más prolijo poner RobotLucha.fuerzaMinima = 1 y llamar al atributo
        elif fuerza > self.fuerzaMaxima:
            self.fuerza= self.fuerzaMaxima
        else:
            self.fuerza= fuerza
        self.vivo= True
        self.victorias= 0

    def agregarFuerza(self, valor):
        if not self.vivo:
            return
        self.fuerza+= valor
        if self.fuerza > self.fuerzaMaxima:
            self.fuerza= self.fuerzaMaxima

    def poder(self, otroRobot):
        total= self.fuerza
        if self.ventajas.get(self.tipo)== otroRobot.tipo:
            total+= self.bonus
        return total

    def luchar(self, otroRobot):
        if otroRobot is self:
            return None
        if not self.vivo or not otroRobot.vivo:
            return None
        poder_propio= self.poder(otroRobot)
        poder_rival= otroRobot.poder(self)

        if poder_propio== poder_rival:
            self.vivo= False
            otroRobot.vivo= False
            return None
        
        if poder_propio > poder_rival:
            ganador= self
            perdedor= otroRobot
            poder_perdedor= poder_rival
        else:
            ganador= otroRobot
            perdedor= self
            poder_perdedor= poder_propio

        ganador.fuerza= max(1, ganador.fuerza - poder_perdedor)
        ganador.victorias+= 1
        perdedor.vivo= False
        return ganador

def torneo(robots):
    if len(robots)== 0:
        return None
    campeon= robots[0]

    for i in range(1, len(robots)):
        retador= robots[i]
        if not campeon.vivo:
            campeon= retador
            continue
        ganador= campeon.luchar(retador)
        if ganador is None:
            campeon= retador
        else:
            campeon= ganador
            campeon.agregarFuerza(4)
    if not campeon.vivo:
        return None 
    return campeon

#si hacemos ue RobotLucha.fuerzaMaxima = 20 cambia la regla para todos los robots que lean RobotLucha.fuerzaMaxima, pero si solo cambiamos r1.fuerzaMaxima = 20 No cambia a los demás robots; crea un atributo propio solo en r1 y de ahora en adelante ese siempre leeria 20 y los demas robotos cualquier otro valor

#en los puntos anteriores hice las pruebas del codigo  poniendolo a ejecutar y tal, pero debia hacerlo? creo que me re mande de cabeza.
# Martu: Está perfecto que dejes las pruebas escritas!! Es más, me simplifica un poco la vida.
#porque no lo decia el enunciado digamos si me adelante con eso perdon, pero si debia hacerlo lo hago con este tambien? o las pruebas debian hacerlas ustedes?.

#en todo cado con esto lo probe

r1 = RobotLucha("Ignis", "fuego", 7)
r2 = RobotLucha("Aqua", "agua", 6)
r3 = RobotLucha("Leaf", "planta", 8)
r4 = RobotLucha("Pyro", "fuego", 6)

print("Poder r1 vs r3 (ventaja fuego->planta):", r1.poder(r3))
print("Mismo robot:", r1.luchar(r1))

r3.agregarFuerza(3)

ganador_torneo = torneo([r1, r2, r3, r4])
if ganador_torneo is not None:
   print("Campeon:", ganador_torneo.nombre, "| Victorias:", ganador_torneo.victorias, "| Fuerza:", ganador_torneo.fuerza)
else:
   print("No quedo campeon (None)")

# Martu: Muy bien!! Ver comentarios para concretizar aún más el código!! :)