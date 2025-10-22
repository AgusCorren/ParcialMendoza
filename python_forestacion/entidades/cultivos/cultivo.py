"""Módulo que define la clase base abstracta para todos los cultivos."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.patrones.strategy.absorcion_strategy import (
        AbsorcionStrategy,
    )


class Cultivo(ABC):
    """
    Clase base abstracta para todos los cultivos del sistema.
    """
    _id_counter: int = 0

    def __init__(self, agua: float, superficie: float):
        """Inicializa un cultivo con su agua y superficie."""
        Cultivo._id_counter += 1
        self._id: int = Cultivo._id_counter
        self._agua: float = agua
        self._superficie: float = superficie
        self._absorcion_strategy: Optional['AbsorcionStrategy'] = None

    def get_id(self) -> int:
        """Retorna el ID único del cultivo."""
        return self._id

    def get_agua(self) -> float:
        """Retorna la cantidad de agua (litros) almacenada por el cultivo."""
        return self._agua

    def set_agua(self, agua: float) -> None:
        """Establece la cantidad de agua del cultivo."""
        self._agua = agua

    def get_superficie(self) -> float:
        """Retorna la superficie (m²) que ocupa el cultivo."""
        return self._superficie

    def set_absorcion_strategy(self, strategy: 'AbsorcionStrategy') -> None:
        """Establece la estrategia de absorción de agua."""
        self._absorcion_strategy = strategy

    def absorber_agua(self, cantidad: float) -> None:
        """Delega la absorción de agua a la estrategia configurada."""
        if self._absorcion_strategy:
            self._absorcion_strategy.absorber(self, cantidad)
        else:
            print(f"Advertencia: Cultivo ID {self._id} no tiene estrategia de absorción.")