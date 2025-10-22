"""Servicio para la lógica de fumigación."""

from python_forestacion.entidades.terrenos.plantacion import Plantacion


class FumigacionService:
    """Encapsula la lógica de negocio para fumigar una plantación."""

    def fumigar(self, plantacion: Plantacion):
        """Simula la fumigación de una plantación."""
        print(f"[OK] Se ha fumigado la plantación '{plantacion.nombre}' con plaguicida de amplio espectro.")