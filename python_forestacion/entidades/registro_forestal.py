"""Módulo que define la entidad RegistroForestal."""

from typing import List

from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RegistroForestal:
    """
    Entidad principal que agrupa todas las plantaciones del sistema.

    Este es el objeto que será persistido para guardar el estado completo.
    """

    def __init__(self, nombre_registro: str):
        """Inicializa el registro forestal."""
        self.nombre_registro: str = nombre_registro
        self.plantaciones: List[Plantacion] = []

    def agregar_plantacion(self, plantacion: Plantacion) -> None:
        """Agrega una plantación al registro."""
        self.plantaciones.append(plantacion)