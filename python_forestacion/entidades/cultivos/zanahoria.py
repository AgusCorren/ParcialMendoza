"""Módulo que define el cultivo de tipo Zanahoria."""

from python_forestacion.constantes import (
    AGUA_INICIAL_ZANAHORIA,
    SUPERFICIE_ZANAHORIA,
)
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza


class Zanahoria(Hortaliza):
    """Representa un cultivo de Zanahoria."""

    def __init__(self):
        """Inicializa una Zanahoria con valores de constantes."""
        super().__init__(
            agua=AGUA_INICIAL_ZANAHORIA,
            superficie=SUPERFICIE_ZANAHORIA
        )