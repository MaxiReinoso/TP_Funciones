parcial1 = {101, 102, 103, 104, 105}
parcial2 = {103, 104, 106, 107, 108}

print("Estudiantes que aprobaron Parcial 1:", parcial1)
print("Estudiantes que aprobaron Parcial 2:", parcial2)

# Estudiantes que aprobaron ambos parciales (intersección)
ambos_parciales = parcial1 & parcial2
print("\nEstudiantes que aprobaron AMBOS parciales:")
print(ambos_parciales)

# Estudiantes que aprobaron solo uno de los dos (diferencia simétrica)
solo_uno = parcial1 ^ parcial2
print("\nEstudiantes que aprobaron SOLO UNO de los dos parciales:")
print(solo_uno)

# Lista total de estudiantes que aprobaron al menos un parcial (unión)
al_menos_uno = parcial1 | parcial2
print("\nEstudiantes que aprobaron AL MENOS UN parcial:")
print(al_menos_uno)