"""Servicio para la lógica de cosecha."""

from collections import defaultdict
from typing import Dict, List

from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry,
)


class CosechaService:
    """Encapsula la lógica de negocio para cosechar y empaquetar."""

    def __init__(self):
        """Inicializa el servicio obteniendo la instancia del Registry."""
        self._registry = CultivoServiceRegistry()

    def cosechar_y_empaquetar(self, plantacion: Plantacion) -> Dict[str, List[str]]:
        """
        Cosecha todos los cultivos de una plantación y los empaqueta.
        """
        resultados = defaultdict(list)
        for cultivo in plantacion.get_cultivos():
            service = self._registry.get_service(cultivo)
            paquete = service.empaquetar(cultivo)
            resultados[type(cultivo).__name__].append(paquete)
        return resultados