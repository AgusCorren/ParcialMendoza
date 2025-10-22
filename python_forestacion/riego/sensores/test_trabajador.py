"""Tests para la entidad Trabajador y sus servicios."""

import unittest
from datetime import date, timedelta

from python_forestacion.entidades.personal.apto_medico import AptoMedico
from python_forestacion.entidades.personal.trabajador import Trabajador
from python_forestacion.excepciones.excepciones_negocio import (
    AptoMedicoNoVigenteError,
)
from python_forestacion.servicios.personal.trabajador_service import TrabajadorService


class TestTrabajadorService(unittest.TestCase):

    def setUp(self):
        self.service = TrabajadorService()
        self.trabajador = Trabajador("Test", "User", "123")

    def test_ejecutar_tareas_con_apto_vigente(self):
        """Verifica que un trabajador con apto vigente puede ejecutar tareas."""
        self.trabajador.set_apto_medico(AptoMedico(date.today(), es_apto=True))
        # No debería lanzar excepción
        self.service.ejecutar_tareas(self.trabajador)

    def test_error_con_apto_vencido(self):
        """Verifica que se lanza error si el apto médico está vencido."""
        fecha_vencida = date.today() - timedelta(days=400)
        self.trabajador.set_apto_medico(AptoMedico(fecha_vencida, es_apto=True))
        with self.assertRaises(AptoMedicoNoVigenteError):
            self.service.ejecutar_tareas(self.trabajador)