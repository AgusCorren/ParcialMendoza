"""Módulo que define la entidad AptoMedico."""

from datetime import date, timedelta


class AptoMedico:
    """Representa el certificado de aptitud médica de un trabajador."""

    def __init__(self, fecha_emision: date, es_apto: bool):
        """Inicializa el apto médico."""
        self._fecha_emision: date = fecha_emision
        self._es_apto: bool = es_apto

    def esta_vigente(self) -> bool:
        """
        Verifica si el apto médico está vigente (emitido en el último año)
        y si el resultado fue 'apto'.
        """
        hace_un_anio = date.today() - timedelta(days=365)
        return self._es_apto and self._fecha_emision > hace_un_anio