#20. Clasificación de triángulos
#Dados tres números que representan las longitudes de los lados de un triángulo, determinar si:
#- No forman un triángulo válido.
#- Forman un triángulo equilátero.
#- Forman un triángulo isósceles.
#- Forman un triángulo escaleno.
#Recordar que cada lado debe ser menor que la suma de los otros dos y mayor que cero.
num1=int(input("ingrese longitud del lado 1: "))
num2=int(input("ingrese longitud del lado 2: "))
num3=int(input("ingrese longitud del lado 3: "))

tria_valido = (
    num1 > 0 and num2 > 0 and num3 > 0
    and num1 < num2 + num3
    and num2 < num1 + num3
    and num3 < num1 + num2
)

if not tria_valido:  #con el not si la validacion del triangulo no es valida termina ahi.
    print("no es un triangulo valido")

elif num1 == num2 == num3:
    print("Es un triángulo equilátero.")

elif num1 == num2 or num1 == num3 or num2 == num3:
    print("Es un triángulo isósceles.")

else:
    print("Es un triángulo escaleno.")

# Martu: Genial!!