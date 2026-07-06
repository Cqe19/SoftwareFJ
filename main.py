"""Punto de entrada principal del sistema Software FJ."""

import tkinter as tk

from interfaz import InterfazSoftwareFJ


def main() -> None:
    """Inicia la aplicación."""
    root = tk.Tk()
    InterfazSoftwareFJ(root)
    root.mainloop()


if __name__ == "__main__":
    main()
