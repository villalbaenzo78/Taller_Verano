#4. Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas y finalizando con 
#un . "esto es ejemplo"->"Esto es ejemplo."
def formato_correcto(texto):
    texto = texto.strip(" .")

    if not texto:
        return ""
    texto = texto[0].upper() + texto[1:]

    if not texto.endswith("."):
        texto = texto + "."

    return texto


print(formato_correcto("   esto es un ejemplo   "))       
print(formato_correcto("...ejemplo..."))       
print(formato_correcto("  ..esto es ejemplo...  "))       
print(formato_correcto("   ...   "))                      

# Martu: Muy bien!! Como TODO, resolvé los casos en los que la cadena tiene varios espacios y/o puntos al inicio o al final.
#lito

# Martu: Excelente!