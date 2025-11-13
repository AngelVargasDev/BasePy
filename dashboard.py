"""
Módulo para crear y gestionar las gráficas del dashboard
"""
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
from datetime import datetime
import calendar
from database import get_monthly_sales, get_monthly_purchases, get_accounts_payable_by_date, get_accounts_receivable_by_date
import tkinter as tk
from tkinter import ttk


class Dashboard:
    def __init__(self, parent_frame):
        """
        Inicializar el dashboard
        
        Args:
            parent_frame: Frame de tkinter donde se mostrará el dashboard
        """
        self.parent_frame = parent_frame
        self.chart_canvas = None
    
    def create_charts(self, sales_year=2025, sales_month=6, purchases_year=2025, purchases_month=4, 
                     accounts_payable_year=2025, accounts_payable_month=5,
                     accounts_receivable_year=2025, accounts_receivable_month=4):
        """
        Crear gráficas de barras de ventas, compras, cuentas por pagar y cuentas por cobrar
        
        Args:
            sales_year: Año para ventas (default: 2025)
            sales_month: Mes para ventas (default: 6 = junio)
            purchases_year: Año para compras (default: 2025)
            purchases_month: Mes para compras (default: 4 = abril)
            accounts_payable_year: Año para cuentas por pagar (default: 2025)
            accounts_payable_month: Mes para cuentas por pagar (default: 5 = mayo)
            accounts_receivable_year: Año para cuentas por cobrar (default: 2025)
            accounts_receivable_month: Mes para cuentas por cobrar (default: 4 = abril)
        """
        container = ttk.Frame(self.parent_frame, padding=16)
        container.pack(fill=tk.BOTH, expand=True)
        
        # Título principal
        title = ttk.Label(container, text="Dashboard - Ventas, Compras y Cuentas", style="Title.TLabel")
        title.pack(pady=(0, 10))
        
        # Frame para las gráficas
        charts_frame = ttk.Frame(container)
        charts_frame.pack(fill=tk.BOTH, expand=True)
        
        # Mostrar mensaje de carga mientras se obtienen los datos
        loading_label = ttk.Label(charts_frame, text="Obteniendo datos de la base de datos...", 
                                  font=("Segoe UI", 12))
        loading_label.pack(pady=50)
        self.parent_frame.update_idletasks()
        
        # Obtener datos - diferentes meses para cada gráfica
        loading_label.config(text="Obteniendo datos de ventas...")
        self.parent_frame.update_idletasks()
        sales_data = get_monthly_sales(year=sales_year, month=sales_month)
        
        loading_label.config(text="Obteniendo datos de compras...")
        self.parent_frame.update_idletasks()
        purchases_data = get_monthly_purchases(year=purchases_year, month=purchases_month)
        
        loading_label.config(text="Obteniendo datos de cuentas por pagar...")
        self.parent_frame.update_idletasks()
        accounts_payable_data = get_accounts_payable_by_date(year=accounts_payable_year, month=accounts_payable_month)
        
        loading_label.config(text="Obteniendo datos de cuentas por cobrar...")
        self.parent_frame.update_idletasks()
        accounts_receivable_data = get_accounts_receivable_by_date(year=accounts_receivable_year, month=accounts_receivable_month)
        
        # Mostrar mensaje de generación de gráficas
        loading_label.config(text="Generando gráficas...")
        self.parent_frame.update_idletasks()
        
        # Debug: imprimir información sobre los datos obtenidos
        print(f"Ventas obtenidas (mes {sales_month}): {len(sales_data)} registros")
        print(f"Compras obtenidas (mes {purchases_month}): {len(purchases_data)} registros")
        print(f"Cuentas por pagar obtenidas (mes {accounts_payable_month}): {len(accounts_payable_data)} registros")
        print(f"Cuentas por cobrar obtenidas (mes {accounts_receivable_month}): {len(accounts_receivable_data)} registros")
        
        # Crear figura de matplotlib con 4 subplots: 2 arriba, 2 abajo
        fig = Figure(figsize=(14, 10), dpi=100)
        
        # Gráfica de compras (izquierda arriba) - Abril
        ax_purchases = fig.add_subplot(221)
        self._plot_chart(ax_purchases, purchases_data, "Compras", "steelblue", purchases_year, purchases_month)
        
        # Gráfica de ventas (derecha arriba) - Junio
        ax_sales = fig.add_subplot(222)
        self._plot_chart(ax_sales, sales_data, "Ventas", "forestgreen", sales_year, sales_month)
        
        # Gráfica de cuentas por pagar (izquierda abajo) - Mayo
        ax_accounts_payable = fig.add_subplot(223)
        self._plot_accounts_chart(ax_accounts_payable, accounts_payable_data, accounts_payable_year, accounts_payable_month)
        
        # Gráfica de cuentas por cobrar (derecha abajo) - Abril
        ax_accounts_receivable = fig.add_subplot(224)
        self._plot_accounts_receivable_chart(ax_accounts_receivable, accounts_receivable_data, accounts_receivable_year, accounts_receivable_month)
        
        # Ajustar espacio entre subplots
        fig.tight_layout(pad=3.0)
        
        # Integrar matplotlib con tkinter
        canvas = FigureCanvasTkAgg(fig, charts_frame)
        canvas.draw()
        
        # Ocultar mensaje de carga y mostrar gráficas
        loading_label.pack_forget()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Guardar referencia al canvas
        self.chart_canvas = canvas
    
    def _plot_chart(self, ax, data, title_prefix, color, year, month) -> None:
        """
        Crear una gráfica de barras en el axes dado
        
        Args:
            ax: Axes de matplotlib donde dibujar
            data: Lista de diccionarios con datos (dia, total_dia)
            title_prefix: Prefijo para el título (ej: "Ventas", "Compras")
            color: Color de las barras
            year: Año para el título
            month: Mes para el título
        """
        if data:
            # Preparar datos para la gráfica
            # Extraer el día del mes desde la fecha
            days = []
            totals = []
            for row in data:
                dia = row['dia']
                day_value = None
                
                # Intentar diferentes formatos de fecha
                if hasattr(dia, 'day'):
                    # Si es un objeto date o datetime, extraer el día
                    day_value = dia.day
                elif isinstance(dia, str):
                    # Si es string, intentar parsear
                    try:
                        fecha_obj = datetime.strptime(dia, '%Y-%m-%d').date()
                        day_value = fecha_obj.day
                    except ValueError:
                        try:
                            fecha_obj = datetime.strptime(dia, '%Y-%m-%d %H:%M:%S').date()
                            day_value = fecha_obj.day
                        except ValueError:
                            print(f"Error parseando fecha: {dia}")
                            continue
                elif isinstance(dia, int):
                    # Si ya es un número, usarlo directamente
                    day_value = dia
                else:
                    print(f"Formato de fecha no reconocido: {type(dia)} - {dia}")
                    continue
                
                if day_value is not None:
                    days.append(day_value)
                    totals.append(float(row['total_dia']))
            
            # Asegurar que days sean enteros
            if days:
                days = [int(d) for d in days]
                
                # Crear gráfica de barras
                bars = ax.bar(days, totals, color=color, edgecolor='navy', alpha=0.7)
                
                # Añadir valores en las barras (solo si hay espacio)
                for bar, total in zip(bars, totals):
                    height = bar.get_height()
                    if height > 0:
                        ax.text(bar.get_x() + bar.get_width()/2., height,
                               f'${total:,.0f}',
                               ha='center', va='bottom', fontsize=8)
                
                # Configurar etiquetas y título
                ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
                ax.set_ylabel('Total ($)', fontsize=10, fontweight='bold')
                
                # Configurar eje X para mostrar solo valores enteros
                ax.set_xticks(days)  # Usar los días exactos como ticks
                ax.set_xticklabels(days)  # Etiquetas como enteros
                
                # Obtener nombre del mes
                month_name = calendar.month_name[month]
                ax.set_title(f'{title_prefix} - {month_name} {year}', 
                            fontsize=11, fontweight='bold', pad=10)
                
                # Configurar grid
                ax.grid(True, alpha=0.3, linestyle='--', axis='y')  # Solo grid horizontal
                ax.set_axisbelow(True)
                
                # Formatear eje Y con formato de moneda
                ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
            else:
                ax.text(0.5, 0.5, f'No hay datos de {title_prefix.lower()} para este mes', 
                       ha='center', va='center', fontsize=12,
                       transform=ax.transAxes)
                month_name = calendar.month_name[month]
                ax.set_title(f'{title_prefix} - {month_name} {year}', 
                            fontsize=11, fontweight='bold', pad=10)
        else:
            # Mostrar mensaje si no hay datos
            ax.text(0.5, 0.5, f'No hay datos de {title_prefix.lower()} para este mes', 
                   ha='center', va='center', fontsize=12,
                   transform=ax.transAxes)
            ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
            ax.set_ylabel('Total ($)', fontsize=10, fontweight='bold')
            month_name = calendar.month_name[month]
            ax.set_title(f'{title_prefix} - {month_name} {year}', 
                        fontsize=11, fontweight='bold', pad=10)
    
    def _plot_accounts_chart(self, ax, data, year, month) -> None:
        """
        Crear una gráfica de barras apiladas para cuentas por pagar (monto vs saldo)
        Cada barra muestra el monto total con dos colores: saldo pendiente y monto pagado
        
        Args:
            ax: Axes de matplotlib donde dibujar
            data: Lista de diccionarios con datos (dia, monto_total, saldo_total)
            year: Año para el título
            month: Mes para el título
        """
        if data:
            # Preparar datos para la gráfica
            days = []
            montos = []
            saldos = []
            
            for row in data:
                dia = row['dia']
                day_value = None
                
                # Intentar diferentes formatos de fecha
                if hasattr(dia, 'day'):
                    day_value = dia.day
                elif isinstance(dia, str):
                    try:
                        fecha_obj = datetime.strptime(dia, '%Y-%m-%d').date()
                        day_value = fecha_obj.day
                    except ValueError:
                        try:
                            fecha_obj = datetime.strptime(dia, '%Y-%m-%d %H:%M:%S').date()
                            day_value = fecha_obj.day
                        except ValueError:
                            print(f"Error parseando fecha: {dia}")
                            continue
                elif isinstance(dia, int):
                    day_value = dia
                else:
                    print(f"Formato de fecha no reconocido: {type(dia)} - {dia}")
                    continue
                
                if day_value is not None:
                    days.append(day_value)
                    montos.append(float(row['monto_total']))
                    saldos.append(float(row['saldo_total']))
            
            # Asegurar que days sean enteros
            if days:
                days = [int(d) for d in days]
                
                # Calcular montos pagados (monto - saldo)
                pagados = [monto - saldo for monto, saldo in zip(montos, saldos)]
                
                # Crear gráfica de barras apiladas
                x = range(len(days))
                width = 0.6
                
                # Primero dibujar la parte pagada (abajo)
                bars_pagados = ax.bar(x, pagados, width, 
                                     label='Pagado', color='lightgreen', edgecolor='darkgreen', 
                                     alpha=0.7, linewidth=1)
                # Luego dibujar el saldo pendiente encima
                bars_saldos = ax.bar(x, saldos, width, bottom=pagados,
                                   label='Saldo Pendiente', color='coral', edgecolor='darkred', 
                                   alpha=0.7, linewidth=1)
                
                # Configurar etiquetas y título
                ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
                ax.set_ylabel('Monto ($)', fontsize=10, fontweight='bold')
                
                # Configurar eje X para mostrar los días
                ax.set_xticks(x)
                ax.set_xticklabels(days)
                
                # Obtener nombre del mes
                month_name = calendar.month_name[month]
                ax.set_title(f'Cuentas por Pagar - {month_name} {year} (Monto vs Saldo)', 
                            fontsize=11, fontweight='bold', pad=10)
                
                # Agregar leyenda
                ax.legend()
                
                # Configurar grid
                ax.grid(True, alpha=0.3, linestyle='--', axis='y')
                ax.set_axisbelow(True)
                
                # Formatear eje Y con formato de moneda
                ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
            else:
                ax.text(0.5, 0.5, 'No hay datos de cuentas por pagar para este mes', 
                       ha='center', va='center', fontsize=12,
                       transform=ax.transAxes)
                month_name = calendar.month_name[month]
                ax.set_title(f'Cuentas por Pagar - {month_name} {year}', 
                            fontsize=11, fontweight='bold', pad=10)
        else:
            # Mostrar mensaje si no hay datos
            ax.text(0.5, 0.5, 'No hay datos de cuentas por pagar para este mes', 
                   ha='center', va='center', fontsize=12,
                   transform=ax.transAxes)
            ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
            ax.set_ylabel('Monto ($)', fontsize=10, fontweight='bold')
            month_name = calendar.month_name[month]
            ax.set_title(f'Cuentas por Pagar - {month_name} {year}', 
                        fontsize=11, fontweight='bold', pad=10)
    
    def _plot_accounts_receivable_chart(self, ax, data, year, month) -> None:
        """
        Crear una gráfica de barras apiladas para cuentas por cobrar (monto vs saldo)
        Cada barra muestra el monto total con dos colores: saldo pendiente y monto cobrado
        
        Args:
            ax: Axes de matplotlib donde dibujar
            data: Lista de diccionarios con datos (dia, monto_total, saldo_total)
            year: Año para el título
            month: Mes para el título
        """
        if data:
            # Preparar datos para la gráfica
            days = []
            montos = []
            saldos = []
            
            for row in data:
                dia = row['dia']
                day_value = None
                
                # Intentar diferentes formatos de fecha
                if hasattr(dia, 'day'):
                    day_value = dia.day
                elif isinstance(dia, str):
                    try:
                        fecha_obj = datetime.strptime(dia, '%Y-%m-%d').date()
                        day_value = fecha_obj.day
                    except ValueError:
                        try:
                            fecha_obj = datetime.strptime(dia, '%Y-%m-%d %H:%M:%S').date()
                            day_value = fecha_obj.day
                        except ValueError:
                            print(f"Error parseando fecha: {dia}")
                            continue
                elif isinstance(dia, int):
                    day_value = dia
                else:
                    print(f"Formato de fecha no reconocido: {type(dia)} - {dia}")
                    continue
                
                if day_value is not None:
                    days.append(day_value)
                    montos.append(float(row['monto_total']))
                    saldos.append(float(row['saldo_total']))
            
            # Asegurar que days sean enteros
            if days:
                days = [int(d) for d in days]
                
                # Calcular montos cobrados (monto - saldo)
                cobrados = [monto - saldo for monto, saldo in zip(montos, saldos)]
                
                # Crear gráfica de barras apiladas
                x = range(len(days))
                width = 0.6
                
                # Primero dibujar la parte cobrada (abajo)
                bars_cobrados = ax.bar(x, cobrados, width, 
                                      label='Cobrado', color='lightblue', edgecolor='darkblue', 
                                      alpha=0.7, linewidth=1)
                # Luego dibujar el saldo pendiente encima
                bars_saldos = ax.bar(x, saldos, width, bottom=cobrados,
                                    label='Saldo Pendiente', color='orange', edgecolor='darkorange', 
                                    alpha=0.7, linewidth=1)
                
                # Configurar etiquetas y título
                ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
                ax.set_ylabel('Monto ($)', fontsize=10, fontweight='bold')
                
                # Configurar eje X para mostrar los días
                ax.set_xticks(x)
                ax.set_xticklabels(days)
                
                # Obtener nombre del mes
                month_name = calendar.month_name[month]
                ax.set_title(f'Cuentas por Cobrar - {month_name} {year} (Monto vs Saldo)', 
                            fontsize=11, fontweight='bold', pad=10)
                
                # Agregar leyenda
                ax.legend()
                
                # Configurar grid
                ax.grid(True, alpha=0.3, linestyle='--', axis='y')
                ax.set_axisbelow(True)
                
                # Formatear eje Y con formato de moneda
                ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.0f}'))
            else:
                ax.text(0.5, 0.5, 'No hay datos de cuentas por cobrar para este mes', 
                       ha='center', va='center', fontsize=12,
                       transform=ax.transAxes)
                month_name = calendar.month_name[month]
                ax.set_title(f'Cuentas por Cobrar - {month_name} {year}', 
                            fontsize=11, fontweight='bold', pad=10)
        else:
            # Mostrar mensaje si no hay datos
            ax.text(0.5, 0.5, 'No hay datos de cuentas por cobrar para este mes', 
                   ha='center', va='center', fontsize=12,
                   transform=ax.transAxes)
            ax.set_xlabel('Día del Mes', fontsize=10, fontweight='bold')
            ax.set_ylabel('Monto ($)', fontsize=10, fontweight='bold')
            month_name = calendar.month_name[month]
            ax.set_title(f'Cuentas por Cobrar - {month_name} {year}', 
                        fontsize=11, fontweight='bold', pad=10)

