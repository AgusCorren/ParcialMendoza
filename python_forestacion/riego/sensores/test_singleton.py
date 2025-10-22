"""Tests para el patrón Singleton."""

import unittest

from python_forestacion.servicios.cultivos.cultivo_service_registry import (
    CultivoServiceRegistry,
)


class TestSingleton(unittest.TestCase):

    def test_registry_es_singleton(self):
        """Verifica que múltiples llamadas a CultivoServiceRegistry devuelvan la misma instancia."""
        registry1 = CultivoServiceRegistry()
        registry2 = CultivoServiceRegistry()

        self.assertIs(registry1, registry2, "Las instancias del Registry no son las mismas.")