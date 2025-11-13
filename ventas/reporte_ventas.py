"""
Generador de reportes de ventas en PDF
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, date
import os
import sys
import subprocess
import time
import shutil
from database import get_ventas_by_date_range
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT


class ReporteVentasDialog(tk.Toplevel):
    """Diálogo para seleccionar rango de fechas para el reporte"""
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.title("Generar Reporte de Ventas")
        self.geometry("400x240")
        self.resizable(False, False)
        
        # Configurar estilos
        self.style = ttk.Style()
        self.style.configure("TLabel", font=("Segoe UI", 11))
        self.style.configure("Title.TLabel", font=("Segoe UI", 12, "bold"))
        
        # Variables
        hoy = date.today()
        self.fecha_inicio_var = tk.StringVar(value=hoy.strftime("%Y-%m-%d"))
        self.fecha_fin_var = tk.StringVar(value=hoy.strftime("%Y-%m-%d"))
        
        self._create_widgets()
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
    
    def _create_widgets(self):
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Título
        title = ttk.Label(main_frame, text="Seleccionar Rango de Fechas", style="Title.TLabel")
        title.pack(pady=(0, 20))
        
        # Fecha inicio
        fecha_inicio_frame = ttk.Frame(main_frame)
        fecha_inicio_frame.pack(fill=tk.X, pady=10)
        ttk.Label(fecha_inicio_frame, text="Fecha Inicio:").pack(side=tk.LEFT, padx=(0, 10))
        fecha_inicio_entry = ttk.Entry(fecha_inicio_frame, textvariable=self.fecha_inicio_var, width=15)
        fecha_inicio_entry.pack(side=tk.LEFT)
        ttk.Label(fecha_inicio_frame, text="(YYYY-MM-DD)", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(5, 0))
        
        # Fecha fin
        fecha_fin_frame = ttk.Frame(main_frame)
        fecha_fin_frame.pack(fill=tk.X, pady=10)
        ttk.Label(fecha_fin_frame, text="Fecha Fin:").pack(side=tk.LEFT, padx=(0, 10))
        fecha_fin_entry = ttk.Entry(fecha_fin_frame, textvariable=self.fecha_fin_var, width=15)
        fecha_fin_entry.pack(side=tk.LEFT)
        ttk.Label(fecha_fin_frame, text="(YYYY-MM-DD)", font=("Segoe UI", 9)).pack(side=tk.LEFT, padx=(5, 0))
        
        # Botones
        buttons_frame = ttk.Frame(main_frame)
        buttons_frame.pack(fill=tk.X, pady=(20, 0))
        
        # Usar tk.Button en lugar de ttk.Button para tener más control sobre la altura
        generar_btn = tk.Button(buttons_frame, text="Generar Reporte", command=self._generar_reporte,
                               font=("Segoe UI", 11), height=2, width=18)
        generar_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        cancelar_btn = tk.Button(buttons_frame, text="Cancelar", command=self.destroy,
                                 font=("Segoe UI", 11), height=2, width=15)
        cancelar_btn.pack(side=tk.RIGHT)
    
    def _generar_reporte(self):
        """Validar fechas y generar el reporte"""
        try:
            fecha_inicio_str = self.fecha_inicio_var.get().strip()
            fecha_fin_str = self.fecha_fin_var.get().strip()
            
            if not fecha_inicio_str or not fecha_fin_str:
                messagebox.showerror("Error", "Ambas fechas son requeridas")
                return
            
            fecha_inicio = datetime.strptime(fecha_inicio_str, '%Y-%m-%d').date()
            fecha_fin = datetime.strptime(fecha_fin_str, '%Y-%m-%d').date()
            
            if fecha_inicio > fecha_fin:
                messagebox.showerror("Error", "La fecha de inicio no puede ser mayor a la fecha de fin")
                return
            
            # Generar nombre de archivo con fecha actual y hora
            fecha_actual = datetime.now()
            fecha_hora_str = fecha_actual.strftime("%Y-%m-%d_%H_%M_%S")
            
            # Pedir donde guardar el archivo
            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")],
                title="Guardar Reporte de Ventas",
                initialfile=f"reporte_ventas_{fecha_hora_str}.pdf"
            )
            
            if filename:
                generador = GeneradorReportePDF()
                if generador.generar_reporte(filename, fecha_inicio, fecha_fin):
                    # Abrir el PDF con la aplicación predeterminada del sistema
                    if generador.abrir_pdf(filename):
                        self.destroy()
                    else:
                        # Si no se pudo abrir, mostrar mensaje pero no es crítico
                        messagebox.showwarning("Advertencia", 
                                              f"El reporte se generó correctamente en:\n{filename}\n\n"
                                              "Pero no se pudo abrir automáticamente.")
                        self.destroy()
                else:
                    messagebox.showerror("Error", "No se pudo generar el reporte")
        
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD")
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar reporte: {str(e)}")


class GeneradorReportePDF:
    """Clase para generar reportes de ventas en PDF"""
    
    def generar_reporte(self, filename, fecha_inicio, fecha_fin):
        """
        Generar reporte de ventas en PDF
        
        Args:
            filename: Ruta del archivo PDF a generar
            fecha_inicio: Fecha de inicio (date)
            fecha_fin: Fecha de fin (date)
        
        Returns:
            bool: True si se generó correctamente, False en caso contrario
        """
        try:
            # Obtener datos de ventas
            ventas = get_ventas_by_date_range(fecha_inicio, fecha_fin)
            
            if not ventas:
                return False
            
            # Crear documento PDF
            doc = SimpleDocTemplate(filename, pagesize=A4)
            elements = []
            
            # Estilos
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=18,
                textColor=colors.HexColor('#1a1a1a'),
                spaceAfter=30,
                alignment=TA_CENTER
            )
            
            # Título
            title = Paragraph("Reporte de Ventas", title_style)
            elements.append(title)
            elements.append(Spacer(1, 0.2*inch))
            
            # Información del reporte
            info_style = ParagraphStyle(
                'InfoStyle',
                parent=styles['Normal'],
                fontSize=10,
                alignment=TA_LEFT
            )
            
            info_text = f"<b>Período:</b> {fecha_inicio.strftime('%d/%m/%Y')} - {fecha_fin.strftime('%d/%m/%Y')}<br/>"
            info_text += f"<b>Fecha de generación:</b> {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}<br/>"
            info_text += f"<b>Total de ventas:</b> {len(ventas)}"
            
            info_para = Paragraph(info_text, info_style)
            elements.append(info_para)
            elements.append(Spacer(1, 0.3*inch))
            
            # Calcular totales
            total_subtotal = sum(float(v['subtotal'] or 0) for v in ventas)
            total_descuento = sum(float(v['descuento'] or 0) for v in ventas)
            total_importe = sum(float(v['cm_importe'] or 0) for v in ventas)
            
            # Tabla de ventas
            table_data = [['ID', 'Fecha', 'Cliente', 'Subtotal', 'Descuento', 'Importe', 'Estado']]
            
            for venta in ventas:
                fecha_str = venta['fecha'].strftime('%d/%m/%Y') if venta['fecha'] else 'N/A'
                subtotal = float(venta['subtotal'] or 0)
                descuento = float(venta['descuento'] or 0)
                importe = float(venta['cm_importe'] or 0)
                
                table_data.append([
                    str(venta['id_venta']),
                    fecha_str,
                    venta['nombre_cliente'] or 'Sin cliente',
                    f"${subtotal:,.2f}",
                    f"${descuento:,.2f}",
                    f"${importe:,.2f}",
                    venta['estado'] or 'N/A'
                ])
            
            # Agregar fila de totales
            table_data.append([
                '',
                '',
                '<b>TOTALES</b>',
                f"<b>${total_subtotal:,.2f}</b>",
                f"<b>${total_descuento:,.2f}</b>",
                f"<b>${total_importe:,.2f}</b>",
                ''
            ])
            
            # Crear tabla
            table = Table(table_data, colWidths=[0.5*inch, 0.8*inch, 2*inch, 0.9*inch, 0.9*inch, 0.9*inch, 1*inch])
            
            # Estilo de tabla
            table_style = TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#4472C4')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('ALIGN', (2, 0), (2, -1), 'LEFT'),
                ('ALIGN', (3, 0), (5, -1), 'RIGHT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -2), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
                ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#D9E1F2')),
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
                ('FONTSIZE', (0, -1), (-1, -1), 10),
            ])
            
            # Alternar colores de filas
            for i in range(1, len(table_data) - 1):
                if i % 2 == 0:
                    table_style.add('BACKGROUND', (0, i), (-1, i), colors.white)
                else:
                    table_style.add('BACKGROUND', (0, i), (-1, i), colors.HexColor('#F2F2F2'))
            
            table.setStyle(table_style)
            elements.append(table)
            elements.append(Spacer(1, 0.3*inch))
            
            # Resumen
            summary_style = ParagraphStyle(
                'SummaryStyle',
                parent=styles['Normal'],
                fontSize=11,
                alignment=TA_LEFT,
                spaceAfter=12
            )
            
            summary_text = f"""
            <b>Resumen del Período:</b><br/>
            • Total de Ventas: {len(ventas)}<br/>
            • Subtotal Total: ${total_subtotal:,.2f}<br/>
            • Descuentos Totales: ${total_descuento:,.2f}<br/>
            • Importe Total: ${total_importe:,.2f}
            """
            
            summary_para = Paragraph(summary_text, summary_style)
            elements.append(summary_para)
            
            # Construir PDF
            doc.build(elements)
            return True
            
        except Exception as e:
            print(f"Error al generar PDF: {str(e)}")
            return False
    
    def abrir_pdf(self, filename):
        """
        Abrir el PDF con la aplicación predeterminada del sistema
        
        Args:
            filename: Ruta del archivo PDF
        
        Returns:
            bool: True si se abrió correctamente, False en caso contrario
        """
        try:
            abs_path = os.path.abspath(filename)
            
            if not os.path.exists(abs_path):
                return False
            
            time.sleep(0.5)  # Esperar a que el archivo esté completamente escrito
            
            # Detectar Windows (incluyendo WSL)
            is_windows = (sys.platform == 'win32' or os.name == 'nt' or 
                         (hasattr(os, 'uname') and 'microsoft' in str(os.uname()).lower()))
            
            if is_windows:
                try:
                    os.startfile(abs_path)
                    return True
                except (AttributeError, OSError):
                    # WSL: usar cmd.exe
                    if abs_path.startswith('/mnt/'):
                        win_path = abs_path.replace('/mnt/', '').replace('/', ':', 1).replace('/', '\\')
                    else:
                        win_path = abs_path
                    subprocess.Popen(['cmd.exe', '/c', 'start', '', win_path], shell=False)
                    return True
            elif sys.platform == 'darwin':
                subprocess.call(['open', abs_path])
                return True
            else:
                # Linux
                if shutil.which('xdg-open'):
                    subprocess.call(['xdg-open', abs_path])
                    return True
                return False
                
        except Exception:
            return False

