#14. Dadas dos listas con los nombres de los participantes de dos competencias, que pueden contener nombres repetidos, determinar:
#- Cuántas personas distintas participaron en total.
#- Cuántas participaron en ambas competencias.
#- Cuántas participaron en una sola competencia.
#Ejemplo:
#soccer = ["Ana", "Juan", "Pedro", "Ana"]
#rescue = ["Pedro", "Lucía", "Ana", "Sofía"]
#Resultado: 5 en total, 2 en ambas y 3 en una sola.

soccer = ["Ana", "Juan", "Pedro", "Ana"]
rescue = ["Pedro", "Lucía", "Sofía"]
set_soccer = set(soccer)  #convierto la lista en un set para eliminar duplicados
set_rescue = set(rescue)  
en_total=set_soccer | set_rescue #total de participantes dsitintos
en_ambas=set_soccer & set_rescue #estan en las dos
en_una_sola= set_soccer ^ set_rescue  #los que estan en una sola

print("Participantes distintos en total: ", len(en_total))
print("Participantes en ambas competencias: ", len(en_ambas))       
print("Participantes en una sola competencia: ", len(en_una_sola))

# Martu: Excelente!!
