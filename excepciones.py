"""Excepciones personalizadas para el sistema Software FJ."""


class ErrorSoftwareFJ(Exception):
    """Excepción base del proyecto."""


class ClienteInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando un cliente no cumple las reglas de negocio."""


class DocumentoDuplicadoError(ErrorSoftwareFJ):
    """Se lanza cuando el documento ya existe en el sistema."""


class ServicioInvalidoError(ErrorSoftwareFJ):
    """Se lanza cuando un servicio no cumple las reglas de negocio."""


class ReservaInvalidaError(ErrorSoftwareFJ):
    """Se lanza cuando una reserva no puede ejecutarse."""


class ReservaNoEncontradaError(ErrorSoftwareFJ):
    """Se lanza cuando una reserva no existe en la lista."""
