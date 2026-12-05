# Fase 5 - Evaluación Final POA
# Problema 1: Clasificación del nivel de compromiso de sesiones
# Curso: Fundamentos de Programación (213022) - UNAD


# Datos iniciales: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 10],
    ["C003", 120, 5],
    ["C004", 200, 2],
    ["C005", 190, 9],
    ["C006", 90, 7],
]


def clasificar_compromiso(duracion, clics):
    """Retorna 'Alto', 'Bajo' o 'Medio' según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(matriz):
    """Recorre la matriz e imprime el ID del cliente y su clasificación."""
    print("=" * 40)
    print("  INFORME DE COMPROMISO POR SESIÓN")
    print("=" * 40)
    print(f"{'ID Cliente':<12}{'Duración':<10}{'Clics':<8}{'Nivel'}")
    print("-" * 40)
    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<10}{clics:<8}{nivel}")
    print("=" * 40)


mostrar_informe(sesiones)
