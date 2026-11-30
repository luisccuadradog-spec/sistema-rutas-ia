# base_conocimiento.py
# Representación del conocimiento: Hechos (estaciones y coordenadas) y Reglas Lógicas

# 1. HECHOS: Coordenadas (x, y) aproximadas para calcular la heurística (distancia en línea recta)
ESTACIONES = {
    "Niquia": (10, 20),
    "Bello": (10, 18),
    "Acevedo": (10, 15),
    "Caribe": (10, 12),
    "Prado": (10, 10),
    "San Antonio": (10, 8),   # Estación de transbordo principal (Línea A, Línea B, Tranvía)
    "Poblado": (10, 4),
    "Envigado": (10, 1),
    "Cisneros": (8, 8),
    "Suramericana": (6, 8),
    "Estadio": (4, 8),
    "San Javier": (1, 8),
    "Pabellon del Agua": (12, 8),
    "Bicentenario": (14, 8),
    "Oriente": (17, 8)
}

# 2. REGLAS LÓGICAS DE CONEXIÓN:
# Estructura: (Origen, Destino, Linea, Tiempo_Minutos)
# Representa la regla: SI estoy en Origen Y tomo Linea ENTONCES llego a Destino en Tiempo_Minutos
REGLAS_CONEXION = [
    # Línea A (Norte - Sur)
    ("Niquia", "Bello", "Linea A", 3),
    ("Bello", "Acevedo", "Linea A", 4),
    ("Acevedo", "Caribe", "Linea A", 4),
    ("Caribe", "Prado", "Linea A", 3),
    ("Prado", "San Antonio", "Linea A", 2),
    ("San Antonio", "Poblado", "Linea A", 5),
    ("Poblado", "Envigado", "Linea A", 4),

    # Línea B (Centro - Occidente)
    ("San Antonio", "Cisneros", "Linea B", 2),
    ("Cisneros", "Suramericana", "Linea B", 3),
    ("Suramericana", "Estadio", "Linea B", 2),
    ("Estadio", "San Javier", "Linea B", 4),

    # Tranvía T-A (Centro - Oriente)
    ("San Antonio", "Pabellon del Agua", "Tranvia T-A", 3),
    ("Pabellon del Agua", "Bicentenario", "Tranvia T-A", 2),
    ("Bicentenario", "Oriente", "Tranvia T-A", 5)
]

# Regla de penalización por transbordo:
# SI la línea actual es diferente a la línea anterior ENTONCES sumar 5 minutos de espera
PENALIZACION_TRANSBORDO = 5

def obtener_vecinos(estacion_actual):
    """
    Motor de inferencia básico: Evalúa las reglas de conexión de forma bidireccional
    para determinar a qué estaciones se puede avanzar desde la estación actual.
    """
    vecinos = []
    for origen, destino, linea, costo in REGLAS_CONEXION:
        if origen == estacion_actual:
            vecinos.append((destino, linea, costo))
        elif destino == estacion_actual:
            vecinos.append((origen, linea, costo))
    return vecinos
