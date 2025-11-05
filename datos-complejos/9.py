agenda = {
    ('Lunes', '10:00'): 'Reunión con cliente',
    ('Lunes', '15:00'): 'Entrega de proyecto',
    ('Martes', '09:00'): 'Capacitación Python',
    ('Miércoles', '14:00'): 'Revisión de código',
    ('Jueves', '11:00'): 'Stand-up meeting'
}

print("=== AGENDA DE EVENTOS ===\n")
print("Agenda actual:")
for (dia, hora), evento in agenda.items():
    print(f"{dia} a las {hora}: {evento}")

print("\n=== CONSULTAR ACTIVIDAD ===")
dia = input("Ingresa el día: ")
hora = input("Ingresa la hora (formato HH:MM): ")

clave = (dia, hora)

if clave in agenda:
    print(f"\nActividad: {agenda[clave]}")
else:
    print(f"\nNo hay ninguna actividad programada para el {dia} a las {hora}.")