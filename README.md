# Sistema Oxxitos - UI (Tkinter)

Aplicación de escritorio desarrollada con Tkinter para la gestión de ventas, compras, inventario y cuentas de un sistema comercial. Incluye autenticación de usuarios mediante PostgreSQL y dashboard con visualizaciones de datos.

## Requisitos

- Python 3.8 o superior
- Tkinter (incluido por defecto en la mayoría de instalaciones de Python)
- Matplotlib (para gráficas): `pip install matplotlib`
- psycopg2 (para conexión a PostgreSQL): `pip install psycopg2-binary`
- Base de datos PostgreSQL con el esquema correspondiente

### Instalación de dependencias

```bash
pip install matplotlib psycopg2-binary
```

## Configuración

Antes de ejecutar la aplicación, configura la conexión a la base de datos editando el archivo `config.py`:

```python
DB_CONFIG = {
    'host': 'tu_servidor',
    'database': 'nombre_bd',
    'user': 'usuario',
    'password': 'contraseña',
    'port': 5432
}
```

## Ejecutar la aplicación

Desde la carpeta del proyecto (`ui_python`):

```bash
python main.py
```

En algunos sistemas puede ser `python3` en lugar de `python`.

## Funcionalidades

### Autenticación
- **Ventana de Login**: Formulario de inicio de sesión que valida credenciales contra la base de datos PostgreSQL
- Autenticación mediante tabla `usuarios` con campos `usuario` y `password`
- Validación de campos obligatorios antes de autenticar

### Dashboard Principal
- **Gráficas de barras interactivas**:
  - **Ventas**: Gráfica de barras mostrando ventas del mes (por defecto: junio 2025)
  - **Compras**: Gráfica de barras mostrando compras del mes (por defecto: abril 2025)
  - **Cuentas por Pagar**: Gráfica de barras apiladas mostrando monto vs saldo pendiente (por defecto: mayo 2025)
  - **Cuentas por Cobrar**: Gráfica de barras apiladas mostrando monto vs saldo pendiente (por defecto: abril 2025)
- Indicadores de progreso durante la carga de datos
- Mensajes informativos que muestran el estado de la carga

### Menú Principal
- **Ventas**: Clientes, Cotizaciones, Ventas, Devoluciones, Reportes de ventas, Metas de ventas
- **Punto de venta**: Punto de venta, Sesiones, Cajas, Arqueos, Movimientos de caja, Corte de caja, Consulta de ventas
- **Compras**: Proveedores, Compras, Listas de precios, Recepciones, Devoluciones, Reportes de compras
- **Inventario**: Productos, Categorías, Marcas, Unidades, Ubicaciones, Almacenes, Movimientos de inventario, Reportes
- **Facturación**: Facturas, Notas de crédito, Notas de débito, Arqueos
- **Cuentas por Pagar**: Cuentas por pagar, Pagos, Reportes
- **Cuentas por Cobrar**: Cuentas por cobrar, Cobros, Reportes
- **Más**: Contiene Reportes, Configuración y Ayuda
- **Menú del Usuario**: Muestra el nombre del usuario activo con submenú de Perfil (alineado a la derecha)

### Perfil de Usuario
- Visualización de información del usuario activo
- Muestra: ID de usuario, nombre de usuario y nombre completo

## Estructura del Proyecto

```
ui_python/
├─ main.py                 # Punto de entrada principal - lanza LoginWindow
├─ login_window.py         # Ventana de inicio de sesión
├─ main_app.py             # Aplicación principal con menú y dashboard
├─ dashboard.py            # Módulo para creación de gráficas
├─ database.py             # Módulo para conexiones y consultas a PostgreSQL
├─ config.py               # Configuración de la base de datos
├─ bd/                     # Scripts de base de datos
│  ├─ modelo_fisico_postgres_oxxitos.sql    # Esquema de la base de datos
│  └─ datos_prueba_postgres_oxxitos_100.sql # Datos de prueba
└─ README.md               # Este archivo
```

## Estructura de la Base de Datos

La aplicación utiliza las siguientes tablas principales:

- **usuarios**: Autenticación de usuarios (usuario, password, nombre)
- **ventas**: Registro de ventas con fecha, subtotal, descuento, estado
- **compras**: Registro de compras con fecha, importe, descuento, total
- **cuentas_por_pagar**: Cuentas a pagar con fecha de vencimiento, monto, saldo, estado
- **cuentas_por_cobrar**: Cuentas a cobrar con fecha de vencimiento, monto, saldo, estado

### Scripts de Base de Datos

Los scripts SQL están en la carpeta `bd/`:
- `modelo_fisico_postgres_oxxitos.sql`: Contiene el esquema completo de la base de datos
- `datos_prueba_postgres_oxxitos_100.sql`: Contiene datos de prueba para desarrollo

## Módulos Principales

### `main.py`
- Punto de entrada de la aplicación
- Crea y ejecuta la ventana de login

### `login_window.py`
- `LoginWindow`: Ventana de inicio de sesión
- Validación de credenciales contra PostgreSQL
- Cierre seguro y centrado de ventana

### `main_app.py`
- `Application`: Ventana principal del sistema
- Menú principal con todas las secciones
- Integración del dashboard
- Gestión del menú del usuario

### `dashboard.py`
- `Dashboard`: Módulo para crear gráficas
- `create_charts()`: Crea 4 gráficas (ventas, compras, cuentas por pagar, cuentas por cobrar)
- Métodos para plotear diferentes tipos de gráficas de barras

### `database.py`
- `get_db_connection()`: Establece conexión a PostgreSQL
- `validate_user_credentials()`: Valida credenciales de usuario
- `get_monthly_sales()`: Obtiene datos de ventas por mes
- `get_monthly_purchases()`: Obtiene datos de compras por mes
- `get_accounts_payable_by_date()`: Obtiene cuentas por pagar por fecha
- `get_accounts_receivable_by_date()`: Obtiene cuentas por cobrar por fecha

### `config.py`
- `DB_CONFIG`: Diccionario con configuración de conexión a PostgreSQL

## Desarrollo

### Estilos y Temas
- La aplicación usa `ttk` (temas nativos del sistema operativo)
- Fuentes: Segoe UI tamaño 12 para todos los elementos
- Colores personalizados para gráficas (verde para ventas, azul para compras, etc.)

### Personalización de Gráficas
- Las gráficas se pueden configurar para mostrar diferentes meses modificando los parámetros en `main_app.py`:
  ```python
  dashboard.create_charts(
      sales_year=2025, sales_month=6,
      purchases_year=2025, purchases_month=4,
      accounts_payable_year=2025, accounts_payable_month=5,
      accounts_receivable_year=2025, accounts_receivable_month=4
  )
  ```

### Modificar Funcionalidades
- **Menús**: Editar `_create_menu()` en `main_app.py`
- **Dashboard**: Editar métodos en `dashboard.py`
- **Consultas DB**: Modificar funciones en `database.py`
- **Login**: Personalizar `login_window.py`

## Características de UI

- **Ventana de Login**:
  - No redimensionable
  - Centrada en pantalla
  - Validación de campos
  - Enfoque automático en campos de entrada

- **Ventana Principal**:
  - Redimensionable
  - Menú completo con todas las secciones
  - Dashboard con 4 gráficas en disposición 2x2
  - Indicadores de carga durante procesamiento
  - Menú del usuario alineado a la derecha

- **Gráficas**:
  - Formato de moneda en ejes Y
  - Valores mostrados sobre las barras
  - Grid para mejor lectura
  - Leyendas para gráficas apiladas
  - Manejo de casos sin datos

## Notas por Sistema Operativo

- **Windows**: Puedes ejecutar con doble clic sobre `main.py` si la asociación de archivos está configurada con Python.
- **macOS/Linux**: Usa `python3 main.py` si tu sistema diferencia `python`/`python3`.
- **WSL**: Las apps GUI de Tkinter requieren soporte gráfico. Ejecuta en Windows nativo o asegúrate de tener un servidor X configurado si insistes en WSL.

## Solución de Problemas

### Error de conexión a base de datos
- Verifica la configuración en `config.py`
- Asegúrate de que PostgreSQL esté corriendo
- Verifica que las credenciales sean correctas

### Gráficas no muestran datos
- Verifica que existan datos en la base de datos para los meses especificados
- Revisa los mensajes de debug en la consola
- Verifica que las fechas estén en el formato correcto (YYYY-MM-DD)

### Problemas con imports
- Instala las dependencias: `pip install matplotlib psycopg2-binary`
- Asegúrate de estar usando Python 3.8 o superior

## Licencia

Uso educativo/demostrativo. Ajusta según tus necesidades.

## Versión

1.0.0 - Incluye autenticación, dashboard con gráficas y gestión de menús.
