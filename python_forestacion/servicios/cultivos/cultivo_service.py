"""Servicio base para todos los cultivos."""

from abc import ABC, abstractmethod
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class CultivoService(ABC):
    """Define la interfaz para los servicios de cultivo."""
    @abstractmethod
    def empaquetar(self, cultivo: Cultivo) -> str:
        """Define cómo se empaqueta un cultivo cosechado."""
        pass