"""Módulo para excepciones personalizadas del dominio."""


class SuperficieInsuficienteError(Exception):
    """Excepción lanzada cuando no hay superficie para plantar."""

    def __init__(self, disponible: float, requerida: float):
        super().__init__(
            f"Superficie insuficiente. Disponible: {disponible:.2f} m², "
            f"Requerida: {requerida:.2f} m²."
        )
        self.disponible = disponible
        self.requerida = requerida


class AptoMedicoNoVigenteError(Exception):
    """Excepción lanzada cuando el apto médico de un trabajador no es válido."""

    def __init__(self, nombre_trabajador: str):
        super().__init__(
            f"El trabajador '{nombre_trabajador}' no tiene un apto médico vigente."
        )
        self.nombre_trabajador = nombre_trabajador