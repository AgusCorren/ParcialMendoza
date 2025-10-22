"""Módulo que define el cultivo de tipo Lechuga."""

from python_forestacion.constantes import (
    AGUA_INICIAL_LECHUGA,
    SUPERFICIE_LECHUGA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Lechuga(Hortaliza):
    """Representa un cultivo de Lechuga."""

    def __init__(self):
        """Inicializa una Lechuga con valores de constantes."""
        super().__init__(
            agua=AGUA_INICIAL_LECHUGA,
            superficie=SUPERFICIE_LECHUGA
        )