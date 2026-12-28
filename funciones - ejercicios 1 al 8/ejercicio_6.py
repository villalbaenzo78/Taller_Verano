#6. Dada una cadena, devolver la cantidad de dígitos que hay en la cadena. "Acá tenemos 2 dígitos"->1
def contar_digitos(texto):
    contador = 0

    for caracter in texto:
        if caracter.isdigit(): #investigue y encontre que con .isdigit() Devuelve True si el carácter es un dígito numérico
            contador += 1

    return contador

print(contar_digitos("Aca tenemos 2 dígitos"))  
print(contar_digitos("OssKi-BOT V4.0 - 2026"))      
print(contar_digitos("Sin numeros"))            

# Martu: Muy bien!!