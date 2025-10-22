"""Módulo del controlador de riego, que actúa como Observer."""

import threading
import time

from python_forestacion.constantes import (
    HUMEDAD_MIN_RIEGO,
    INTERVALO_CONTROL_RIEGO,
    TEMP_MAX_RIEGO,
)
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.patrones.observer.observer import Observer
from python_forestacion.servicios.negocio.riego_service import RiegoService


class ControlRiegoTask(threading.Thread, Observer):
    """
    Controlador que observa los sensores y decide cuándo regar.
    """

    def __init__(self, plantacion: Plantacion, riego_service: RiegoService):
        super().__init__(daemon=True)
        self._plantacion = plantacion
        self._riego_service = riego_service
        self._last_temp: float = 20.0
        self._last_hum: float = 50.0
        self._stop_event = threading.Event()

    def update(self, data) -> None:
        """Recibe notificaciones de los sensores."""
        if "temp" in data:
            self._last_temp = data["temp"]
        if "hum" in data:
            self._last_hum = data["hum"]

    def run(self) -> None:
        """Bucle principal que verifica las condiciones de riego."""
        while not self._stop_event.is_set():
            if self._last_temp < TEMP_MAX_RIEGO and self._last_hum < HUMEDAD_MIN_RIEGO:
                print(f"[CONTROL] Condiciones óptimas (T: {self._last_temp}°C, H: {self._last_hum}%), iniciando riego.")
                self._riego_service.regar_plantacion(self._plantacion)
            time.sleep(INTERVALO_CONTROL_RIEGO)

    def stop(self):
        """Señal para detener el hilo de forma segura."""
        self._stop_event.set()