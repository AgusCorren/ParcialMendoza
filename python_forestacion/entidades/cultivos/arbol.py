"""Módulo que define la clase base para los cultivos de tipo Árbol."""

from abc import ABC

from python_forestacion.constantes import ALTURA_INICIAL_ARBOL
from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Arbol(Cultivo, ABC):
    """
    Clase base para cultivos que son árboles.

    Añade el atributo de altura, común a todos los árboles.
    Hereda de Cultivo y es abstracta.
    """

    def __init__(self, agua: float, superficie: float):
        """Inicializa un árbol."""
        super().__init__(agua, superficie)
        self._altura: float = ALTURA_INICIAL_ARBOL

    def get_altura(self) -> float:
        """Retorna la altura actual del árbol en metros."""
        return self._altura