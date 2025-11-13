"""
Formulario de lista de ventas - Muestra todas las ventas en formato de tabla
"""
import tkinter as tk
from tkinter import ttk, messagebox
from database import get_all_ventas
from ventas.ventas_editar import VentasEditarForm


class VentasListaForm(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("Ventas - Lista")
        self.geometry("1200x600")
        self.minsize(800, 400)
        
        # Configurar estilos
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Segoe UI", 12))
        self.style.configure("Title.TLabel", font=("Segoe UI", 14, "bold"))
        self.style.configure("TButton", font=("Segoe UI", 11))
        
        self._create_widgets()
        self._load_data()
        
        # Centrar ventana
        self._center_window()
    
    def _center_window(self):
        """Centrar la ventana en la pantalla"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def _create_widgets(self):
        """Crear los widgets de la interfaz"""
        # Frame principal
        main_frame = ttk.Frame(self, padding=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        
        # Frame para botones de acción
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Botón crear nueva venta
        crear_btn = ttk.Button(buttons_frame, text="Crear Venta", command=self._crear_venta)
        crear_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Botón refrescar
        refresh_btn = ttk.Button(buttons_frame, text="Refrescar", command=self._load_data)
        refresh_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Frame para búsqueda
        search_frame = ttk.Frame(main_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(search_frame, text="Buscar:", font=("Segoe UI", 11)).pack(side=tk.LEFT, padx=(0, 5))
        
        self.search_var = tk.StringVar()
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, font=("Segoe UI", 11), width=50)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        # Vincular el evento de escritura para búsqueda en tiempo real
        self.search_var.trace('w', lambda *args: self._filter_data())
        
        # Botón limpiar búsqueda
        clear_search_btn = ttk.Button(search_frame, text="Limpiar", command=self._clear_search)
        clear_search_btn.pack(side=tk.LEFT)
        
        # Variable para almacenar datos originales
        self.ventas_data = []
        
        # Frame para el Treeview con scrollbars
        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Crear scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scrollbar = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Crear Treeview
        columns = ("ID", "Fecha", "Cliente", "Subtotal", "Descuento", "Importe", "Estado")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", 
                                 yscrollcommand=v_scrollbar.set,
                                 xscrollcommand=h_scrollbar.set)
        
        # Configurar scrollbars
        v_scrollbar.config(command=self.tree.yview)
        h_scrollbar.config(command=self.tree.xview)
        
        # Configurar columnas
        self.tree.heading("ID", text="ID Venta")
        self.tree.heading("Fecha", text="Fecha")
        self.tree.heading("Cliente", text="Cliente")
        self.tree.heading("Subtotal", text="Subtotal")
        self.tree.heading("Descuento", text="Descuento")
        self.tree.heading("Importe", text="Importe")
        self.tree.heading("Estado", text="Estado")
        
        # Configurar ancho de columnas
        self.tree.column("ID", width=80, anchor=tk.CENTER)
        self.tree.column("Fecha", width=120, anchor=tk.CENTER)
        self.tree.column("Cliente", width=200, anchor=tk.W)
        self.tree.column("Subtotal", width=120, anchor=tk.E)
        self.tree.column("Descuento", width=120, anchor=tk.E)
        self.tree.column("Importe", width=120, anchor=tk.E)
        self.tree.column("Estado", width=120, anchor=tk.CENTER)
        
        # Empaquetar Treeview
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Evento de doble click para editar
        self.tree.bind("<Double-1>", self._on_double_click)
        
        # Frame para información y totales
        info_frame = ttk.Frame(main_frame)
        info_frame.pack(fill=tk.X, pady=(10, 0))
        
        # Label para mostrar total de registros
        self.total_label = ttk.Label(info_frame, text="Total de ventas: 0", font=("Segoe UI", 11))
        self.total_label.pack(side=tk.LEFT)
        
        # Frame para totales
        totals_frame = ttk.Frame(info_frame)
        totals_frame.pack(side=tk.RIGHT)
        
        self.total_subtotal_label = ttk.Label(totals_frame, text="Total Subtotal: $0.00", 
                                             font=("Segoe UI", 11, "bold"))
        self.total_subtotal_label.pack(side=tk.LEFT, padx=(0, 20))
        
        self.total_importe_label = ttk.Label(totals_frame, text="Total Importe: $0.00", 
                                             font=("Segoe UI", 11, "bold"))
        self.total_importe_label.pack(side=tk.LEFT)
    
    def _load_data(self):
        """Cargar datos de ventas desde la base de datos"""
        # Limpiar datos existentes
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Mostrar mensaje de carga
        self.update_idletasks()
        
        # Obtener datos
        ventas = get_all_ventas()
        
        # Guardar datos originales para filtrado
        self.ventas_data = ventas
        
        # Aplicar filtro si hay búsqueda activa
        if self.search_var.get().strip():
            self._filter_data()
        else:
            self._display_ventas(ventas)
    
    def _display_ventas(self, ventas):
        """Mostrar ventas en el Treeview"""
        # Limpiar datos existentes
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not ventas:
            self.total_label.config(text="Total de ventas: 0")
            self.total_subtotal_label.config(text="Total Subtotal: $0.00")
            self.total_importe_label.config(text="Total Importe: $0.00")
            return
        
        # Calcular totales
        total_subtotal = 0
        total_importe = 0
        
        # Insertar datos en el Treeview
        for venta in ventas:
            # Formatear fecha
            fecha_str = str(venta['fecha']) if venta['fecha'] else "N/A"
            
            # Formatear valores monetarios
            subtotal = float(venta['subtotal']) if venta['subtotal'] else 0.0
            descuento = float(venta['descuento']) if venta['descuento'] else 0.0
            importe = float(venta['cm_importe']) if venta['cm_importe'] else 0.0
            
            # Acumular totales
            total_subtotal += subtotal
            total_importe += importe
            
            # Formatear valores para mostrar
            subtotal_str = f"${subtotal:,.2f}"
            descuento_str = f"${descuento:,.2f}"
            importe_str = f"${importe:,.2f}"
            
            # Estado
            estado = str(venta['estado']) if venta['estado'] else "N/A"
            
            # Cliente
            cliente = str(venta['nombre_cliente']) if venta['nombre_cliente'] else "Sin cliente"
            
            # Insertar fila
            self.tree.insert("", tk.END, values=(
                venta['id_venta'],
                fecha_str,
                cliente,
                subtotal_str,
                descuento_str,
                importe_str,
                estado
            ))
        
        # Actualizar labels con totales
        self.total_label.config(text=f"Total de ventas: {len(ventas)}")
        self.total_subtotal_label.config(text=f"Total Subtotal: ${total_subtotal:,.2f}")
        self.total_importe_label.config(text=f"Total Importe: ${total_importe:,.2f}")
    
    def _filter_data(self):
        """Filtrar datos según el texto de búsqueda"""
        search_text = self.search_var.get().strip().lower()
        
        if not search_text:
            # Si no hay búsqueda, mostrar todos los datos
            self._display_ventas(self.ventas_data)
            return
        
        # Filtrar ventas que coincidan con el texto de búsqueda en cualquier campo
        filtered_ventas = []
        
        for venta in self.ventas_data:
            # Buscar en todos los campos
            id_venta_str = str(venta['id_venta']) if venta['id_venta'] else ""
            fecha_str = str(venta['fecha']) if venta['fecha'] else ""
            cliente_str = str(venta['nombre_cliente']) if venta['nombre_cliente'] else "Sin cliente"
            subtotal_str = str(venta['subtotal']) if venta['subtotal'] else ""
            descuento_str = str(venta['descuento']) if venta['descuento'] else ""
            importe_str = str(venta['cm_importe']) if venta['cm_importe'] else ""
            estado_str = str(venta['estado']) if venta['estado'] else ""
            
            # Combinar todos los campos en una cadena para buscar
            searchable_text = f"{id_venta_str} {fecha_str} {cliente_str} {subtotal_str} {descuento_str} {importe_str} {estado_str}".lower()
            
            # Si el texto de búsqueda está contenido en cualquier campo
            if search_text in searchable_text:
                filtered_ventas.append(venta)
        
        # Mostrar ventas filtradas
        self._display_ventas(filtered_ventas)
    
    def _clear_search(self):
        """Limpiar el campo de búsqueda y mostrar todos los datos"""
        self.search_var.set("")
        self._display_ventas(self.ventas_data)
    
    def _crear_venta(self):
        """Abrir formulario para crear una nueva venta"""
        edit_form = VentasEditarForm(self, id_venta=None)
        edit_form.wait_window()
        self._load_data()
    
    def _on_double_click(self, event):
        """Manejar doble click en una fila del treeview para editar"""
        selection = self.tree.selection()
        if not selection:
            return
        
        item = selection[0]
        values = self.tree.item(item, 'values')
        if values and len(values) > 0:
            try:
                id_venta = int(values[0])  # ID es la primera columna
                # Abrir formulario de edición
                edit_form = VentasEditarForm(self, id_venta)
                # Refrescar datos después de cerrar el formulario de edición
                edit_form.wait_window()
                self._load_data()
            except (ValueError, IndexError) as e:
                messagebox.showerror("Error", f"No se pudo obtener el ID de la venta: {str(e)}")

