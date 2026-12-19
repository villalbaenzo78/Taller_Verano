#11. Dada una lista y un número entero positivo N, desplazar los primeros N elementos al final de la lista. El valor de N es menor a la longitud de la lista.
#Ejemplo: [10, 20, 30, 40, 50], N = 3 → [40, 50, 10, 20, 30]

nums = [10, 20, 30, 40, 50, 60, 70 ,80, 90, 100]
n = 2
resultado = nums[n:] + nums[:n]
print(resultado)  

#otra forma que encontre es que en python con def se puede hacer una funcion que modifique la lista en sitio, osea, sin crear una nueva lista.

nums2 = [10, 20, 30, 40, 50, 60, 70 ,80, 90, 100]
N2 = 4
def desplazar_izquierda_en_sitio(lista, n):
    lista[:] = lista[n:] + lista[:n]

desplazar_izquierda_en_sitio(nums2, N2)
print(nums2)  
