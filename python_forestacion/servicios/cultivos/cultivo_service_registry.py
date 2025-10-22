"""Módulo que implementa el patrón Singleton y Registry para los servicios de cultivo."""

from typing import Dict, Type

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.patrones.singleton.singleton import Singleton
from .arbol_service import ArbolService
from .cultivo_service import CultivoService


class HortalizaService(CultivoService):
    """Lógica de negocio común a todas las hortalizas."""
    def empaquetar(self, cultivo: Hortaliza) -> str:
        return f"Bolsa biodegradable para hortaliza ID {cultivo.get_id()}"


class CultivoServiceRegistry(metaclass=Singleton):
    """
    Registro centralizado para los servicios de cultivo.

    Usa el patrón Singleton para garantizar una única instancia.
    Usa el patrón Registry para mapear tipos de cultivo a sus servicios.
    """

    def __init__(self):
        """Inicializa el registro con los servicios correspondientes."""
        self._arbol_service = ArbolService()
        self._hortaliza_service = HortalizaService()

        self._registry: Dict[Type[Cultivo], CultivoService] = {
            Arbol: self._arbol_service,
            Hortaliza: self._hortaliza_service,
        }

    def get_service(self, cultivo: Cultivo) -> CultivoService:
        """
        Obtiene el servicio apropiado para un tipo de cultivo.

        Busca el tipo base (Arbol o Hortaliza) para encontrar el servicio.
        """
        for tipo_base, service in self._registry.items():
            if isinstance(cultivo, tipo_base):
                return service
        raise TypeError(f"No se encontró un servicio para el tipo {type(cultivo).__name__}")