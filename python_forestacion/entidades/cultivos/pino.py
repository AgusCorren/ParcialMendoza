"""Módulo que define el cultivo de tipo Pino."""

from python_forestacion.constantes import AGUA_INICIAL_PINO, SUPERFICIE_PINO
from python_forestacion.entidades.cultivos.arbol import Arbol


class Pino(Arbol):
    """Representa un cultivo de Pino."""

    def __init__(self):
        """Inicializa un Pino con valores de constantes."""
        super().__init__(
            agua=AGUA_INICIAL_PINO,
            superficie=SUPERFICIE_PINO
        )