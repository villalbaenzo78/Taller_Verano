#7. Dado un número M y una lista con varios diccionarios de la forma {"prod": "manzana", "pre":5.5}, devolver una 
#lista con los M productos más caros. 2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, 
# {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300}]->[{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]

def masCaros(m, dics):
    copia = dics.copy()  #creo una copia para evitar efectos colaterales sobre listas mutables # NOTE (Martu): Genial! :)
    resultado = []

    for _ in range(m):
        if len(copia) == 0:
            break

        max_idx = 0
        for i in range(1, len(copia)):
            if copia[i]["pre"] > copia[max_idx]["pre"]:
                max_idx = i
        resultado.append(copia[max_idx])
        copia.pop(max_idx)

    return resultado

productos = [
    {"prod": "pan", "pre": 100},
    {"prod": "arroz", "pre": 50},
    {"prod": "leche", "pre": 90},
    {"prod": "carne", "pre": 300},
    {"prod": "galletitas", "pre": 80},
    {"prod": "manteca", "pre": 95},
    {"prod": "juego de manzana", "pre": 110},

]
print(masCaros(2, productos))

#al final no me costo tanto como esperaba, meu deus

# Martu: Excelente!! No es tan complejo el ejercicio, aunque yo en su momento no lo pude resolver, creo que me faltaban un 
# par de amiguitos/asistentes... :)