# Sistema Inteligente de Rutas de Transporte Masivo (IA)

Este proyecto implementa un sistema inteligente basado en conocimiento utilizando reglas lógicas y búsqueda heurística (**Algoritmo A\***) para calcular la ruta óptima entre dos estaciones de un sistema de transporte masivo (modelado sobre el Metro de Medellín).

## Estructura del Proyecto
* `base_conocimiento.py`: Contiene los hechos (estaciones y coordenadas) y las reglas lógicas de conexión entre líneas y penalización por transbordo.
* `motor_busqueda.py`: Implementa el motor de inferencia y el algoritmo de búsqueda informada **A\*** utilizando la distancia euclidiana como función heurística $h(n)$.
* `main.py`: Interfaz de consola interactiva para consultar rutas, visualizar transbordos y validar entradas del usuario.
* `Pruebas_Sistema.pdf`: Documento con las capturas de pantalla y el análisis de las pruebas realizadas.

## Requisitos e Instrucciones de Ejecución
1. Tener instalado **Python 3.8 o superior** (el proyecto utiliza únicamente librerías estándar de Python, por lo que no requiere instalar paquetes externos).
2. Clonar este repositorio o descargar los archivos en una misma carpeta:
   ```bash
   git clone https://github.com
   ```
3. Abrir una terminal dentro de la carpeta del proyecto y ejecutar el archivo principal:
   ```bash
   python main.py
   ```
4. Seguir las instrucciones en pantalla ingresando la estación de **ORIGEN** y la estación de **DESTINO**.
