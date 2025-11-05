frase = input("Ingresa una frase: ")

# Convertir la frase en lista de palabras (minúsculas para comparar)
palabras = frase.lower().split()

# Palabras únicas usando set
palabras_unicas = set(palabras)

print("\nPalabras únicas:")
print(palabras_unicas)

# Diccionario con la cantidad de veces que aparece cada palabra
conteo_palabras = {}
for palabra in palabras:
    if palabra in conteo_palabras:
        conteo_palabras[palabra] += 1
    else:
        conteo_palabras[palabra] = 1

print("\nCantidad de veces que aparece cada palabra:")
print(conteo_palabras)