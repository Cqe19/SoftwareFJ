"""Módulo para registrar eventos y errores en logs.txt."""

from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_PATH = BASE_DIR / "logs.txt"


def registrar_evento(mensaje: str, tipo: str = "INFO") -> None:
    """Agrega una línea al archivo de logs con fecha y tipo."""
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with LOG_PATH.open("a", encoding="utf-8") as archivo:
        archivo.write(f"[{ahora}] [{tipo}] {mensaje}\n")


def registrar_error(mensaje: str) -> None:
    """Registra un error en el archivo de logs."""
    registrar_evento(mensaje, "ERROR")


def leer_logs() -> list[str]:
    """Devuelve el contenido actual del archivo de logs."""
    if not LOG_PATH.exists():
        return []
    with LOG_PATH.open("r", encoding="utf-8") as archivo:
        return [linea.rstrip("\n") for linea in archivo.readlines()]
