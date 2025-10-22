"""Módulo que define la entidad Plantacion."""

from typing import List

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.excepciones.excepciones_negocio import (
    SuperficieInsuficienteError,
)

class Plantacion:
    """
    Representa una plantación dentro de un terreno.

    Contiene una lista de cultivos, gestiona el agua disponible y controla
    la superficie ocupada versus la disponible.
    """

    def __init__(self, nombre: str, superficie: float, agua: float):
        """Inicializa una plantación."""
        self._nombre: str = nombre
        self._superficie_total: float = superficie
        self._agua_disponible: float = agua
        self._cultivos: List[Cultivo] = []
        self._trabajadores: List[Trabajador] = []

    @property
    def nombre(self) -> str:
        """Retorna el nombre de la plantación."""
        return self._nombre

    def get_superficie_disponible(self) -> float:
        """
        Calcula y retorna la superficie disponible para plantar.

        Resta la superficie ocupada por los cultivos existentes a la
        superficie total de la plantación.
        """
        superficie_ocupada = sum(c.get_superficie() for c in self._cultivos)
        return self._superficie_total - superficie_ocupada

    def agregar_cultivo(self, cultivo: Cultivo):
        """
        Agrega un nuevo cultivo a la plantación si hay superficie disponible.

        Raises:
            SuperficieInsuficienteError: Si no hay suficiente espacio.
        """
        if self.get_superficie_disponible() < cultivo.get_superficie():
            raise SuperficieInsuficienteError(
                self.get_superficie_disponible(), cultivo.get_superficie()
            )
        self._cultivos.append(cultivo)

    def get_cultivos(self) -> List[Cultivo]:
        """Retorna una copia de la lista de cultivos para protegerla."""
        return self._cultivos.copy()

    def get_agua_disponible(self) -> float:
        """Retorna la cantidad de agua disponible en la plantación."""
        return self._agua_disponible

    def set_agua_disponible(self, cantidad: float) -> None:
        """Establece la cantidad de agua disponible."""
        self._agua_disponible = cantidad

    def agregar_trabajador(self, trabajador: Trabajador) -> None:
        """Agrega un trabajador a la plantación."""
        self._trabajadores.append(trabajador)