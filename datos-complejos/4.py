agenda = {}

print("=== AGENDA TELEFÓNICA ===")
print("Ingresa 5 contactos:\n")

for i in range(5):
    nombre = input(f"Contacto {i+1} - Nombre: ")
    telefono = input(f"Contacto {i+1} - Teléfono: ")
    agenda[nombre] = telefono
    print()

print("\n=== CONSULTAR CONTACTO ===")
buscar = input("Ingresa el nombre del contacto a buscar: ")

if buscar in agenda:
    print(f"El teléfono de {buscar} es: {agenda[buscar]}")
else:
    print(f"No se encontró el contacto '{buscar}' en la agenda.")