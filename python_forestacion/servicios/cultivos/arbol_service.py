"""Servicio base para todos los árboles."""

from python_forestacion.entidades.cultivos.arbol import Arbol
from .cultivo_service import CultivoService


class ArbolService(CultivoService):
    """Lógica de negocio común a todos los árboles."""

    def empaquetar(self, cultivo: Arbol) -> str:
        return f"Cajón de madera para árbol ID {cultivo.get_id()}"