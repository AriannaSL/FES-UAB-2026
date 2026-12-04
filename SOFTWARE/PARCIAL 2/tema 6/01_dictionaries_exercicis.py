###
# EXERCICIS (diccionaris)
###

# Exercici 1: Crear un diccionari
# Crea un diccionari anomenat estudiant amb les claus "nom", "edat" i "assignatures"
# (aquesta última, una llista amb tres assignatures). Imprimeix-lo.
print("\nExercici 1:")
estudiant = {
    "nom": "Arianna", 
    "edat": 19,
    "assignatures": ["Matematiques", "Física", "Química"]
}
print(estudiant)

# Exercici 2: Accedir i modificar
# Imprimeix la segona assignatura de l'estudiant i canvia'n l'edat a un valor nou.
print("\nExercici 2:")
estudiant["edat"]= 20
print(estudiant["nom"])
print(estudiant["edat"])
print(estudiant["assignatures"][1])

# Exercici 3: Afegir i eliminar
# Afegeix la clau "grau" a l'estudiant i elimina després la clau "edat" amb del.
print("\nExercici 3:")
estudiant["grau"] = "Eng Sistemes Telecos" #AFEGIR CLAU NOVA DINS DICCIONARI!!! 
del estudiant["edat"]
print(estudiant)

# Exercici 4: Comprovar claus
# Comprova amb in si existeixen les claus "nom" i "email" i imprimeix el resultat.
print("\nExercici 4:")
print("name" in estudiant) 
print("email" in estudiant)
    #FEM SERVIR "in" PER COMPROVAR SI EXISTEIXEN AQUESTES CLAUS AL DICCIONARI


# Exercici 5: Recórrer un diccionari
# Recorre el diccionari amb un bucle for i items() i imprimeix cada parella com "clau: valor".
print("\nExercici 5:")
for clau, valor in estudiant.items(): #ITEMS() POSA TOTS ELS ELEMENTS UN PER UN
    print(f"{clau}: {valor}") 
    #PER CADA "LLISTA" DE ESTUDIANTS, ":" ELS VALORS DE DINS COM "ARIANNA", "19",...

# Exercici 6: Comptar paraules
# Donada la llista de paraules:
# Crea un diccionari que indiqui quantes vegades apareix cada paraula.
print("\nExercici 6:")
paraules = ["sol", "lluna", "sol", "estrella", "lluna", "sol"]
recompte = {}

for paraula in paraules:
    if paraula in recompte:
        recompte[paraula] = +1
    else: 
        recompte[paraula] = 1
print(recompte) 