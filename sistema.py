"""Lógica de negocio del sistema Software FJ."""

from typing import List, Optional

from cliente import Cliente
from excepciones import (
    ClienteInvalidoError,
    DocumentoDuplicadoError,
    ReservaInvalidaError,
    ReservaNoEncontradaError,
    ServicioInvalidoError,
)
from logger import registrar_error, registrar_evento
from reserva import Reserva
from servicio import AlquilerEquipo, AsesoriaEspecializada, ReservaSala, Servicio


class SistemaSoftwareFJ:
    """Controla clientes, servicios y reservas en memoria."""
    # Esta clase concentra la lógica del negocio y evita que la interfaz la implemente.

    def __init__(self) -> None:
        self.clientes: List[Cliente] = []
        self.servicios: List[Servicio] = []
        self.reservas: List[Reserva] = []

    def registrar_cliente(self, nombre: str, documento: str, telefono: str) -> Cliente:
        """Registra un cliente si cumple las reglas."""
        try:
            cliente = Cliente(nombre, documento, telefono)
            if self.buscar_cliente(documento):
                raise DocumentoDuplicadoError("El documento ya existe.")
        except DocumentoDuplicadoError as exc:
            registrar_error(f"Error al registrar cliente: {exc}")
            raise DocumentoDuplicadoError(f"Documento duplicado: {exc}") from exc
        except ClienteInvalidoError as exc:
            registrar_error(f"Error al registrar cliente: {exc}")
            raise ClienteInvalidoError(f"Cliente inválido: {exc}") from exc
        else:
            self.clientes.append(cliente)
            registrar_evento(f"Cliente registrado: {cliente.nombre}")
            return cliente
        finally:
            registrar_evento("Finaliza intento de registro de cliente")

    def crear_servicio(self, tipo: str, codigo: str, nombre: str, descripcion: str, costo_base: float) -> Servicio:
        """Crea un servicio según el tipo indicado."""
        try:
            if tipo == "ReservaSala":
                servicio = ReservaSala(codigo, nombre, descripcion, costo_base)
            elif tipo == "AlquilerEquipo":
                servicio = AlquilerEquipo(codigo, nombre, descripcion, costo_base)
            elif tipo == "AsesoriaEspecializada":
                servicio = AsesoriaEspecializada(codigo, nombre, descripcion, costo_base)
            else:
                raise ServicioInvalidoError("Tipo de servicio no válido.")
            servicio.validar()
            if self.buscar_servicio(codigo):
                raise ServicioInvalidoError("El código del servicio ya existe.")
        except ServicioInvalidoError as exc:
            registrar_error(f"Error al crear servicio: {exc}")
            raise ServicioInvalidoError(f"Servicio inválido: {exc}") from exc
        except ValueError as exc:
            registrar_error(f"Error al crear servicio: {exc}")
            raise ServicioInvalidoError("Datos de servicio inválidos.") from exc
        else:
            self.servicios.append(servicio)
            registrar_evento(f"Servicio creado: {servicio.nombre}")
            return servicio
        finally:
            registrar_evento("Finaliza intento de creación de servicio")

    def crear_reserva(self, cliente_documento: str, servicio_codigo: str, duracion: int) -> Reserva:
        """Crea una reserva si hay cliente y servicio válidos."""
        try:
            cliente = self.buscar_cliente(cliente_documento)
            servicio = self.buscar_servicio(servicio_codigo)
            if cliente is None:
                raise ClienteInvalidoError("El cliente no existe.")
            if servicio is None:
                raise ServicioInvalidoError("El servicio no existe.")
            reserva = Reserva(cliente, servicio, duracion)
        except ClienteInvalidoError as exc:
            registrar_error(f"Error al crear reserva: {exc}")
            raise ClienteInvalidoError(f"Cliente inválido: {exc}") from exc
        except ServicioInvalidoError as exc:
            registrar_error(f"Error al crear reserva: {exc}")
            raise ServicioInvalidoError(f"Servicio inválido: {exc}") from exc
        except ReservaInvalidaError as exc:
            registrar_error(f"Error al crear reserva: {exc}")
            raise ReservaInvalidaError(f"Reserva inválida: {exc}") from exc
        else:
            self.reservas.append(reserva)
            registrar_evento(f"Reserva creada: {cliente.nombre} - {servicio.nombre}")
            return reserva
        finally:
            registrar_evento("Finaliza intento de creación de reserva")

    def cancelar_reserva(self, reserva_index: int) -> Reserva:
        """Cancela una reserva por índice."""
        try:
            if not 0 <= reserva_index < len(self.reservas):
                raise ReservaNoEncontradaError("La reserva no existe.")
            reserva = self.reservas[reserva_index]
            reserva.cancelar()
        except ReservaNoEncontradaError as exc:
            registrar_error(f"Error al cancelar reserva: {exc}")
            raise ReservaNoEncontradaError(f"Reserva no encontrada: {exc}") from exc
        except ReservaInvalidaError as exc:
            registrar_error(f"Error al cancelar reserva: {exc}")
            raise ReservaInvalidaError(f"Reserva inválida: {exc}") from exc
        else:
            registrar_evento(f"Reserva cancelada: {reserva}")
            return reserva
        finally:
            registrar_evento("Finaliza intento de cancelación de reserva")

    def buscar_cliente(self, documento: str) -> Optional[Cliente]:
        """Busca un cliente por documento."""
        for cliente in self.clientes:
            if cliente.documento == documento:
                return cliente
        return None

    def buscar_servicio(self, codigo: str) -> Optional[Servicio]:
        """Busca un servicio por código."""
        for servicio in self.servicios:
            if servicio.codigo == codigo:
                return servicio
        return None

    def simular_operaciones(self) -> None:
        """Ejecuta al menos 10 operaciones de ejemplo."""
        registrar_evento("Inicio de simulación de operaciones")
        try:
            self.registrar_cliente("Ana García", "1001", "300111")
            self.registrar_cliente("", "1002", "300222")
        except Exception:
            pass

        try:
            self.registrar_cliente("Luis Pérez", "1002", "300222")
        except Exception:
            pass

        try:
            self.crear_servicio("ReservaSala", "RS1", "Sala de reuniones", "Sala equipada", 100)
            self.crear_servicio("AlquilerEquipo", "AE1", "Portátil", "Equipo portátil", 80)
            self.crear_servicio("AsesoriaEspecializada", "AS1", "Consultoría", "Asesoría", 150)
            self.crear_servicio("Invalido", "XX1", "X", "X", 1)
        except Exception:
            pass

        try:
            self.crear_reserva("1001", "RS1", 2)
            self.crear_reserva("9999", "RS1", 1)
            self.crear_reserva("1001", "AE1", 3)
            self.crear_reserva("1001", "AS1", 1)
        except Exception:
            pass

        if self.reservas:
            try:
                self.cancelar_reserva(0)
            except Exception:
                pass

        try:
            if self.reservas:
                self.reservas[0].procesar()
        except Exception:
            pass

        try:
            if self.reservas:
                self.reservas[0].confirmar()
        except Exception:
            pass

        registrar_evento("Fin de simulación de operaciones")

    def estadisticas(self) -> dict:
        """Devuelve un resumen estadístico del sistema."""
        return {
            "clientes": len(self.clientes),
            "servicios": len(self.servicios),
            "reservas": len(self.reservas),
            "confirmadas": sum(1 for r in self.reservas if r.estado == "Confirmada"),
            "canceladas": sum(1 for r in self.reservas if r.estado == "Cancelada"),
            "procesadas": sum(1 for r in self.reservas if r.estado == "Procesada"),
        }
