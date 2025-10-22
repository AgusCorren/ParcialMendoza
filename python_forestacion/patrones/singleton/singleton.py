"""Módulo que provee una implementación genérica del patrón Singleton."""

import threading
from typing import Any


class Singleton(type):
    """
    Metaclase que convierte una clase en un Singleton.

    La primera vez que se instancia la clase, se crea y almacena el objeto.
    Llamadas posteriores retornarán la instancia almacenada.
    Esta implementación es segura para hilos (thread-safe).
    """
    _instances: dict = {}
    _lock: threading.Lock = threading.Lock()

    def __call__(cls, *args: Any, **kwargs: Any) -> Any:
        with cls._lock:
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
        return cls._instances[cls]