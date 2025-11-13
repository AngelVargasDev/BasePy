"""
Módulo para manejo de conexiones y consultas a la base de datos PostgreSQL
"""
import psycopg2
from psycopg2 import Error
from psycopg2.extras import RealDictCursor
from config import DB_CONFIG


def get_db_connection():
    """Crear conexión a la base de datos PostgreSQL"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Error as e:
        return None


def validate_user_credentials(usuario, password):
    """
    Validar credenciales de usuario consultando la base de datos
    
    Args:
        usuario: Nombre de usuario o email
        password: Contraseña del usuario
        
    Returns:
        dict o None: Diccionario con datos del usuario si las credenciales son válidas,
                     None en caso contrario
                     El diccionario contiene: id_usuario, usuario, nombre
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Consultar usuario por usuario y password
        query = """
            SELECT id_usuario, usuario, nombre, password
            FROM usuarios
            WHERE usuario = %s AND password = %s
        """
        
        cursor.execute(query, (usuario, password))
        user = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        if user:
            # Retornar solo los datos relevantes (sin password)
            return {
                'id_usuario': user['id_usuario'],
                'usuario': user['usuario'],
                'nombre': user['nombre']
            }
        return None
        
    except Error:
        if conn:
            conn.close()
        return None
    except Exception:
        if conn:
            conn.close()
        return None


def get_monthly_sales(year=None, month=None):
    """
    Obtener datos de ventas de un mes específico desde la base de datos
    
    Args:
        year: Año (default: año actual)
        month: Mes (1-12, default: mes actual)
    
    Returns:
        list: Lista de diccionarios con los datos de ventas por día
    """
    from datetime import datetime
    import calendar
    
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Usar año y mes especificados o el actual
        now = datetime.now()
        target_year = year if year is not None else now.year
        target_month = month if month is not None else now.month
        
        # Obtener primer y último día del mes especificado
        first_day = datetime(target_year, target_month, 1).date()
        last_day = datetime(target_year, target_month, calendar.monthrange(target_year, target_month)[1]).date()
        
        # Debug: verificar qué datos hay en el rango
        debug_query = """
            SELECT fecha, estado, COUNT(*) as cantidad
            FROM ventas
            WHERE fecha >= %s AND fecha <= %s
            GROUP BY fecha, estado
            ORDER BY fecha, estado
            LIMIT 10
        """
        cursor.execute(debug_query, (first_day, last_day))
        debug_data = cursor.fetchall()
        print(f"Debug - Ventas encontradas en el rango {first_day} a {last_day}:")
        for row in debug_data:
            print(f"  Fecha: {row['fecha']}, Estado: {row['estado']}, Cantidad: {row['cantidad']}")
        
        # Consultar ventas del mes agrupadas por día
        # El total se calcula como: subtotal - descuento
        # Intentar con diferentes estados comunes (COMPLETADA es el usado en datos de prueba)
        query = """
            SELECT 
                fecha as dia,
                COALESCE(SUM(subtotal - COALESCE(descuento, 0)), 0) as total_dia
            FROM ventas
            WHERE fecha >= %s AND fecha <= %s
                AND estado IN ('COMPLETADA', 'finalizada', 'FINALIZADA', 'completada')
            GROUP BY fecha
            ORDER BY fecha
        """
        
        cursor.execute(query, (first_day, last_day))
        sales_data = cursor.fetchall()
        
        # Si no hay datos con estados comunes, intentar sin filtro de estado
        if not sales_data:
            query_no_estado = """
                SELECT 
                    fecha as dia,
                    COALESCE(SUM(subtotal - COALESCE(descuento, 0)), 0) as total_dia
                FROM ventas
                WHERE fecha >= %s AND fecha <= %s
                GROUP BY fecha
                ORDER BY fecha
            """
            cursor.execute(query_no_estado, (first_day, last_day))
            sales_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return sales_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado: {str(e)}")
        return []


def get_monthly_purchases(year=None, month=None):
    """
    Obtener datos de compras de un mes específico desde la base de datos
    
    Args:
        year: Año (default: año actual)
        month: Mes (1-12, default: mes actual)
    
    Returns:
        list: Lista de diccionarios con los datos de compras por día
    """
    from datetime import datetime
    import calendar
    
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Usar año y mes especificados o el actual
        now = datetime.now()
        target_year = year if year is not None else now.year
        target_month = month if month is not None else now.month
        
        # Obtener primer y último día del mes especificado
        first_day = datetime(target_year, target_month, 1).date()
        last_day = datetime(target_year, target_month, calendar.monthrange(target_year, target_month)[1]).date()
        
        # Consultar compras del mes agrupadas por día
        # El total se calcula usando cm_total o cm_importe - cm_descuento
        query = """
            SELECT 
                fecha as dia,
                COALESCE(SUM(COALESCE(cm_total, cm_importe - COALESCE(cm_descuento, 0))), 0) as total_dia
            FROM compras
            WHERE fecha >= %s AND fecha <= %s
            GROUP BY fecha
            ORDER BY fecha
        """
        
        cursor.execute(query, (first_day, last_day))
        purchases_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return purchases_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en compras: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en compras: {str(e)}")
        return []


def get_accounts_payable_by_date(year=None, month=None):
    """
    Obtener datos de cuentas por pagar agrupadas por fecha de vencimiento
    
    Args:
        year: Año (default: año actual)
        month: Mes (1-12, default: mes actual)
    
    Returns:
        list: Lista de diccionarios con los datos de cuentas por pagar por día
              Cada diccionario contiene: dia, monto_total, saldo_total
    """
    from datetime import datetime
    import calendar
    
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Usar año y mes especificados o el actual
        now = datetime.now()
        target_year = year if year is not None else now.year
        target_month = month if month is not None else now.month
        
        # Obtener primer y último día del mes especificado
        first_day = datetime(target_year, target_month, 1).date()
        last_day = datetime(target_year, target_month, calendar.monthrange(target_year, target_month)[1]).date()
        
        # Consultar cuentas por pagar del mes agrupadas por fecha de vencimiento
        query = """
            SELECT 
                fecha_vencimiento as dia,
                COALESCE(SUM(monto), 0) as monto_total,
                COALESCE(SUM(saldo), 0) as saldo_total
            FROM cuentas_por_pagar
            WHERE fecha_vencimiento >= %s AND fecha_vencimiento <= %s
            GROUP BY fecha_vencimiento
            ORDER BY fecha_vencimiento
        """
        
        cursor.execute(query, (first_day, last_day))
        accounts_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return accounts_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en cuentas por pagar: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en cuentas por pagar: {str(e)}")
        return []


def get_accounts_receivable_by_date(year=None, month=None):
    """
    Obtener datos de cuentas por cobrar agrupadas por fecha de vencimiento
    
    Args:
        year: Año (default: año actual)
        month: Mes (1-12, default: mes actual)
    
    Returns:
        list: Lista de diccionarios con los datos de cuentas por cobrar por día
              Cada diccionario contiene: dia, monto_total, saldo_total
    """
    from datetime import datetime
    import calendar
    
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Usar año y mes especificados o el actual
        now = datetime.now()
        target_year = year if year is not None else now.year
        target_month = month if month is not None else now.month
        
        # Obtener primer y último día del mes especificado
        first_day = datetime(target_year, target_month, 1).date()
        last_day = datetime(target_year, target_month, calendar.monthrange(target_year, target_month)[1]).date()
        
        # Consultar cuentas por cobrar del mes agrupadas por fecha de vencimiento
        query = """
            SELECT 
                fecha_vencimiento as dia,
                COALESCE(SUM(monto), 0) as monto_total,
                COALESCE(SUM(saldo), 0) as saldo_total
            FROM cuentas_por_cobrar
            WHERE fecha_vencimiento >= %s AND fecha_vencimiento <= %s
            GROUP BY fecha_vencimiento
            ORDER BY fecha_vencimiento
        """
        
        cursor.execute(query, (first_day, last_day))
        accounts_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return accounts_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en cuentas por cobrar: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en cuentas por cobrar: {str(e)}")
        return []


def get_all_ventas():
    """
    Obtener todas las ventas de la base de datos con información relacionada
    
    Returns:
        list: Lista de diccionarios con los datos de ventas
              Cada diccionario contiene: id_venta, id_cliente, nombre_cliente, 
              id_sesion, fecha, subtotal, descuento, cm_importe, estado
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Consultar ventas con información del cliente
        query = """
            SELECT 
                v.id_venta,
                v.id_cliente,
                COALESCE(c.nombre, 'Sin cliente') as nombre_cliente,
                v.id_sesion,
                v.id_descuento,
                v.id_factura,
                v.fecha,
                v.subtotal,
                v.descuento,
                v.cm_importe,
                v.estado
            FROM ventas v
            LEFT JOIN clientes c ON v.id_cliente = c.id_cliente
            ORDER BY v.fecha DESC, v.id_venta DESC
        """
        
        cursor.execute(query)
        ventas_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return ventas_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener ventas: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener ventas: {str(e)}")
        return []


def get_venta_by_id(id_venta):
    """
    Obtener una venta específica por su ID
    
    Args:
        id_venta: ID de la venta a obtener
    
    Returns:
        dict o None: Diccionario con los datos de la venta o None si no se encuentra
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            SELECT 
                v.id_venta,
                v.id_cliente,
                COALESCE(c.nombre, 'Sin cliente') as nombre_cliente,
                v.id_sesion,
                v.id_descuento,
                v.id_factura,
                v.fecha,
                v.subtotal,
                v.descuento,
                v.cm_importe,
                v.estado
            FROM ventas v
            LEFT JOIN clientes c ON v.id_cliente = c.id_cliente
            WHERE v.id_venta = %s
        """
        
        cursor.execute(query, (id_venta,))
        venta = cursor.fetchone()
        
        cursor.close()
        conn.close()
        
        return venta
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener venta: {str(e)}")
        return None
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener venta: {str(e)}")
        return None


def get_clientes():
    """
    Obtener lista de todos los clientes
    
    Returns:
        list: Lista de diccionarios con id_cliente y nombre
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            SELECT id_cliente, nombre
            FROM clientes
            ORDER BY nombre
        """
        
        cursor.execute(query)
        clientes = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return clientes
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener clientes: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener clientes: {str(e)}")
        return []


def create_venta(id_cliente=None, fecha=None, subtotal=None, 
                descuento=None, cm_importe=None, estado=None):
    """
    Crear una nueva venta en la base de datos
    
    Args:
        id_cliente: ID del cliente (opcional)
        fecha: Fecha de la venta (opcional)
        subtotal: Subtotal de la venta (opcional)
        descuento: Descuento aplicado (opcional)
        cm_importe: Importe final (opcional)
        estado: Estado de la venta (requerido, por defecto 'PENDIENTE')
    
    Returns:
        int o None: ID de la venta creada o None si falló
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor()
        
        # Estado es requerido, usar 'PENDIENTE' si no se proporciona
        if estado is None:
            estado = 'PENDIENTE'
        
        # Sincronizar la secuencia con el máximo id_venta existente
        # Esto evita errores de clave duplicada si la secuencia está desincronizada
        cursor.execute("""
            SELECT setval('ventas_id_venta_seq', 
                         COALESCE((SELECT MAX(id_venta) FROM ventas), 0) + 1, 
                         false)
        """)
        
        query = """
            INSERT INTO ventas (id_cliente, fecha, subtotal, descuento, cm_importe, estado)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id_venta
        """
        
        cursor.execute(query, (id_cliente, fecha, subtotal, descuento, cm_importe, estado))
        id_venta = cursor.fetchone()[0]
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return id_venta
        
    except Error as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error de base de datos en crear venta: {str(e)}")
        return None
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error inesperado en crear venta: {str(e)}")
        return None


def update_venta(id_venta, id_cliente=None, fecha=None, subtotal=None, 
                 descuento=None, cm_importe=None, estado=None):
    """
    Actualizar una venta en la base de datos
    
    Args:
        id_venta: ID de la venta a actualizar
        id_cliente: ID del cliente (opcional)
        fecha: Fecha de la venta (opcional)
        subtotal: Subtotal de la venta (opcional)
        descuento: Descuento aplicado (opcional)
        cm_importe: Importe final (opcional)
        estado: Estado de la venta (opcional)
    
    Returns:
        bool: True si se actualizó correctamente, False en caso contrario
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        
        # Construir query dinámicamente con solo los campos que se proporcionaron
        updates = []
        values = []
        
        if id_cliente is not None:
            updates.append("id_cliente = %s")
            values.append(id_cliente)
        
        if fecha is not None:
            updates.append("fecha = %s")
            values.append(fecha)
        
        if subtotal is not None:
            updates.append("subtotal = %s")
            values.append(subtotal)
        
        if descuento is not None:
            updates.append("descuento = %s")
            values.append(descuento)
        
        if cm_importe is not None:
            updates.append("cm_importe = %s")
            values.append(cm_importe)
        
        if estado is not None:
            updates.append("estado = %s")
            values.append(estado)
        
        if not updates:
            cursor.close()
            conn.close()
            return False
        
        # Agregar id_venta al final para el WHERE
        values.append(id_venta)
        
        query = f"UPDATE ventas SET {', '.join(updates)} WHERE id_venta = %s"
        
        cursor.execute(query, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return True
        
    except Error as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error de base de datos en actualizar venta: {str(e)}")
        return False
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error inesperado en actualizar venta: {str(e)}")
        return False


def get_ventas_detalle(id_venta):
    """
    Obtener todos los detalles de una venta
    
    Args:
        id_venta: ID de la venta
    
    Returns:
        list: Lista de diccionarios con los detalles de la venta
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            SELECT 
                vd.id_detalle,
                vd.id_producto,
                COALESCE(p.nombre, 'Producto eliminado') as nombre_producto,
                vd.cantidad,
                vd.precio_unitario,
                vd.descuento,
                vd.dc_importe
            FROM ventas_detalle vd
            LEFT JOIN productos p ON vd.id_producto = p.id_producto
            WHERE vd.id_venta = %s
            ORDER BY vd.id_detalle
        """
        
        cursor.execute(query, (id_venta,))
        detalles = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return detalles
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener detalles de venta: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener detalles de venta: {str(e)}")
        return []


def get_productos():
    """
    Obtener lista de todos los productos
    
    Returns:
        list: Lista de diccionarios con id_producto y nombre
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            SELECT id_producto, nombre
            FROM productos
            ORDER BY nombre
        """
        
        cursor.execute(query)
        productos = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return productos
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener productos: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener productos: {str(e)}")
        return []


def create_venta_detalle(id_venta, id_producto, cantidad, precio_unitario, descuento=None, dc_importe=None):
    """
    Crear un nuevo detalle de venta
    
    Args:
        id_venta: ID de la venta
        id_producto: ID del producto
        cantidad: Cantidad del producto
        precio_unitario: Precio unitario
        descuento: Descuento aplicado (opcional)
        dc_importe: Importe del detalle (opcional)
    
    Returns:
        int o None: ID del detalle creado o None si falló
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return None
        
        cursor = conn.cursor()
        
        query = """
            INSERT INTO ventas_detalle (id_venta, id_producto, cantidad, precio_unitario, descuento, dc_importe)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id_detalle
        """
        
        cursor.execute(query, (id_venta, id_producto, cantidad, precio_unitario, descuento, dc_importe))
        id_detalle = cursor.fetchone()[0]
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return id_detalle
        
    except Error as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error de base de datos en crear detalle de venta: {str(e)}")
        return None
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error inesperado en crear detalle de venta: {str(e)}")
        return None


def update_venta_detalle(id_detalle, id_producto=None, cantidad=None, precio_unitario=None, 
                        descuento=None, dc_importe=None):
    """
    Actualizar un detalle de venta
    
    Args:
        id_detalle: ID del detalle a actualizar
        id_producto: ID del producto (opcional)
        cantidad: Cantidad (opcional)
        precio_unitario: Precio unitario (opcional)
        descuento: Descuento (opcional)
        dc_importe: Importe (opcional)
    
    Returns:
        bool: True si se actualizó correctamente, False en caso contrario
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        
        updates = []
        values = []
        
        if id_producto is not None:
            updates.append("id_producto = %s")
            values.append(id_producto)
        
        if cantidad is not None:
            updates.append("cantidad = %s")
            values.append(cantidad)
        
        if precio_unitario is not None:
            updates.append("precio_unitario = %s")
            values.append(precio_unitario)
        
        if descuento is not None:
            updates.append("descuento = %s")
            values.append(descuento)
        
        if dc_importe is not None:
            updates.append("dc_importe = %s")
            values.append(dc_importe)
        
        if not updates:
            cursor.close()
            conn.close()
            return False
        
        values.append(id_detalle)
        query = f"UPDATE ventas_detalle SET {', '.join(updates)} WHERE id_detalle = %s"
        
        cursor.execute(query, values)
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return True
        
    except Error as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error de base de datos en actualizar detalle de venta: {str(e)}")
        return False
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error inesperado en actualizar detalle de venta: {str(e)}")
        return False


def delete_venta_detalle(id_detalle):
    """
    Eliminar un detalle de venta
    
    Args:
        id_detalle: ID del detalle a eliminar
    
    Returns:
        bool: True si se eliminó correctamente, False en caso contrario
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return False
        
        cursor = conn.cursor()
        
        query = "DELETE FROM ventas_detalle WHERE id_detalle = %s"
        cursor.execute(query, (id_detalle,))
        conn.commit()
        
        cursor.close()
        conn.close()
        
        return True
        
    except Error as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error de base de datos en eliminar detalle de venta: {str(e)}")
        return False
    except Exception as e:
        if conn:
            conn.rollback()
            conn.close()
        print(f"Error inesperado en eliminar detalle de venta: {str(e)}")
        return False


def get_ventas_by_date_range(fecha_inicio, fecha_fin):
    """
    Obtener ventas dentro de un rango de fechas con información del cliente
    
    Args:
        fecha_inicio: Fecha de inicio (date)
        fecha_fin: Fecha de fin (date)
    
    Returns:
        list: Lista de diccionarios con los datos de ventas
    """
    conn = None
    try:
        conn = get_db_connection()
        if conn is None:
            return []
        
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        query = """
            SELECT 
                v.id_venta,
                v.id_cliente,
                COALESCE(c.nombre, 'Sin cliente') as nombre_cliente,
                v.fecha,
                v.subtotal,
                v.descuento,
                v.cm_importe,
                v.estado
            FROM ventas v
            LEFT JOIN clientes c ON v.id_cliente = c.id_cliente
            WHERE v.fecha >= %s AND v.fecha <= %s
            ORDER BY v.fecha DESC, v.id_venta DESC
        """
        
        cursor.execute(query, (fecha_inicio, fecha_fin))
        ventas_data = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return ventas_data
        
    except Error as e:
        if conn:
            conn.close()
        print(f"Error de base de datos en obtener ventas por rango: {str(e)}")
        return []
    except Exception as e:
        if conn:
            conn.close()
        print(f"Error inesperado en obtener ventas por rango: {str(e)}")
        return []

