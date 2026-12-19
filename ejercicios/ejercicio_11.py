#11. Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.
#Ejemplo: [10, 20, 30, 40, 50], N = 3 → [40, 50, 10, 20, 30]

nums = [10, 20, 30, 40, 50, 60, 70 ,80, 90, 100]
n = 2
resultado = nums[n:] + nums[:n]
print(resultado)  

#otra forma que encontre es que en python con def se puede hacer una funcion que modifique la lista en sitio, osea, sin crear una nueva lista.

nums2 = [10, 20, 30, 40, 50, 60, 70 ,80, 90, 100]
N2 = 4
def desplazar_izquierda_en_sitio(lista, n): # NOTE (Martu): Contenido de la próxima clase... :)
    lista[:] = lista[n:] + lista[:n]
    # Martu: Como vos bien decís, en este caso la función modifica la lista original, pero también podría devolver la lista modificada, 
    # para hacer eso, hacemos "return lista".

desplazar_izquierda_en_sitio(nums2, N2)
print(nums2)  

# Martu: Geniales ambas soluciones!