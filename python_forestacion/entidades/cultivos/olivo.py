"""Módulo que define la clase para el cultivo de Olivo."""

from python_forestacion.constantes import AGUA_INICIAL_OLIVO, SUPERFICIE_OLIVO
from python_forestacion.entidades.cultivos.arbol import Arbol


class Olivo(Arbol):
    """
    Representa un cultivo de Olivo.

    Hereda de Arbol y utiliza las constantes específicas para su inicialización.
    """

    def __init__(self):
        """Inicializa un Olivo con sus valores por defecto."""
        super().__init__(agua=AGUA_INICIAL_OLIVO, superficie=SUPERFICIE_OLIVO)