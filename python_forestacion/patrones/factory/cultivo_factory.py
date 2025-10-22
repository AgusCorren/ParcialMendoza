"""Módulo que implementa el patrón Factory para la creación de cultivos."""


class CultivoFactory:
    """
    Fábrica encargada de crear instancias de diferentes tipos de cultivos.

    Aplica el patrón Factory Method para desacoplar la creación de objetos
    del código cliente.
    """

    @staticmethod
    def crear_cultivo(tipo: str) -> "Cultivo":
        """
        Crea y retorna una instancia de un cultivo específico.

        Args:
            tipo: El tipo de cultivo a crear.

        Returns:
            Una instancia de una subclase de Cultivo.
        """
        # Importaciones locales para evitar dependencias a nivel de módulo si no son necesarias
        from python_forestacion.entidades.cultivos.lechuga import Lechuga
        from python_forestacion.entidades.cultivos.olivo import Olivo
        from python_forestacion.entidades.cultivos.pino import Pino
        from python_forestacion.entidades.cultivos.zanahoria import Zanahoria

        creadores = {
            "pino": Pino,
            "olivo": Olivo,
            "lechuga": Lechuga,
            "zanahoria": Zanahoria,
        }
        if tipo not in creadores:
            raise ValueError(f"Tipo de cultivo desconocido: {tipo}")
        return creadores[tipo]()