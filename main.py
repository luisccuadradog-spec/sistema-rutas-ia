# main.py
# Interfaz de consola para el Sistema Inteligente de Rutas de Transporte Masivo

from base_conocimiento import ESTACIONES
from motor_busqueda import buscar_mejor_ruta

def mostrar_estaciones():
    print("\n--- ESTACIONES DISPONIBLES EN EL SISTEMA ---")
    lista = list(ESTACIONES.keys())
    for i, est in enumerate(lista, 1):
        print(f"{i:2d}. {est}")
    print("-" * 44)

def normalizar_entrada(texto):
    """Permite que el usuario escriba en minúsculas o mayúsculas sin que falle."""
    texto = texto.strip().lower()
    for estacion in ESTACIONES.keys():
        if estacion.lower() == texto:
            return estacion
    return None

def ejecutar_sistema():
    print("=====================================================")
    print("  SISTEMA INTELIGENTE DE RUTAS - TRANSPORTE MASIVO   ")
    print("  Motor de Inferencia + Búsqueda Heurística A*       ")
    print("=====================================================")

    while True:
        mostrar_estaciones()
        entrada_origen = input("Ingrese la estación de ORIGEN (o 'salir' para terminar): ")
        if entrada_origen.strip().lower() == "salir":
            print("Saliendo del sistema. ¡Buen viaje!")
            break

        origen = normalizar_entrada(entrada_origen)
        if not origen:
            print(f"\n[ERROR] La estación '{entrada_origen}' no existe en la base de conocimiento.")
            continue

        entrada_destino = input("Ingrese la estación de DESTINO: ")
        destino = normalizar_entrada(entrada_destino)
        if not destino:
            print(f"\n[ERROR] La estación '{entrada_destino}' no existe en la base de conocimiento.")
            continue

        if origen == destino:
            print("\n[AVISO] Ya te encuentras en la estación de destino (Tiempo: 0 minutos).")
            continue

        # Ejecutar motor de búsqueda heurística
        ruta, tiempo_total = buscar_mejor_ruta(origen, destino)

        if ruta:
            print("\n" + "=" * 50)
            print(f" RUTA ÓPTIMA ENCONTRADA: {origen} -> {destino}")
            print("=" * 50)
            linea_anterior = None

            for i, (estacion, linea, costo) in enumerate(ruta):
                if i == 0:
                    print(f"  [INICIO] {estacion}")
                else:
                    if linea_anterior and linea_anterior != linea:
                        print(f"     >>> TRANSBORDO a {linea} (+5 min penalización) <<<")
                    print(f"  -> {estacion} (por {linea} | +{costo} min)")
                    linea_anterior = linea

            print("-" * 50)
            print(f" TIEMPO TOTAL ESTIMADO: {tiempo_total} minutos")
            print("=" * 50 + "\n")
        else:
            print("\n[ERROR] No se encontró una ruta posible entre esas estaciones.\n")

        otra = input("¿Desea consultar otra ruta? (s/n): ").strip().lower()
        if otra != "s":
            print("Saliendo del sistema. ¡Buen viaje!")
            break

if __name__ == "__main__":
    ejecutar_sistema()
