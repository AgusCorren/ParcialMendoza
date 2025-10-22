"""Módulo del sensor de humedad, que actúa como Observable."""

import random
import threading
import time

from python_forestacion.constantes import (
    INTERVALO_SENSOR_HUMEDAD,
    SENSOR_HUMEDAD_MAX,
    SENSOR_HUMEDAD_MIN,
)
from python_forestacion.patrones.observer.observable import Observable


class HumedadReaderTask(threading.Thread, Observable):
    """Simula un sensor de humedad que notifica a sus observadores."""

    def __init__(self):
        threading.Thread.__init__(self, daemon=True)
        Observable.__init__(self)
        self._stop_event = threading.Event()

    def run(self) -> None:
        """Bucle principal que lee y notifica la humedad."""
        while not self._stop_event.is_set():
            humedad = random.uniform(SENSOR_HUMEDAD_MIN, SENSOR_HUMEDAD_MAX)
            print(f"[SENSOR] Humedad detectada: {humedad:.2f}%")
            self.notify({"hum": humedad})
            time.sleep(INTERVALO_SENSOR_HUMEDAD)

    def stop(self):
        """Señal para detener el hilo de forma segura."""
        self._stop_event.set()