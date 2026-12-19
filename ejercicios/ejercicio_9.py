#9. Dada una palabra, imprimir "Longitud válida" si tiene 6 o más caracteres.
palabra="programacion"
#if len(palabra) >= 6:
 #   print("Longitud válida")
#else:
 #   print("Longitud inválida")
    
#y si no tiene 6 o mas caracteres:
#palabra2="messi"
#if len(palabra2) >= 6:
 #   print("Longitud válida")
#else:
#    print("Longitud inválida")

# Martu: Genial!! como TODO bonus (por si estás aburrido...) te propongo que, en vez de tener dos bloques de código para cada palabra, hagas 
# una lista de palabras sobre la que puedas ir iterando y ver si cada uno de sus elementos tiene longitud válida. :)

#si profe aca tiene un ejemplo de como hacerlo con una lista de palabras:
palabras = ["programacion", "messi", "python", "java", "javascript", "c++"]

for palabra in palabras:
    if len(palabra) >= 6:
        print(f"{palabra}: Longitud válida")
    else:
        print(f"{palabra}: Longitud inválida")

# Martu: Excelente!!