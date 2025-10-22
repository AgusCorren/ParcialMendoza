"""Servicio para la persistencia de datos."""

import os
import pickle

from python_forestacion.constantes import DIRECTORIO_DATA, EXTENSION_DATA
from python_forestacion.entidades.registro_forestal import RegistroForestal


class PersistenceService:
    """Encapsula la lógica para guardar y cargar datos del sistema."""

    def __init__(self, directorio: str = DIRECTORIO_DATA):
        """Inicializa el servicio de persistencia."""
        self._directorio = directorio
        if not os.path.exists(self._directorio):
            os.makedirs(self._directorio)

    def _get_path(self, nombre_archivo: str) -> str:
        """Construye la ruta completa del archivo."""
        return os.path.join(self._directorio, f"{nombre_archivo}{EXTENSION_DATA}")

    def guardar(self, registro: RegistroForestal):
        """Guarda un objeto RegistroForestal en un archivo binario."""
        ruta = self._get_path(registro.nombre_registro)
        with open(ruta, "wb") as f:
            pickle.dump(registro, f)
        print(f"[OK] Registro guardado en '{ruta}'.")

    def cargar(self, nombre_registro: str) -> RegistroForestal:
        """Carga un objeto RegistroForestal desde un archivo binario."""
        with open(self._get_path(nombre_registro), "rb") as f:
            return pickle.load(f)