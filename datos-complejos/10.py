paises_capitales = {
    'Argentina': 'Buenos Aires',
    'Brasil': 'Brasilia',
    'Chile': 'Santiago',
    'Uruguay': 'Montevideo',
    'Paraguay': 'Asunción',
    'Perú': 'Lima',
    'Colombia': 'Bogotá'
}

print("Diccionario original (Países -> Capitales):")
for pais, capital in paises_capitales.items():
    print(f"{pais}: {capital}")

# Invertir el diccionario: capitales -> países
capitales_paises = {}
for pais, capital in paises_capitales.items():
    capitales_paises[capital] = pais

print("\nDiccionario invertido (Capitales -> Países):")
for capital, pais in capitales_paises.items():
    print(f"{capital}: {pais}")