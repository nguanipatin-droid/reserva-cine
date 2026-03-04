# Reserva de un asiento en sala de cine

# Crear matriz 3x4 inicializada en 0
asientos = [[0 for _ in range(4)] for _ in range(3)]

# Mostrar sala inicial
print("Estado inicial de la sala:")
for fila in asientos:
    for asiento in fila:
        print(asiento, end=" ")
    print()

# Solicitar datos al usuario
f = int(input("Ingrese fila (0 a 2): "))
c = int(input("Ingrese columna (0 a 3): "))

# Validar rango
if 0 <= f <= 2 and 0 <= c <= 3:
    if asientos[f][c] == 0:
        asientos[f][c] = 1
        print("\nAsiento reservado con éxito.")
    else:
        print("\nEl asiento ya está reservado.")
else:
    print("\nFila o columna fuera de rango.")

# Mostrar estado final
print("\nEstado actual de la sala:")
for i in range(3):
    for j in range(4):
        print(asientos[i][j], end=" ")
    print()
