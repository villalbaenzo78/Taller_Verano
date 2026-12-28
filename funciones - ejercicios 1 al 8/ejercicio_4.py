#4. Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con 
#un . "esto es ejemplo"->"Esto es ejemplo."

def formato_correcto(texto):
    if not texto:
        return ""
    texto = texto[0].upper() + texto[1:]

    if not texto.endswith("."):
        texto = texto + "."

    return texto
print(formato_correcto("esto es un ejemplo"))   
print(formato_correcto("esto es tambien es un ejemplo."))  

# Martu: Muy bien!! Como TODO, resolvé los casos en los que la cadena tiene varios espacios y/o puntos al inicio o al final.