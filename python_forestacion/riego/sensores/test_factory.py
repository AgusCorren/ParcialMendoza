"""Tests para el patrón Factory."""

import unittest

from python_forestacion.entidades.cultivos.lechuga import Lechuga
from python_forestacion.entidades.cultivos.olivo import Olivo
from python_forestacion.entidades.cultivos.pino import Pino
from python_forestacion.entidades.cultivos.zanahoria import Zanahoria
from python_forestacion.patrones.factory.cultivo_factory import CultivoFactory


class TestCultivoFactory(unittest.TestCase):

    def test_crear_cultivos_correctamente(self):
        """Verifica que la fábrica cree los tipos de objeto correctos."""
        pino = CultivoFactory.crear_cultivo("pino")
        self.assertIsInstance(pino, Pino)

        olivo = CultivoFactory.crear_cultivo("olivo")
        self.assertIsInstance(olivo, Olivo)

        lechuga = CultivoFactory.crear_cultivo("lechuga")
        self.assertIsInstance(lechuga, Lechuga)

        zanahoria = CultivoFactory.crear_cultivo("zanahoria")
        self.assertIsInstance(zanahoria, Zanahoria)

    def test_error_en_tipo_desconocido(self):
        """Verifica que se lance un error si el tipo no existe."""
        with self.assertRaises(ValueError):
            CultivoFactory.crear_cultivo("tomate")