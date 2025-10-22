"""Implementación de la estrategia de absorción estacional."""

from python_forestacion.entidades.cultivos.arbol import Arbol
from python_forestacion.patrones.strategy.absorcion_strategy import AbsorcionStrategy


class AbsorcionSeasonalStrategy(AbsorcionStrategy):
    """Estrategia donde el cultivo absorbe toda el agua y crece."""

    def absorber(self, cultivo: Arbol, cantidad: float) -> None:
        """
        El árbol absorbe el 100% del agua y aumenta su altura.
        """
        cultivo.set_agua(cultivo.get_agua() + cantidad)
        # Asumimos un crecimiento simple por riego
        cultivo._altura += 0.05
        print(f"  - Árbol ID {cultivo.get_id()} absorbió {cantidad:.2f}L (estacional) y creció a {cultivo.get_altura():.2f}m.")