# motor_busqueda.py
# Algoritmo de búsqueda heurística A* (A-Star) aplicando las reglas lógicas

import heapq
import math
from base_conocimiento import ESTACIONES, PENALIZACION_TRANSBORDO, obtener_vecinos


def calcular_heuristica(estacion_actual, estacion_destino):
    """
    Calcula la distancia euclidiana (en línea recta) entre dos estaciones
    usando sus coordenadas (x, y) como función heurística h(n).
    """
    x1, y1 = ESTACIONES[estacion_actual]
    x2, y2 = ESTACIONES[estacion_destino]
    return round(math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2), 2)


def buscar_mejor_ruta(origen, destino):
    """
    Implementa el algoritmo A* para encontrar la ruta óptima entre origen y destino
    evaluando el costo real acumulado g(n) + la heurística h(n).
    """
    # Cola de prioridad: (f_score, g_score, estacion_actual, linea_actual, ruta_recorrida)
    frontera = []
    heuristica_inicial = calcular_heuristica(origen, destino)
    heapq.heappush(frontera, (heuristica_inicial, 0, origen, None, [(origen, "Inicio", 0)]))

    # Diccionario para guardar el menor costo real encontrado hasta cada estado (estacion, linea)
    costos_visitados = {}

    while frontera:
        f_actual, g_actual, estacion_actual, linea_actual, ruta = heapq.heappop(frontera)

        # Si llegamos al destino, devolvemos la ruta y el tiempo total
        if estacion_actual == destino:
            return ruta, g_actual

        estado = (estacion_actual, linea_actual)
        if estado in costos_visitados and costos_visitados[estado] <= g_actual:
            continue
        costos_visitados[estado] = g_actual

        # Evaluar las reglas lógicas de conexión para los vecinos
        for vecino, linea_siguiente, tiempo_tramo in obtener_vecinos(estacion_actual):
            costo_transbordo = 0

            # Aplicar regla de transbordo si cambiamos de línea (excepto al iniciar el viaje)
            if linea_actual is not None and linea_actual != linea_siguiente:
                costo_transbordo = PENALIZACION_TRANSBORDO

            nuevo_g = g_actual + tiempo_tramo + costo_transbordo
            h_vecino = calcular_heuristica(vecino, destino)
            nuevo_f = nuevo_g + h_vecino

            nueva_ruta = ruta + [(vecino, linea_siguiente, tiempo_tramo + costo_transbordo)]
            heapq.heappush(frontera, (nuevo_f, nuevo_g, vecino, linea_siguiente, nueva_ruta))

    return None, float("inf")
