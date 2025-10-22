"""Servicio para la lógica de riego."""

from python_forestacion.constantes import AGUA_MINIMA_RIEGO
from python_forestacion.entidades.terrenos.plantacion import Plantacion


class RiegoService:
    """Encapsula la lógica de negocio para regar una plantación."""

    def regar_plantacion(self, plantacion: Plantacion):
        """
        Riega todos los cultivos de una plantación.

        Cada cultivo absorbe agua según su estrategia.
        """
        print(f"Regando plantación '{plantacion.nombre}'...")
        agua_a_distribuir = min(plantacion.get_agua_disponible(), AGUA_MINIMA_RIEGO)

        for cultivo in plantacion.get_cultivos():
            cultivo.absorber_agua(agua_a_distribuir)
        plantacion.set_agua_disponible(plantacion.get_agua_disponible() - agua_a_distribuir)
        print(f"[OK] Riego finalizado. Agua restante en plantación: {plantacion.get_agua_disponible():.2f}L.")