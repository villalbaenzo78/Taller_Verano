#1. Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres. Si tiene un nro impar 
#de caracteres, completar el último par con guión bajo. "Un ejemplar"->["Un", " e", "je", "mp","la", "r_"] 

def dividir_en_pares(texto):
    pares = []
    for i in range(0, len(texto), 2):
        par = texto[i:i + 2]
        if len(par) == 1:
            par = par + "_"
        pares.append(par)
    return pares

resultado = dividir_en_pares("yo puedo armar un robot")
print(resultado)

# Martu: Excelente!