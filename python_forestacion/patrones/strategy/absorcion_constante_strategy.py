"""Implementación de la estrategia de absorción constante."""

from python_forestacion.entidades.cultivos.cultivo import Cultivo
from python_forestacion.patrones.strategy.absorcion_strategy import AbsorcionStrategy


class AbsorcionConstanteStrategy(AbsorcionStrategy):
    """Estrategia donde el cultivo absorbe una cantidad fija de agua."""

    def absorber(self, cultivo: Cultivo, cantidad: float) -> None:
        """
        El cultivo absorbe hasta el 80% de la cantidad de agua proporcionada.
        """
        agua_absorbida = cantidad * 0.80
        cultivo.set_agua(cultivo.get_agua() + agua_absorbida)
        print(f"  - Hortaliza ID {cultivo.get_id()} absorbió {agua_absorbida:.2f}L (constante).")