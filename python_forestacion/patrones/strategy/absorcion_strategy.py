"""Módulo que define la interfaz para el patrón Strategy de absorción de agua."""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from python_forestacion.entidades.cultivos.cultivo import Cultivo


class AbsorcionStrategy(ABC):
    """
    Interfaz para definir algoritmos de absorción de agua.
    """

    @abstractmethod
    def absorber(self, cultivo: "Cultivo", cantidad: float) -> None:
        """Define cómo un cultivo absorbe una cantidad de agua."""
        pass