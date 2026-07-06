"""Modelo de reservas para Software FJ."""

from cliente import Cliente
from excepciones import ReservaInvalidaError
from servicio import Servicio


class Reserva:
    """Representa una reserva del sistema."""
    # Cada reserva une un cliente, un servicio, una duración y un estado.

    def __init__(self, cliente: Cliente, servicio: Servicio, duracion: int) -> None:
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"
        self.costo = round(self.servicio.calcular_costo() * self.duracion, 2)

    @property
    def cliente(self) -> Cliente:
        return self._cliente

    @cliente.setter
    def cliente(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise ReservaInvalidaError("Debe indicar un cliente válido.")
        self._cliente = valor

    @property
    def servicio(self) -> Servicio:
        return self._servicio

    @servicio.setter
    def servicio(self, valor: Servicio) -> None:
        if not isinstance(valor, Servicio):
            raise ReservaInvalidaError("Debe indicar un servicio válido.")
        self._servicio = valor

    @property
    def duracion(self) -> int:
        return self._duracion

    @duracion.setter
    def duracion(self, valor: int) -> None:
        if not isinstance(valor, int) or valor <= 0:
            raise ReservaInvalidaError("La duración debe ser un entero positivo.")
        self._duracion = valor

    @property
    def costo(self) -> float:
        return self._costo

    @costo.setter
    def costo(self, valor: float) -> None:
        if not isinstance(valor, (int, float)):
            raise ReservaInvalidaError("El costo debe ser numérico.")
        self._costo = float(valor)

    @property
    def estado(self) -> str:
        return self._estado

    @estado.setter
    def estado(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ReservaInvalidaError("El estado es obligatorio.")
        self._estado = valor.strip()

    def confirmar(self) -> None:
        """Confirma la reserva."""
        if self.estado == "Cancelada":
            raise ReservaInvalidaError("No se puede confirmar una reserva cancelada.")
        if self.estado == "Confirmada":
            raise ReservaInvalidaError("La reserva ya estaba confirmada.")
        self.estado = "Confirmada"

    def cancelar(self) -> None:
        """Cancela la reserva."""
        if self.estado == "Cancelada":
            raise ReservaInvalidaError("La reserva ya estaba cancelada.")
        self.estado = "Cancelada"

    def procesar(self) -> None:
        """Procesa la reserva."""
        if self.estado == "Cancelada":
            raise ReservaInvalidaError("No se puede procesar una reserva cancelada.")
        self.estado = "Procesada"

    def __str__(self) -> str:
        return f"{self.cliente.nombre} - {self.servicio.nombre} - {self.estado}"
