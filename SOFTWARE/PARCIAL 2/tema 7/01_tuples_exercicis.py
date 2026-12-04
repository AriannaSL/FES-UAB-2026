# 📝 Exercicis sobre tuples

# 1️⃣ Crea una tupla amb els noms de 5 ciutats i mostra la segona i la penúltima ciutat.
print("\nExercici1:")
ciutats = ("Barcelona", "Berlin", "Viena", "Bangkok", "Seul")
print("Segona ciutat:", ciutats[1])
print("Penúltima ciutat:", ciutats[3])


# 2️⃣ Donada una tupla amb números enters, compta quantes vegades apareix el número 3 a la tupla.
numeros = (1,3,5,3,7,3,9)
recompte = numeros.count(3)
print("El numero 3 apareix", recompte, "vegades a la tupla")

# 3️⃣ Crea una funció que rebi una tupla amb números i retorni una tupla nova amb els números ordenats de menor a major.
def ordenar_tupla(numeros):
    return tuple(sorted(numeros))

numeros_desordenats = (22,3,0,65,17)
numeros_ordenats = ordenar_tupla(numeros_desordenats)

print("Tupla ordenada: ", numeros_ordenats)
