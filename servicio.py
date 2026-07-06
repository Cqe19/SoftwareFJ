"""Modelos de servicios para Software FJ."""

from abc import ABC, abstractmethod

from excepciones import ServicioInvalidoError


class Servicio(ABC):
    """Clase abstracta que representa un servicio ofrecido."""
    # Define la plantilla común para todos los servicios del negocio.

    def __init__(self, codigo: str, nombre: str, descripcion: str, costo_base: float) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.descripcion_text = descripcion
        self.costo_base = costo_base

    @property
    def codigo(self) -> str:
        """Código único del servicio."""
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ServicioInvalidoError("El código del servicio es obligatorio.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        """Nombre del servicio."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ServicioInvalidoError("El nombre del servicio es obligatorio.")
        self._nombre = valor.strip()

    @property
    def descripcion_text(self) -> str:
        """Descripción del servicio."""
        return self._descripcion_text

    @descripcion_text.setter
    def descripcion_text(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ServicioInvalidoError("La descripción es obligatoria.")
        self._descripcion_text = valor.strip()

    @property
    def costo_base(self) -> float:
        """Costo base del servicio."""
        return self._costo_base

    @costo_base.setter
    def costo_base(self, valor: float) -> None:
        if not isinstance(valor, (int, float)):
            raise ServicioInvalidoError("El costo base debe ser numérico.")
        if valor < 0:
            raise ServicioInvalidoError("El costo base no puede ser negativo.")
        self._costo_base = float(valor)

    def validar(self) -> bool:
        """Valida datos comunes del servicio."""
        if not self.codigo or not self.nombre or not self.descripcion_text:
            raise ServicioInvalidoError("Los datos del servicio son incompletos.")
        if self.costo_base < 0:
            raise ServicioInvalidoError("El costo base no puede ser negativo.")
        return True

    @abstractmethod
    def calcular_costo(self) -> float:
        """Calcula el costo del servicio."""

    @abstractmethod
    def descripcion(self) -> str:
        """Devuelve una descripción textual del servicio."""


class ReservaSala(Servicio):
    """Reserva de sala."""

    def validar(self) -> bool:
        super().validar()
        if self.costo_base < 80:
            raise ServicioInvalidoError("La reserva de sala debe tener un costo base mínimo de 80.")
        return True

    def calcular_costo(self) -> float:
        self.validar()
        return round(self.costo_base * 1.25, 2)

    def descripcion(self) -> str:
        return f"Reserva de sala: {self.nombre}"


class AlquilerEquipo(Servicio):
    """Alquiler de equipo."""

    def validar(self) -> bool:
        super().validar()
        if self.costo_base < 50:
            raise ServicioInvalidoError("El alquiler de equipo debe tener un costo base mínimo de 50.")
        return True

    def calcular_costo(self) -> float:
        self.validar()
        return round(self.costo_base * 1.50, 2)

    def descripcion(self) -> str:
        return f"Alquiler de equipo: {self.nombre}"


class AsesoriaEspecializada(Servicio):
    """Asesoría especializada."""

    def validar(self) -> bool:
        super().validar()
        if self.costo_base < 120:
            raise ServicioInvalidoError("La asesoría especializada debe tener un costo base mínimo de 120.")
        return True

    def calcular_costo(self) -> float:
        self.validar()
        return round(self.costo_base * 2.0 + 50, 2)

    def descripcion(self) -> str:
        return f"Asesoría especializada: {self.nombre}"
