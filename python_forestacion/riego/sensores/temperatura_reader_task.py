"""Módulo del sensor de temperatura, que actúa como Observable."""

import random
import threading
import time

from python_forestacion.constantes import (
    INTERVALO_SENSOR_TEMPERATURA,
    SENSOR_TEMP_MAX,
    SENSOR_TEMP_MIN,
)
from python_forestacion.patrones.observer.observable import Observable


class TemperaturaReaderTask(threading.Thread, Observable):
    """Simula un sensor de temperatura que notifica a sus observadores."""

    def __init__(self):
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)
        self._stop_event = threading.Event()

    def run(self) -> None:
        """Bucle principal que lee y notifica la temperatura."""
        while not self._stop_event.is_set():
            temperatura = random.uniform(SENSOR_TEMP_MIN, SENSOR_TEMP_MAX)
            print(f"[SENSOR] Temperatura detectada: {temperatura:.2f}°C")
            self.notify({"temp": temperatura})
            time.sleep(INTERVALO_SENSOR_TEMPERATURA)

    def stop(self):
        """Señal para detener el hilo de forma segura."""
        self._stop_event.set()