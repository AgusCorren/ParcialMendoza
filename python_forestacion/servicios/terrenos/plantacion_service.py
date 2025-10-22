"""Servicio para la lógica de las plantaciones."""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.entidades.cultivos.hortaliza import Hortaliza
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory
from python_forestacion.patrones.strategy.absorcion_constante_strategy import (
    AbsorcionConstanteStrategy,
)
from python_forestacion.patrones.strategy.absorcion_seasonal_strategy import (
    AbsorcionSeasonalStrategy,
)


class PlantacionService:
    """Encapsula la lógica de negocio para operar sobre una plantación."""

    def plantar_cultivo(self, plantacion: Plantacion, tipo_cultivo: str):
        """
        Crea un cultivo usando la Factory y lo planta, asignándole una estrategia.
        """
        cultivo = CultivoFactory.crear_cultivo(tipo_cultivo)

        if isinstance(cultivo, Arbol):
            cultivo.set_absorcion_strategy(AbsorcionSeasonalStrategy())
        elif isinstance(cultivo, Hortaliza):
            cultivo.set_absorcion_strategy(AbsorcionConstanteStrategy())

        plantacion.agregar_cultivo(cultivo)