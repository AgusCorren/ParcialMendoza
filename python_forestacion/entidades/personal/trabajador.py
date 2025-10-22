"""Módulo que define la entidad Trabajador."""

from typing import List, Optional

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.tarea import Tarea


class Trabajador:
    """Representa a un trabajador con sus tareas y apto médico."""

    def __init__(self, nombre: str, apellido: str, dni: str):
        """Inicializa un trabajador."""
        self._nombre: str = nombre
        self._apellido: str = apellido
        self._dni: str = dni
        self._tareas: List[Tarea] = []
        self._apto_medico: Optional[AptoMedico] = None

    @property
    def nombre_completo(self) -> str:
        """Retorna el nombre completo del trabajador."""
        return f"{self._nombre} {self._apellido}"

    def asignar_tarea(self, tarea: Tarea) -> None:
        """Asigna una nueva tarea al trabajador."""
        self._tareas.append(tarea)

    def get_tareas(self) -> List[Tarea]:
        """Retorna una copia de la lista de tareas."""
        return self._tareas.copy()

    def set_apto_medico(self, apto: AptoMedico) -> None:
        """Asigna o actualiza el apto médico del trabajador."""
        self._apto_medico = apto

    def get_apto_medico(self) -> Optional[AptoMedico]:
        """Retorna el apto médico del trabajador."""
        return self._apto_medico