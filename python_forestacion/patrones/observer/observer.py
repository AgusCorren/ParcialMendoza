"""Módulo que define la interfaz Observer para el patrón Observer."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')


class Observer(Generic[T], ABC):
    """
    Interfaz para objetos que actúan como observadores.
    """

    @abstractmethod
    def update(self, data: T) -> None:
        """Recibe una actualización del objeto observable."""
        pass