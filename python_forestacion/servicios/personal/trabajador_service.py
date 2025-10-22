"""Servicio para la lógica de los trabajadores."""

from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.excepciones.excepciones_negocio import (
    AptoMedicoNoVigenteError,
)


class TrabajadorService:
    """Encapsula la lógica de negocio relacionada con los trabajadores."""

    def ejecutar_tareas(self, trabajador: Trabajador):
        """
        Un trabajador ejecuta sus tareas asignadas, validando su apto médico.
        """
        apto = trabajador.get_apto_medico()
        if not apto or not apto.esta_vigente():
            raise AptoMedicoNoVigenteError(trabajador.nombre_completo)

        print(f"Trabajador '{trabajador.nombre_completo}' ejecutando tareas:")
        for tarea in trabajador.get_tareas():
            print(f"  - Completando: {tarea.get_nombre()}")