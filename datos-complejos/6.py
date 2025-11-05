alumnos_notas = {}

print("=== INGRESO DE ALUMNOS Y NOTAS ===\n")

# Ingresar 3 alumnos con sus 3 notas
for i in range(3):
    nombre = input(f"Alumno {i+1} - Nombre: ")
    
    print(f"Ingresa las 3 notas de {nombre}:")
    nota1 = float(input("  Nota 1: "))
    nota2 = float(input("  Nota 2: "))
    nota3 = float(input("  Nota 3: "))
    
    # Guardar las notas como tupla
    alumnos_notas[nombre] = (nota1, nota2, nota3)
    print()

# Mostrar promedios
print("\n=== PROMEDIOS ===")
for nombre, notas in alumnos_notas.items():
    promedio = sum(notas) / len(notas)
    print(f"{nombre}: {promedio:.2f}")