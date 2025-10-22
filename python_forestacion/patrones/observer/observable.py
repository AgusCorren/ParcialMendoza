"""Módulo que define la clase base Observable para el patrón Observer."""

from abc import ABC
from typing import Generic, List, TypeVar

from .observer import Observer

T = TypeVar('T')


class Observable(Generic[T], ABC):
    """
    Clase base para objetos que pueden ser observados.

    Mantiene una lista de observadores y los notifica cuando ocurre un evento.
    """

    def __init__(self):
        """Inicializa el observable con una lista vacía de observadores."""
        self._observers: List[Observer[T]] = []

    def attach(self, observer: Observer[T]) -> None:
        """Agrega un observador a la lista."""
        if observer not in self._observers:
            self._observers.append(observer)

    def notify(self, data: T) -> None:
        """Notifica a todos los observadores suscritos, pasándoles datos."""
        for observer in self._observers:
            observer.update(data)