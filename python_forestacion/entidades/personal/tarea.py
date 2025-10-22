"""Módulo que define la entidad Tarea."""

from python_forestacion.constantes import HORAS_MINIMAS_TAREA


class Tarea:
    """Representa una tarea asignada a un trabajador."""

    def __init__(self, nombre: str, horas_requeridas: int):
        """Inicializa una tarea."""
        if horas_requeridas < HORAS_MINIMAS_TAREA:
            raise ValueError(f"Las horas deben ser >= {HORAS_MINIMAS_TAREA}")
        self._nombre: str = nombre
        self._horas_requeridas: int = horas_requeridas

    def get_nombre(self) -> str:
        """Retorna el nombre de la tarea."""
        return self._nombre

    def __repr__(self) -> str:
        return f"Tarea(nombre='{self._nombre}', horas={self._horas_requeridas})"