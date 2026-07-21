# ------------------------------------------------------
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final
# Problema 1
# ------------------------------------------------------

# Matriz con la información de las sesiones
# [ID Cliente, Duración (segundos), Número de clics]

sesiones = [
    [101, 220, 10],
    [102, 45, 2],
    [103, 120, 6],
    [104, 300, 12],
    [105, 80, 2]
]

# Función para clasificar el compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


print("========================================")
print(" INFORME DE COMPROMISO DE LOS CLIENTES")
print("========================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Duración:", duracion, "segundos")
    print("Número de clics:", clics)
    print("Clasificación:", clasificacion)
    print("----------------------------------------")