"""Tests para la entidad Plantacion y sus servicios."""

import unittest

from python_forestacion.constantes import AGUA_INICIAL_PLANTACION
from python_forestacion.entidades.terrenos.plantacion import Plantacion
from python_forestacion.excepciones.excepciones_negocio import (
    SuperficieInsuficienteError,
)
from python_forestacion.servicios.terrenos.plantacion_service import PlantacionService


class TestPlantacion(unittest.TestCase):

    def setUp(self):
        """Configura una plantación y un servicio para cada prueba."""
        self.plantacion = Plantacion("Finca de Prueba", 10.0, AGUA_INICIAL_PLANTACION)
        self.service = PlantacionService()

    def test_plantar_hasta_llenar_superficie(self):
        """Verifica que se puede plantar hasta llenar la superficie."""
        # Un pino ocupa 2.0 m²
        for _ in range(5):
            self.service.plantar_cultivo(self.plantacion, "pino")
        self.assertAlmostEqual(self.plantacion.get_superficie_disponible(), 0.0)

    def test_error_al_exceder_superficie(self):
        """Verifica que se lanza SuperficieInsuficienteError al exceder el límite."""
        # Plantamos 5 pinos (10 m²), la plantación está llena
        for _ in range(5):
            self.service.plantar_cultivo(self.plantacion, "pino")

        # Intentar plantar uno más debe fallar
        with self.assertRaises(SuperficieInsuficienteError):
            self.service.plantar_cultivo(self.plantacion, "pino")