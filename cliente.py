"""Modelo de clientes para Software FJ."""

from abc import ABC, abstractmethod

from excepciones import ClienteInvalidoError


class Persona(ABC):
    """Representa a cualquier persona del sistema."""
    # La clase es abstracta porque no tiene sentido crear una persona genérica.

    def __init__(self, nombre: str, documento: str, telefono: str) -> None:
        self.nombre = nombre
        self.documento = documento
        self.telefono = telefono

    @property
    def nombre(self) -> str:
        """Nombre de la persona."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ClienteInvalidoError("El nombre es obligatorio.")
        self._nombre = valor.strip()

    @property
    def documento(self) -> str:
        """Documento de identificación."""
        return self._documento

    @documento.setter
    def documento(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ClienteInvalidoError("El documento es obligatorio.")
        if not valor.strip().isdigit():
            raise ClienteInvalidoError("El documento debe contener únicamente números.")
        self._documento = valor.strip()

    @property
    def telefono(self) -> str:
        """Teléfono de contacto."""
        return self._telefono

    @telefono.setter
    def telefono(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ClienteInvalidoError("El teléfono es obligatorio.")
        if not valor.strip().isdigit():
            raise ClienteInvalidoError("El teléfono debe contener únicamente números.")
        self._telefono = valor.strip()

    @abstractmethod
    def mostrar_resumen(self) -> str:
        """Debe ser implementado por las clases hijas."""


class Cliente(Persona):
    """Cliente del sistema."""

    def __init__(self, nombre: str, documento: str, telefono: str) -> None:
        super().__init__(nombre, documento, telefono)

    def mostrar_resumen(self) -> str:
        """Devuelve una vista resumida del cliente."""
        return f"{self.nombre} ({self.documento})"

    def __str__(self) -> str:
        return self.mostrar_resumen()
