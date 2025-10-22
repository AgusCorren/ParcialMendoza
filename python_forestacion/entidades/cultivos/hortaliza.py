"""Módulo que define la clase base para los cultivos de tipo Hortaliza."""

from abc import ABC

from python_forestacion.entidades.cultivos.cultivo import Cultivo


class Hortaliza(Cultivo, ABC):
    """
    Clase base para cultivos que son hortalizas.

    Actualmente no añade comportamiento extra, pero sirve para la
    categorización y futura extensibilidad.
    """
    pass