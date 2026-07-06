"""Interfaz gráfica con Tkinter para Software FJ."""

import tkinter as tk
from tkinter import ttk, messagebox

from logger import leer_logs
from sistema import SistemaSoftwareFJ


class InterfazSoftwareFJ:
    """Controla la interfaz gráfica del sistema."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Software FJ")
        self.root.geometry("1400x900")
        self.root.minsize(1200, 800)
        self.sistema = SistemaSoftwareFJ()

        self._configurar_estilo()
        self._crear_barra_superior()
        self._crear_pestanas()
        self._crear_barra_inferior()
        self._cargar_datos_iniciales()

    def _configurar_estilo(self) -> None:
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background="#f2f6fc")
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), background="#f2f6fc")
        style.configure("TLabel", font=("Segoe UI", 10), background="#f2f6fc")
        style.configure("TButton", font=("Segoe UI", 10, "bold"))
        style.configure("TEntry", padding=4)
        style.configure("Treeview", font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _crear_barra_superior(self) -> None:
        barra = ttk.Frame(self.root, padding=12)
        barra.pack(fill="x")
        ttk.Label(barra, text="Software FJ", style="Header.TLabel").pack(side="left")
        ttk.Label(barra, text="Sistema integral orientado a objetos", font=("Segoe UI", 10, "italic")).pack(side="left", padx=10)
        ttk.Label(barra, text="Autor: Cesar Isaac Quintero Egea", font=("Segoe UI", 9, "bold")).pack(side="right")

    def _crear_pestanas(self) -> None:
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=8)

        self.pestana_clientes = ttk.Frame(self.notebook)
        self.pestana_servicios = ttk.Frame(self.notebook)
        self.pestana_reservas = ttk.Frame(self.notebook)
        self.pestana_registros = ttk.Frame(self.notebook)

        self.notebook.add(self.pestana_clientes, text="Clientes")
        self.notebook.add(self.pestana_servicios, text="Servicios")
        self.notebook.add(self.pestana_reservas, text="Reservas")
        self.notebook.add(self.pestana_registros, text="Registros")

        self._crear_formulario_clientes()
        self._crear_formulario_servicios()
        self._crear_formulario_reservas()
        self._crear_pestana_registros()

    def _crear_formulario_clientes(self) -> None:
        panel = ttk.LabelFrame(self.pestana_clientes, text="Registrar cliente", padding=10)
        panel.pack(fill="x", padx=10, pady=10)

        ttk.Label(panel, text="Nombre").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_nombre = ttk.Entry(panel, width=40)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Documento").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.entry_documento = ttk.Entry(panel, width=40)
        self.entry_documento.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Teléfono").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.entry_telefono = ttk.Entry(panel, width=40)
        self.entry_telefono.grid(row=2, column=1, padx=5, pady=5)

        botones = ttk.Frame(panel)
        botones.grid(row=3, column=0, columnspan=2, sticky="w", pady=10)
        ttk.Button(botones, text="Registrar", command=self.registrar_cliente).pack(side="left", padx=4)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_clientes).pack(side="left", padx=4)
        ttk.Button(botones, text="Actualizar", command=self.actualizar_tablas).pack(side="left", padx=4)

        self.tabla_clientes = ttk.Treeview(self.pestana_clientes, columns=("nombre", "documento", "telefono"), show="headings")
        self.tabla_clientes.heading("nombre", text="Nombre")
        self.tabla_clientes.heading("documento", text="Documento")
        self.tabla_clientes.heading("telefono", text="Teléfono")
        self.tabla_clientes.column("nombre", width=250)
        self.tabla_clientes.column("documento", width=150)
        self.tabla_clientes.column("telefono", width=150)
        self.tabla_clientes.pack(fill="both", expand=True, padx=10, pady=10)

    def _crear_formulario_servicios(self) -> None:
        panel = ttk.LabelFrame(self.pestana_servicios, text="Crear servicio", padding=10)
        panel.pack(fill="x", padx=10, pady=10)

        ttk.Label(panel, text="Tipo").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.combo_tipo = ttk.Combobox(panel, values=["ReservaSala", "AlquilerEquipo", "AsesoriaEspecializada"], state="readonly", width=30)
        self.combo_tipo.grid(row=0, column=1, padx=5, pady=5)
        self.combo_tipo.set("ReservaSala")

        ttk.Label(panel, text="Código").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.entry_codigo = ttk.Entry(panel, width=40)
        self.entry_codigo.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Nombre").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.entry_nombre_servicio = ttk.Entry(panel, width=40)
        self.entry_nombre_servicio.grid(row=2, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Descripción").grid(row=3, column=0, sticky="w", padx=5, pady=5)
        self.entry_descripcion = ttk.Entry(panel, width=40)
        self.entry_descripcion.grid(row=3, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Costo base").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.entry_costo = ttk.Entry(panel, width=40)
        self.entry_costo.grid(row=4, column=1, padx=5, pady=5)

        botones = ttk.Frame(panel)
        botones.grid(row=5, column=0, columnspan=2, sticky="w", pady=10)
        ttk.Button(botones, text="Crear", command=self.crear_servicio).pack(side="left", padx=4)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_servicios).pack(side="left", padx=4)
        ttk.Button(botones, text="Actualizar", command=self.actualizar_tablas).pack(side="left", padx=4)

        self.tabla_servicios = ttk.Treeview(self.pestana_servicios, columns=("codigo", "nombre", "tipo", "costo"), show="headings")
        self.tabla_servicios.heading("codigo", text="Código")
        self.tabla_servicios.heading("nombre", text="Nombre")
        self.tabla_servicios.heading("tipo", text="Tipo")
        self.tabla_servicios.heading("costo", text="Costo")
        self.tabla_servicios.column("codigo", width=120)
        self.tabla_servicios.column("nombre", width=220)
        self.tabla_servicios.column("tipo", width=200)
        self.tabla_servicios.column("costo", width=120)
        self.tabla_servicios.pack(fill="both", expand=True, padx=10, pady=10)

    def _crear_formulario_reservas(self) -> None:
        panel = ttk.LabelFrame(self.pestana_reservas, text="Crear reserva", padding=10)
        panel.pack(fill="x", padx=10, pady=10)

        ttk.Label(panel, text="Documento cliente").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        self.entry_doc_cliente = ttk.Entry(panel, width=40)
        self.entry_doc_cliente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Código servicio").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        self.entry_cod_servicio = ttk.Entry(panel, width=40)
        self.entry_cod_servicio.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(panel, text="Duración").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        self.entry_duracion = ttk.Entry(panel, width=40)
        self.entry_duracion.grid(row=2, column=1, padx=5, pady=5)

        botones = ttk.Frame(panel)
        botones.grid(row=3, column=0, columnspan=2, sticky="w", pady=10)
        ttk.Button(botones, text="Registrar", command=self.crear_reserva).pack(side="left", padx=4)
        ttk.Button(botones, text="Cancelar", command=self.cancelar_reserva).pack(side="left", padx=4)
        ttk.Button(botones, text="Limpiar", command=self.limpiar_reservas).pack(side="left", padx=4)
        ttk.Button(botones, text="Actualizar", command=self.actualizar_tablas).pack(side="left", padx=4)
        ttk.Button(botones, text="Simular operaciones", command=self.simular_operaciones).pack(side="left", padx=4)

        self.tabla_reservas = ttk.Treeview(self.pestana_reservas, columns=("cliente", "servicio", "duracion", "costo", "estado"), show="headings")
        self.tabla_reservas.heading("cliente", text="Cliente")
        self.tabla_reservas.heading("servicio", text="Servicio")
        self.tabla_reservas.heading("duracion", text="Duración")
        self.tabla_reservas.heading("costo", text="Costo")
        self.tabla_reservas.heading("estado", text="Estado")
        self.tabla_reservas.column("cliente", width=220)
        self.tabla_reservas.column("servicio", width=220)
        self.tabla_reservas.column("duracion", width=100)
        self.tabla_reservas.column("costo", width=120)
        self.tabla_reservas.column("estado", width=120)
        self.tabla_reservas.pack(fill="both", expand=True, padx=10, pady=10)

    def _crear_pestana_registros(self) -> None:
        self.texto_logs = tk.Text(self.pestana_registros, height=20, width=140)
        self.texto_logs.pack(fill="both", expand=True, padx=10, pady=10)
        ttk.Button(self.pestana_registros, text="Actualizar registros", command=self.actualizar_registros).pack(padx=10, pady=5)

    def _crear_barra_inferior(self) -> None:
        barra = ttk.Frame(self.root, padding=8)
        barra.pack(fill="x")
        self.label_estadisticas = ttk.Label(barra, text="Estadísticas: cargando...")
        self.label_estadisticas.pack(side="left")

    def _cargar_datos_iniciales(self) -> None:
        self.actualizar_tablas()
        self.actualizar_registros()

    def registrar_cliente(self) -> None:
        try:
            cliente = self.sistema.registrar_cliente(
                self.entry_nombre.get(),
                self.entry_documento.get(),
                self.entry_telefono.get(),
            )
            messagebox.showinfo("Éxito", f"Cliente registrado: {cliente.nombre}")
            self.limpiar_clientes()
            self.actualizar_tablas()
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def crear_servicio(self) -> None:
        try:
            servicio = self.sistema.crear_servicio(
                self.combo_tipo.get(),
                self.entry_codigo.get(),
                self.entry_nombre_servicio.get(),
                self.entry_descripcion.get(),
                float(self.entry_costo.get()),
            )
            messagebox.showinfo("Éxito", f"Servicio creado: {servicio.nombre}")
            self.limpiar_servicios()
            self.actualizar_tablas()
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def crear_reserva(self) -> None:
        try:
            reserva = self.sistema.crear_reserva(
                self.entry_doc_cliente.get(),
                self.entry_cod_servicio.get(),
                int(self.entry_duracion.get()),
            )
            messagebox.showinfo("Éxito", f"Reserva creada: {reserva}")
            self.limpiar_reservas()
            self.actualizar_tablas()
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def cancelar_reserva(self) -> None:
        try:
            seleccion = self.tabla_reservas.selection()
            if not seleccion:
                raise ValueError("Seleccione una reserva de la tabla")
            idx = int(seleccion[0]) - 1
            self.sistema.cancelar_reserva(idx)
            messagebox.showinfo("Éxito", "Reserva cancelada")
            self.actualizar_tablas()
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def simular_operaciones(self) -> None:
        try:
            self.sistema.simular_operaciones()
            self.actualizar_tablas()
            self.actualizar_registros()
            messagebox.showinfo("Éxito", "Operaciones simuladas correctamente")
        except Exception as exc:
            messagebox.showerror("Error", str(exc))

    def actualizar_tablas(self) -> None:
        self._poblar_tabla_clientes()
        self._poblar_tabla_servicios()
        self._poblar_tabla_reservas()
        self._actualizar_estadisticas()

    def _poblar_tabla_clientes(self) -> None:
        for fila in self.tabla_clientes.get_children():
            self.tabla_clientes.delete(fila)
        for cliente in self.sistema.clientes:
            self.tabla_clientes.insert("", "end", values=(cliente.nombre, cliente.documento, cliente.telefono))

    def _poblar_tabla_servicios(self) -> None:
        for fila in self.tabla_servicios.get_children():
            self.tabla_servicios.delete(fila)
        for servicio in self.sistema.servicios:
            tipo = servicio.__class__.__name__
            self.tabla_servicios.insert("", "end", values=(servicio.codigo, servicio.nombre, tipo, servicio.calcular_costo()))

    def _poblar_tabla_reservas(self) -> None:
        for fila in self.tabla_reservas.get_children():
            self.tabla_reservas.delete(fila)
        for idx, reserva in enumerate(self.sistema.reservas):
            self.tabla_reservas.insert("", "end", iid=str(idx + 1), values=(reserva.cliente.nombre, reserva.servicio.nombre, reserva.duracion, reserva.costo, reserva.estado))

    def _actualizar_estadisticas(self) -> None:
        estadisticas = self.sistema.estadisticas()
        self.label_estadisticas.config(text=f"Clientes: {estadisticas['clientes']} | Servicios: {estadisticas['servicios']} | Reservas: {estadisticas['reservas']} | Confirmadas: {estadisticas['confirmadas']} | Canceladas: {estadisticas['canceladas']} | Procesadas: {estadisticas['procesadas']}")

    def actualizar_registros(self) -> None:
        logs = leer_logs()
        self.texto_logs.delete("1.0", tk.END)
        for linea in logs:
            self.texto_logs.insert(tk.END, linea + "\n")

    def limpiar_clientes(self) -> None:
        self.entry_nombre.delete(0, tk.END)
        self.entry_documento.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)

    def limpiar_servicios(self) -> None:
        self.entry_codigo.delete(0, tk.END)
        self.entry_nombre_servicio.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.entry_costo.delete(0, tk.END)
        self.combo_tipo.set("ReservaSala")

    def limpiar_reservas(self) -> None:
        self.entry_doc_cliente.delete(0, tk.END)
        self.entry_cod_servicio.delete(0, tk.END)
        self.entry_duracion.delete(0, tk.END)
