"""Módulo que define la entidad Tierra."""

from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from python_forestacion.entidades.terrenos.plantacion import Plantacion


class Tierra:
    """
    Representa un terreno con su padrón catastral, superficie y domicilio.

    Un terreno puede contener una única plantación (finca).
    """

    def __init__(self, id_padron: int, superficie: float, domicilio: str):
        """Inicializa un terreno."""
        if superficie <= 0:
            raise ValueError("La superficie debe ser un número positivo.")
        self._id_padron: int = id_padron
        self._superficie: float = superficie
        self._domicilio: str = domicilio
        self._finca: Optional['Plantacion'] = None

    def get_superficie(self) -> float:
        """Retorna la superficie total del terreno en m²."""
        return self._superficie

    def set_finca(self, finca: 'Plantacion') -> None:
        """Asocia una plantación (finca) a este terreno."""
        self._finca = finca

    def get_finca(self) -> Optional['Plantacion']:
        """Retorna la plantación asociada al terreno."""
        return self._finca