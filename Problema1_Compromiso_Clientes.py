clientes = [
    [101, 200, 10],
    [102, 45, 2],
    [103, 120, 5],
    [104, 250, 12],
    [105, 90, 2]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

for cliente in clientes:
    resultado = clasificar_compromiso(cliente[1], cliente[2])
    print("Cliente:", cliente[0], "- Compromiso:", resultado)
