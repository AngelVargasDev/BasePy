"""
Formulario de edición de ventas - Permite modificar los datos de una venta y sus detalles
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database import (get_venta_by_id, get_clientes, update_venta, create_venta, get_ventas_detalle,
                     get_productos, create_venta_detalle, update_venta_detalle, delete_venta_detalle)


class VentasEditarForm(tk.Toplevel):
    def __init__(self, parent, id_venta=None):
        super().__init__(parent)
        self.parent = parent
        self.id_venta = id_venta
        self.is_new = id_venta is None
        
        if self.is_new:
            self.title("Nueva Venta")
        else:
            self.title(f"Editar Venta - ID: {id_venta}")
        
        self.geometry("900x700")
        self.resizable(True, True)
        
        # Configurar estilos
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Segoe UI", 11))
        self.style.configure("Title.TLabel", font=("Segoe UI", 12, "bold"))
        self.style.configure("TButton", font=("Segoe UI", 11))
        
        # Variables para los campos
        self.id_cliente_var = tk.StringVar()
        self.fecha_var = tk.StringVar()
        self.subtotal_var = tk.StringVar()
        self.descuento_var = tk.StringVar()
        self.cm_importe_var = tk.StringVar()
        self.estado_var = tk.StringVar()
        
        # Lista de clientes y productos
        self.clientes_list = []
        self.productos_list = []
        self.productos_dict = {}
        
        self._create_widgets()
        self._load_data()
        
        # Centrar ventana
        self._center_window()
        
        # Hacer modal
        self.transient(parent)
        self.grab_set()
    
    def _center_window(self):
        """Centrar la ventana en la pantalla"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def _create_widgets(self):
        """Crear los widgets del formulario"""
        # Frame principal con paned window para dividir en dos secciones
        main_paned = ttk.PanedWindow(self, orient=tk.VERTICAL)
        main_paned.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # ===== SECCIÓN SUPERIOR: DATOS DE LA VENTA =====
        top_frame = ttk.Frame(main_paned)
        main_paned.add(top_frame, weight=1)
        
        # Título
        if self.is_new:
            title_text = "Nueva Venta"
        else:
            title_text = f"Editar Venta #{self.id_venta}"
        self.title_label = ttk.Label(top_frame, text=title_text, style="Title.TLabel")
        self.title_label.pack(pady=(0, 15))
        
        # Frame para campos
        fields_frame = ttk.Frame(top_frame)
        fields_frame.pack(fill=tk.BOTH, expand=True, padx=20)
        
        # Cliente
        row = 0
        ttk.Label(fields_frame, text="Cliente:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        self.cliente_combo = ttk.Combobox(fields_frame, textvariable=self.id_cliente_var, state="readonly", width=30)
        self.cliente_combo.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        fields_frame.columnconfigure(1, weight=1)
        
        # Fecha
        row += 1
        ttk.Label(fields_frame, text="Fecha:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        fecha_entry = ttk.Entry(fields_frame, textvariable=self.fecha_var, width=30)
        fecha_entry.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        ttk.Label(fields_frame, text="(YYYY-MM-DD)", font=("Segoe UI", 9)).grid(row=row, column=2, sticky=tk.W, pady=8, padx=5)
        
        # Subtotal
        row += 1
        ttk.Label(fields_frame, text="Subtotal:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        self.subtotal_entry = ttk.Entry(fields_frame, textvariable=self.subtotal_var, width=30, state="readonly")
        self.subtotal_entry.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        
        # Descuento
        row += 1
        ttk.Label(fields_frame, text="Descuento:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        self.descuento_entry = ttk.Entry(fields_frame, textvariable=self.descuento_var, width=30, state="readonly")
        self.descuento_entry.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        
        # Importe
        row += 1
        ttk.Label(fields_frame, text="Importe:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        self.importe_entry = ttk.Entry(fields_frame, textvariable=self.cm_importe_var, width=30, state="readonly")
        self.importe_entry.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        
        # Estado
        row += 1
        ttk.Label(fields_frame, text="Estado:").grid(row=row, column=0, sticky=tk.W, pady=8, padx=10)
        self.estado_combo = ttk.Combobox(fields_frame, textvariable=self.estado_var, state="disabled", width=30)
        self.estado_combo['values'] = ('COMPLETADA', 'PENDIENTE', 'CANCELADA', 'PROCESANDO')
        self.estado_combo.grid(row=row, column=1, sticky=tk.EW, pady=8, padx=10)
        
        # ===== SECCIÓN INFERIOR: DETALLES DE VENTA =====
        bottom_frame = ttk.Frame(main_paned)
        main_paned.add(bottom_frame, weight=2)
        
        # Título de detalles
        detalle_title = ttk.Label(bottom_frame, text="Detalles de la Venta", style="Title.TLabel")
        detalle_title.pack(pady=(10, 10))
        
        # Frame para botones de detalles
        detalle_buttons_frame = ttk.Frame(bottom_frame)
        detalle_buttons_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.add_detalle_btn = ttk.Button(detalle_buttons_frame, text="Agregar Detalle", command=self._add_detalle)
        self.add_detalle_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.edit_detalle_btn = ttk.Button(detalle_buttons_frame, text="Editar Detalle", command=self._edit_detalle)
        self.edit_detalle_btn.pack(side=tk.LEFT, padx=(0, 5))
        
        self.delete_detalle_btn = ttk.Button(detalle_buttons_frame, text="Eliminar Detalle", command=self._delete_detalle)
        self.delete_detalle_btn.pack(side=tk.LEFT)
        
        # Deshabilitar botones de detalles si es nueva venta
        if self.is_new:
            self.add_detalle_btn.config(state="disabled")
            self.edit_detalle_btn.config(state="disabled")
            self.delete_detalle_btn.config(state="disabled")
        
        # Frame para Treeview de detalles
        detalle_tree_frame = ttk.Frame(bottom_frame)
        detalle_tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Scrollbars para detalles
        v_scrollbar_detalle = ttk.Scrollbar(detalle_tree_frame, orient=tk.VERTICAL)
        v_scrollbar_detalle.pack(side=tk.RIGHT, fill=tk.Y)
        
        h_scrollbar_detalle = ttk.Scrollbar(detalle_tree_frame, orient=tk.HORIZONTAL)
        h_scrollbar_detalle.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview para detalles
        columns_detalle = ("Producto", "Cantidad", "Precio Unitario", "Descuento", "Importe")
        self.detalle_tree = ttk.Treeview(detalle_tree_frame, columns=columns_detalle, show="headings",
                                         yscrollcommand=v_scrollbar_detalle.set,
                                         xscrollcommand=h_scrollbar_detalle.set)
        
        v_scrollbar_detalle.config(command=self.detalle_tree.yview)
        h_scrollbar_detalle.config(command=self.detalle_tree.xview)
        
        # Configurar columnas de detalles
        self.detalle_tree.heading("Producto", text="Producto")
        self.detalle_tree.heading("Cantidad", text="Cantidad")
        self.detalle_tree.heading("Precio Unitario", text="Precio Unitario")
        self.detalle_tree.heading("Descuento", text="Descuento")
        self.detalle_tree.heading("Importe", text="Importe")
        
        self.detalle_tree.column("Producto", width=200, anchor=tk.W)
        self.detalle_tree.column("Cantidad", width=100, anchor=tk.E)
        self.detalle_tree.column("Precio Unitario", width=120, anchor=tk.E)
        self.detalle_tree.column("Descuento", width=100, anchor=tk.E)
        self.detalle_tree.column("Importe", width=120, anchor=tk.E)
        
        self.detalle_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Frame para botones principales
        buttons_frame = ttk.Frame(self)
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Botón Guardar
        save_btn = ttk.Button(buttons_frame, text="Guardar", command=self._save_data)
        save_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Botón Cancelar
        cancel_btn = ttk.Button(buttons_frame, text="Cancelar", command=self.destroy)
        cancel_btn.pack(side=tk.RIGHT)
    
    def _load_data(self):
        """Cargar datos de la venta y detalles desde la base de datos"""
        # Si es una nueva venta, inicializar campos vacíos
        if self.is_new:
            venta = None
        else:
            venta = get_venta_by_id(self.id_venta)
            
            if not venta:
                messagebox.showerror("Error", f"No se encontró la venta con ID {self.id_venta}")
                self.destroy()
                return
        
        # Cargar clientes
        self.clientes_list = get_clientes()
        cliente_values = []
        cliente_dict = {}
        
        cliente_values.append("Sin cliente")
        cliente_dict["Sin cliente"] = None
        
        for cliente in self.clientes_list:
            nombre_cliente = cliente['nombre']
            cliente_values.append(nombre_cliente)
            cliente_dict[nombre_cliente] = cliente['id_cliente']
        
        self.cliente_combo['values'] = cliente_values
        self.cliente_dict = cliente_dict
        
        # Cargar productos
        self.productos_list = get_productos()
        for producto in self.productos_list:
            self.productos_dict[producto['nombre']] = producto['id_producto']
        
        # Establecer valores en los campos
        if self.is_new:
            # Modo creación: campos vacíos
            self.cliente_combo.set("Sin cliente")
            from datetime import date
            self.fecha_var.set(date.today().strftime("%Y-%m-%d"))
            self.subtotal_var.set("")
            self.descuento_var.set("")
            self.cm_importe_var.set("")
            self.estado_var.set("PENDIENTE")
        else:
            # Modo edición: cargar datos existentes
            if venta['id_cliente']:
                cliente_found = False
                for cliente in self.clientes_list:
                    if cliente['id_cliente'] == venta['id_cliente']:
                        self.cliente_combo.set(cliente['nombre'])
                        cliente_found = True
                        break
                if not cliente_found:
                    self.cliente_combo.set("Sin cliente")
            else:
                self.cliente_combo.set("Sin cliente")
            
            # Fecha
            if venta['fecha']:
                self.fecha_var.set(str(venta['fecha']))
            else:
                self.fecha_var.set("")
            
            # Subtotal
            if venta['subtotal'] is not None:
                self.subtotal_var.set(str(venta['subtotal']))
            else:
                self.subtotal_var.set("")
            
            # Descuento
            if venta['descuento'] is not None:
                self.descuento_var.set(str(venta['descuento']))
            else:
                self.descuento_var.set("")
            
            # Importe
            if venta['cm_importe'] is not None:
                self.cm_importe_var.set(str(venta['cm_importe']))
            else:
                self.cm_importe_var.set("")
            
            # Estado
            if venta['estado']:
                self.estado_var.set(str(venta['estado']).strip())
            else:
                self.estado_var.set("COMPLETADA")
        
        # Cargar detalles (solo si no es nueva venta)
        if not self.is_new:
            self._load_detalles()
    
    def _load_detalles(self):
        """Cargar detalles de venta en el Treeview"""
        # Limpiar treeview
        for item in self.detalle_tree.get_children():
            self.detalle_tree.delete(item)
        
        # Solo cargar detalles si existe id_venta
        if not self.id_venta:
            return
        
        detalles = get_ventas_detalle(self.id_venta)
        
        for detalle in detalles:
            cantidad = float(detalle['cantidad']) if detalle['cantidad'] else 0.0
            precio = float(detalle['precio_unitario']) if detalle['precio_unitario'] else 0.0
            descuento = float(detalle['descuento']) if detalle['descuento'] else 0.0
            importe = float(detalle['dc_importe']) if detalle['dc_importe'] else 0.0
            
            self.detalle_tree.insert("", tk.END, values=(
                detalle['nombre_producto'],
                f"{cantidad:.4f}",
                f"${precio:.2f}",
                f"${descuento:.2f}",
                f"${importe:.2f}"
            ), tags=(str(detalle['id_detalle']),))
    
    def _refresh_venta_totales(self):
        """Refrescar los totales de la venta (subtotal, descuento, cm_importe) desde la BD"""
        # Solo refrescar si la venta ya existe (no es nueva)
        if self.is_new or not self.id_venta:
            return
        
        # Obtener los datos actualizados de la venta desde la BD
        venta = get_venta_by_id(self.id_venta)
        
        if venta:
            # Actualizar subtotal
            if venta['subtotal'] is not None:
                self.subtotal_var.set(str(venta['subtotal']))
            else:
                self.subtotal_var.set("0.00")
            
            # Actualizar descuento
            if venta['descuento'] is not None:
                self.descuento_var.set(str(venta['descuento']))
            else:
                self.descuento_var.set("0.00")
            
            # Actualizar importe
            if venta['cm_importe'] is not None:
                self.cm_importe_var.set(str(venta['cm_importe']))
            else:
                self.cm_importe_var.set("0.00")
    
    def _add_detalle(self):
        """Abrir formulario para agregar un nuevo detalle"""
        # Si es nueva venta, debe guardarse primero
        if self.is_new:
            messagebox.showwarning("Advertencia", "Debe guardar la venta primero antes de agregar detalles")
            return
        
        form = DetalleForm(self, self.id_venta, self.productos_list, self.productos_dict)
        form.wait_window()
        self._load_detalles()
        # Refrescar los totales calculados por el trigger
        self._refresh_venta_totales()
    
    def _edit_detalle(self):
        """Editar el detalle seleccionado"""
        selection = self.detalle_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un detalle para editar")
            return
        
        item = selection[0]
        tags = self.detalle_tree.item(item, 'tags')
        if not tags:
            messagebox.showerror("Error", "No se pudo obtener el ID del detalle")
            return
        
        id_detalle = int(tags[0])
        values = self.detalle_tree.item(item, 'values')
        
        form = DetalleForm(self, self.id_venta, self.productos_list, self.productos_dict, 
                          id_detalle=id_detalle, valores_iniciales=values)
        form.wait_window()
        self._load_detalles()
        # Refrescar los totales calculados por el trigger
        self._refresh_venta_totales()
    
    def _delete_detalle(self):
        """Eliminar el detalle seleccionado"""
        selection = self.detalle_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un detalle para eliminar")
            return
        
        item = selection[0]
        tags = self.detalle_tree.item(item, 'tags')
        if not tags:
            messagebox.showerror("Error", "No se pudo obtener el ID del detalle")
            return
        
        id_detalle = int(tags[0])
        
        if messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este detalle?"):
            if delete_venta_detalle(id_detalle):
                messagebox.showinfo("Éxito", "Detalle eliminado correctamente")
                self._load_detalles()
                # Refrescar los totales calculados por el trigger
                self._refresh_venta_totales()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el detalle")
    
    def _save_data(self):
        """Guardar los cambios en la base de datos"""
        try:
            # Validar fecha
            fecha = None
            if self.fecha_var.get().strip():
                try:
                    fecha = datetime.strptime(self.fecha_var.get().strip(), '%Y-%m-%d').date()
                except ValueError:
                    messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD")
                    return
            
            # Obtener id_cliente
            id_cliente = None
            cliente_selected = self.cliente_combo.get()
            if cliente_selected and cliente_selected != "Sin cliente":
                id_cliente = self.cliente_dict.get(cliente_selected)
            
            # Crear o actualizar según el modo
            if self.is_new:
                # Crear nueva venta - solo cliente y fecha (los demás campos se calculan automáticamente)
                nuevo_id_venta = create_venta(
                    id_cliente=id_cliente,
                    fecha=fecha,
                    subtotal=None,  # Se calculará automáticamente
                    descuento=None,  # Se calculará automáticamente
                    cm_importe=None,  # Se calculará automáticamente
                    estado='PENDIENTE'  # Estado por defecto para nueva venta
                )
                
                if nuevo_id_venta:
                    messagebox.showinfo("Éxito", f"Venta creada correctamente (ID: {nuevo_id_venta})")
                    # Actualizar el id_venta y cambiar a modo edición
                    self.id_venta = nuevo_id_venta
                    self.is_new = False
                    self.title(f"Editar Venta - ID: {self.id_venta}")
                    # Actualizar el título en el widget
                    if hasattr(self, 'title_label'):
                        self.title_label.config(text=f"Editar Venta #{self.id_venta}")
                    # Habilitar botones de detalles
                    if hasattr(self, 'add_detalle_btn'):
                        self.add_detalle_btn.config(state="normal")
                        self.edit_detalle_btn.config(state="normal")
                        self.delete_detalle_btn.config(state="normal")
                    # Recargar datos para mostrar valores calculados
                    self._load_data()
                    # Refrescar la lista en la ventana padre si existe
                    if hasattr(self.parent, '_load_data'):
                        self.parent._load_data()
                else:
                    messagebox.showerror("Error", "No se pudo crear la venta")
            else:
                # Actualizar venta existente - solo cliente y fecha
                success = update_venta(
                    id_venta=self.id_venta,
                    id_cliente=id_cliente,
                    fecha=fecha,
                    subtotal=None,  # No actualizar
                    descuento=None,  # No actualizar
                    cm_importe=None,  # No actualizar
                    estado=None  # No actualizar
                )
                
                if success:
                    messagebox.showinfo("Éxito", "Venta actualizada correctamente")
                    self.destroy()
                    # Refrescar la lista en la ventana padre si existe
                    if hasattr(self.parent, '_load_data'):
                        self.parent._load_data()
                else:
                    messagebox.showerror("Error", "No se pudo actualizar la venta")
        
        except ValueError as e:
            messagebox.showerror("Error", f"Valor numérico inválido: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")


class DetalleForm(tk.Toplevel):
    """Formulario para agregar/editar un detalle de venta"""
    def __init__(self, parent, id_venta, productos_list, productos_dict, id_detalle=None, valores_iniciales=None):
        super().__init__(parent)
        self.parent = parent
        self.id_venta = id_venta
        self.id_detalle = id_detalle
        self.productos_list = productos_list
        self.productos_dict = productos_dict
        
        self.title("Editar Detalle" if id_detalle else "Agregar Detalle")
        self.geometry("400x300")
        self.resizable(False, False)
        
        # Variables
        self.producto_var = tk.StringVar()
        self.cantidad_var = tk.StringVar()
        self.precio_var = tk.StringVar()
        self.descuento_var = tk.StringVar()
        self.importe_var = tk.StringVar()
        
        self._create_widgets(valores_iniciales)
        self._center_window()
        self.transient(parent)
        self.grab_set()
    
    def _center_window(self):
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
    
    def _create_widgets(self, valores_iniciales):
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        row = 0
        # Producto
        ttk.Label(main_frame, text="Producto:").grid(row=row, column=0, sticky=tk.W, pady=10, padx=10)
        producto_combo = ttk.Combobox(main_frame, textvariable=self.producto_var, state="readonly", width=30)
        producto_values = [p['nombre'] for p in self.productos_list]
        producto_combo['values'] = producto_values
        producto_combo.grid(row=row, column=1, sticky=tk.EW, pady=10, padx=10)
        main_frame.columnconfigure(1, weight=1)
        
        # Cantidad
        row += 1
        ttk.Label(main_frame, text="Cantidad:").grid(row=row, column=0, sticky=tk.W, pady=10, padx=10)
        ttk.Entry(main_frame, textvariable=self.cantidad_var, width=30).grid(row=row, column=1, sticky=tk.EW, pady=10, padx=10)
        
        # Precio Unitario
        row += 1
        ttk.Label(main_frame, text="Precio Unitario:").grid(row=row, column=0, sticky=tk.W, pady=10, padx=10)
        precio_entry = ttk.Entry(main_frame, textvariable=self.precio_var, width=30)
        precio_entry.grid(row=row, column=1, sticky=tk.EW, pady=10, padx=10)
        precio_entry.bind("<KeyRelease>", self._calcular_importe)
        
        # Descuento
        row += 1
        ttk.Label(main_frame, text="Descuento:").grid(row=row, column=0, sticky=tk.W, pady=10, padx=10)
        descuento_entry = ttk.Entry(main_frame, textvariable=self.descuento_var, width=30)
        descuento_entry.grid(row=row, column=1, sticky=tk.EW, pady=10, padx=10)
        descuento_entry.bind("<KeyRelease>", self._calcular_importe)
        
        # Importe
        row += 1
        ttk.Label(main_frame, text="Importe:").grid(row=row, column=0, sticky=tk.W, pady=10, padx=10)
        ttk.Entry(main_frame, textvariable=self.importe_var, width=30, state="readonly").grid(row=row, column=1, sticky=tk.EW, pady=10, padx=10)
        
        # Cargar valores iniciales si existe
        if valores_iniciales:
            self.producto_var.set(valores_iniciales[0])
            self.cantidad_var.set(valores_iniciales[1].replace(',', ''))
            self.precio_var.set(valores_iniciales[2].replace('$', '').replace(',', ''))
            self.descuento_var.set(valores_iniciales[3].replace('$', '').replace(',', ''))
            self.importe_var.set(valores_iniciales[4].replace('$', '').replace(',', ''))
        
        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.grid(row=row+1, column=0, columnspan=2, pady=(20, 0))
        
        ttk.Button(buttons_frame, text="Guardar", command=self._save).pack(side=tk.RIGHT, padx=(10, 0))
        ttk.Button(buttons_frame, text="Cancelar", command=self.destroy).pack(side=tk.RIGHT)
    
    def _calcular_importe(self, event=None):
        """Calcular el importe automáticamente"""
        try:
            cantidad = float(self.cantidad_var.get() or 0)
            precio = float(self.precio_var.get() or 0)
            descuento = float(self.descuento_var.get() or 0)
            importe = (cantidad * precio) - descuento
            self.importe_var.set(f"{importe:.2f}")
        except ValueError:
            self.importe_var.set("0.00")
    
    def _save(self):
        """Guardar el detalle"""
        try:
            producto_nombre = self.producto_var.get()
            if not producto_nombre:
                messagebox.showerror("Error", "Seleccione un producto")
                return
            
            id_producto = self.productos_dict.get(producto_nombre)
            if not id_producto:
                messagebox.showerror("Error", "Producto inválido")
                return
            
            cantidad = float(self.cantidad_var.get() or 0)
            precio_unitario = float(self.precio_var.get() or 0)
            descuento = float(self.descuento_var.get() or 0)
            dc_importe = float(self.importe_var.get() or 0)
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            
            if precio_unitario < 0:
                messagebox.showerror("Error", "El precio no puede ser negativo")
                return
            
            if self.id_detalle:
                # Actualizar
                success = update_venta_detalle(
                    self.id_detalle,
                    id_producto=id_producto,
                    cantidad=cantidad,
                    precio_unitario=precio_unitario,
                    descuento=descuento,
                    dc_importe=dc_importe
                )
                if success:
                    messagebox.showinfo("Éxito", "Detalle actualizado correctamente")
                    self.destroy()
                else:
                    messagebox.showerror("Error", "No se pudo actualizar el detalle")
            else:
                # Crear nuevo
                id_detalle = create_venta_detalle(
                    self.id_venta,
                    id_producto,
                    cantidad,
                    precio_unitario,
                    descuento,
                    dc_importe
                )
                if id_detalle:
                    messagebox.showinfo("Éxito", "Detalle agregado correctamente")
                    self.destroy()
                else:
                    messagebox.showerror("Error", "No se pudo crear el detalle")
        
        except ValueError:
            messagebox.showerror("Error", "Valores numéricos inválidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar: {str(e)}")
