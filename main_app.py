"""
Aplicación principal del sistema Oxxitos
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from dashboard import Dashboard
from ventas.ventas_lista import VentasListaForm
from ventas.reporte_ventas import ReporteVentasDialog


class Application(tk.Tk):
    def __init__(self, user_data=None) -> None:
        super().__init__()
        self.title("Sistema Oxxitos - Principal")
        self.geometry("1100x700")
        self.minsize(520, 320)
        
        # Guardar datos del usuario
        self.user_data = user_data if user_data else {'nombre': 'Usuario', 'usuario': 'usuario'}

        # Configurar estilos para ttk widgets
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Segoe UI", 12))
        self.style.configure("Title.TLabel", font=("Segoe UI", 12, "bold"))
        self.style.configure("TEntry", font=("Segoe UI", 12))
        self.style.configure("TButton", font=("Segoe UI", 12))

        self._create_menu()
        self._create_dashboard()

    def _create_menu(self) -> None:
        menu_font = ("Segoe UI", 12)
        menubar = tk.Menu(self, font=menu_font)

        # Menú Archivo
        ventas_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        ventas_menu.add_command(label="Clientes", command=self._on_open)
        ventas_menu.add_command(label="Cotizaciones", command=self._on_open)
        ventas_menu.add_command(label="Ventas", command=self._on_open_ventas)
        ventas_menu.add_command(label="Devoluciones", command=self._on_open)
        ventas_menu.add_separator()
        ventas_menu.add_command(label="Reportes de ventas", command=self._on_open_reportes_ventas)
        ventas_menu.add_command(label="Metas de ventas", command=self._on_open)

        punto_venta_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        punto_venta_menu.add_command(label="Punto de venta", command=self._on_open)
        punto_venta_menu.add_command(label="Sesiones", command=self._on_open)
        punto_venta_menu.add_command(label="Cajas", command=self._on_open)
        punto_venta_menu.add_command(label="Arqueos", command=self._on_open)
        punto_venta_menu.add_separator()
        punto_venta_menu.add_command(label="Movimientos de caja", command=self._on_open)
        punto_venta_menu.add_command(label="Corte de caja", command=self._on_open)
        punto_venta_menu.add_command(label="Consulta de ventas", command=self._on_open)

        compras_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        compras_menu.add_command(label="Proveedores", command=self._on_open)
        compras_menu.add_command(label="Compras", command=self._on_open)
        compras_menu.add_command(label="Listas de precios", command=self._on_open)
        compras_menu.add_separator()
        compras_menu.add_command(label="Recepciones", command=self._on_open)
        compras_menu.add_command(label="Devoluciones", command=self._on_open)
        compras_menu.add_separator()
        compras_menu.add_command(label="Reportes de compras", command=self._on_open)

        inventario_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        inventario_menu.add_command(label="Productos", command=self._on_open)
        inventario_menu.add_command(label="Categorías", command=self._on_open)
        inventario_menu.add_command(label="Marcas", command=self._on_open)
        inventario_menu.add_command(label="Unidades", command=self._on_open)
        inventario_menu.add_command(label="Ubicaciones", command=self._on_open)
        inventario_menu.add_command(label="Almacenes", command=self._on_open)
        inventario_menu.add_separator()
        inventario_menu.add_command(label="Movimientos de inventario", command=self._on_open)
        inventario_menu.add_command(label="Reporte de inventario", command=self._on_open)
        inventario_menu.add_command(label="Valor del inventario", command=self._on_open)

        facturacion_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        facturacion_menu.add_command(label="Facturas", command=self._on_open)
        facturacion_menu.add_command(label="Notas de crédito", command=self._on_open)
        facturacion_menu.add_command(label="Notas de débito", command=self._on_open)
        facturacion_menu.add_command(label="Arqueos", command=self._on_open)

        cuentas_por_pagar_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        cuentas_por_pagar_menu.add_command(label="Cuentas por pagar", command=self._on_open)
        cuentas_por_pagar_menu.add_command(label="Pagos", command=self._on_open)
        cuentas_por_pagar_menu.add_separator()
        cuentas_por_pagar_menu.add_command(label="Reportes de cuentas por pagar", command=self._on_open)

        cuentas_por_cobrar_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        cuentas_por_cobrar_menu.add_command(label="Cuentas por cobrar", command=self._on_open)
        cuentas_por_cobrar_menu.add_command(label="Cobros", command=self._on_open)
        cuentas_por_cobrar_menu.add_separator()
        cuentas_por_cobrar_menu.add_command(label="Reportes de cuentas por cobrar", command=self._on_open)

        reportes_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        reportes_menu.add_command(label="Reportes 1", command=self._on_open)
        reportes_menu.add_command(label="Reportes 2", command=self._on_open)

        configuracion_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        configuracion_menu.add_command(label="Parametros", command=self._on_open)
        configuracion_menu.add_command(label="Sucursales", command=self._on_open)
        configuracion_menu.add_command(label="Roles", command=self._on_open)
        configuracion_menu.add_command(label="Usuarios", command=self._on_open)
        configuracion_menu.add_command(label="Impuestos", command=self._on_open)

        # Menú Ayuda
        help_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        help_menu.add_command(label="Acerca de", command=self._on_about)

        # Menú del usuario (nombre del usuario activo)
        user_name = self.user_data.get('nombre', 'Usuario')
        user_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        user_menu.add_command(label="Perfil", command=self._on_user_profile)

        # Agregar menús principales (siempre visibles)
        menubar.add_cascade(label="Ventas", menu=ventas_menu)
        menubar.add_cascade(label="Punto de venta", menu=punto_venta_menu)
        menubar.add_cascade(label="Compras", menu=compras_menu)
        menubar.add_cascade(label="Inventario", menu=inventario_menu)
        menubar.add_cascade(label="Facturación", menu=facturacion_menu)
        menubar.add_cascade(label="Cuentas por Pagar", menu=cuentas_por_pagar_menu)
        menubar.add_cascade(label="Cuentas por Cobrar", menu=cuentas_por_cobrar_menu)
        
        # Menús secundarios: agrupar en un submenú "Más" para evitar desbordamiento
        # Esto previene que los menús queden ocultos en ventanas pequeñas
        mas_menu = tk.Menu(menubar, tearoff=0, font=menu_font)
        mas_menu.add_cascade(label="Reportes", menu=reportes_menu)
        mas_menu.add_cascade(label="Configuración", menu=configuracion_menu)
        mas_menu.add_separator()
        mas_menu.add_cascade(label="Ayuda", menu=help_menu)
        
        menubar.add_cascade(label="Más", menu=mas_menu)
        
        # Agregar un espacio antes del menú del usuario usando un menú vacío deshabilitado
        # Los separadores no funcionan en la barra de menú principal
        espacio_menu = tk.Menu(menubar, tearoff=0)
        espacio_menu.add_command(label="", state="disabled")  # Menú vacío deshabilitado
        menubar.add_cascade(label="   ", menu=espacio_menu, state="disabled")  # Espacio no seleccionable
        
        # Agregar menú del usuario al menú principal
        menubar.add_cascade(label=f"Usuario: {user_name}", menu=user_menu)

        self.config(menu=menubar)

    def _create_dashboard(self) -> None:
        """Crear y mostrar el dashboard con las gráficas"""
        # Crear frame de carga
        loading_frame = ttk.Frame(self, padding=50)
        loading_frame.pack(fill=tk.BOTH, expand=True)
        
        # Mensaje de carga
        loading_label = ttk.Label(loading_frame, text="Cargando dashboard...", 
                                font=("Segoe UI", 14), style="Title.TLabel")
        loading_label.pack(pady=20)
        
        # Indicador de progreso animado
        progress_label = ttk.Label(loading_frame, text="⏳", font=("Segoe UI", 20))
        progress_label.pack(pady=10)
        
        # Actualizar la UI para mostrar el mensaje
        self.update_idletasks()
        
        # Crear dashboard en un hilo o directamente (actualizar UI periódicamente)
        dashboard = Dashboard(self)
        
        # Ocultar indicador de carga y mostrar dashboard
        loading_frame.pack_forget()
        
        # Ventas: junio 2025, Compras: abril 2025, Cuentas por pagar: mayo 2025, Cuentas por cobrar: abril 2025
        dashboard.create_charts(sales_year=2025, sales_month=6, purchases_year=2025, purchases_month=4,
                               accounts_payable_year=2025, accounts_payable_month=5,
                               accounts_receivable_year=2025, accounts_receivable_month=4)
        self.dashboard = dashboard

    # Acciones de menú
    def _on_open(self) -> None:
        file_path = filedialog.askopenfilename(title="Abrir archivo", filetypes=[("Archivos de texto", "*.txt"), ("Todos", "*.*")])
        if file_path:
            messagebox.showinfo("Abrir", f"Archivo seleccionado:\n{file_path}")
    
    def _on_open_ventas(self) -> None:
        """Abrir el formulario de lista de ventas"""
        ventas_window = VentasListaForm(self)
    
    def _on_open_reportes_ventas(self) -> None:
        """Abrir el diálogo para generar reporte de ventas"""
        reporte_dialog = ReporteVentasDialog(self)

    def _on_exit(self) -> None:
        self.destroy()

    def _on_about(self) -> None:
        messagebox.showinfo("Acerca de", "Sistema Oxxitos\n© 2025")
    
    def _on_user_profile(self) -> None:
        """Mostrar información del perfil del usuario"""
        user_name = self.user_data.get('nombre', 'Usuario')
        user_usuario = self.user_data.get('usuario', 'usuario')
        user_id = self.user_data.get('id_usuario', 'N/A')
        
        profile_info = f"""Perfil de Usuario

ID: {user_id}
Usuario: {user_usuario}
Nombre: {user_name}"""
        
        messagebox.showinfo("Perfil de Usuario", profile_info)

