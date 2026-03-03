# Crear matriz de asientos[3][4]
asientos = [[0 for j in range(4)] for i in range(3)]

# Ingresar fila
f = int(input("Ingrese fila (0 a 2): "))

# Ingresar columna
c = int(input("Ingrese columna (0 a 3): "))

# Marcar asiento como ocupado
asientos[f][c] = 1

# Mostrar estado de la sala
print("Estado de la sala:")

for i in range(3):
    for j in range(4):
        print(asientos[i][j], end="")
    print()
