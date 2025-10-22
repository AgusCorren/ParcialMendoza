"""Módulo para constantes centralizadas del sistema."""

# --- Riego ---
AGUA_MINIMA_RIEGO = 10.0  # Litros consumidos por la plantación al regar.
AGUA_INICIAL_PLANTACION = 500.0

# --- Cultivos: Pino ---
SUPERFICIE_PINO = 2.0  # m²
AGUA_INICIAL_PINO = 2.0  # litros
ALTURA_INICIAL_ARBOL = 1.0  # metros

# --- Cultivos: Olivo ---
SUPERFICIE_OLIVO = 3.0  # m²
AGUA_INICIAL_OLIVO = 5.0  # litros

# --- Cultivos: Hortalizas ---
SUPERFICIE_LECHUGA = 0.10  # m²
AGUA_INICIAL_LECHUGA = 1.0  # litros
SUPERFICIE_ZANAHORIA = 0.15  # m²
AGUA_INICIAL_ZANAHORIA = 0.0  # litros

# --- Persistencia ---
DIRECTORIO_DATA = "data"
EXTENSION_DATA = ".dat"

# --- Concurrencia ---
THREAD_JOIN_TIMEOUT = 2.0  # segundos

# --- Riego Automático ---
INTERVALO_SENSOR_TEMPERATURA = 2.0  # segundos
SENSOR_TEMP_MIN = -25  # °C
SENSOR_TEMP_MAX = 50  # °C
INTERVALO_SENSOR_HUMEDAD = 3.0  # segundos
SENSOR_HUMEDAD_MIN = 0  # %
SENSOR_HUMEDAD_MAX = 100  # %
INTERVALO_CONTROL_RIEGO = 2.5  # segundos
TEMP_MAX_RIEGO = 30.0  # °C
HUMEDAD_MIN_RIEGO = 20.0  # %

# --- Personal ---
HORAS_MINIMAS_TAREA = 1

# --- Tipos de Cultivo (para Factory y Registry) ---
TIPO_CULTIVO = "tipo_cultivo"