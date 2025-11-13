-- ==============================================================
-- SEED MASIVO: 50 productos, 100 compras, 100 ventas
-- Compatible con modelo_fisico_postgres_oxxitos.sql (PostgreSQL)
-- ==============================================================

SET session_replication_role = replica;

-- Limpieza (orden seguro)
TRUNCATE TABLE ventas_detalle CASCADE;
TRUNCATE TABLE ventas CASCADE;
TRUNCATE TABLE compras_detalle CASCADE;
TRUNCATE TABLE compras CASCADE;
TRUNCATE TABLE facturas_detalle CASCADE;
TRUNCATE TABLE facturas CASCADE;
TRUNCATE TABLE movimientos_de_stock CASCADE;
TRUNCATE TABLE productos_por_ubicacion CASCADE;
TRUNCATE TABLE lotes_de_productos CASCADE;
TRUNCATE TABLE codigo_de_barras CASCADE;
TRUNCATE TABLE precios_de_productos CASCADE;
TRUNCATE TABLE precios_por_cliente CASCADE;
TRUNCATE TABLE recepciones_detalle CASCADE;
TRUNCATE TABLE recepciones CASCADE;
TRUNCATE TABLE sesiones_de_caja CASCADE;
TRUNCATE TABLE cajas CASCADE;
TRUNCATE TABLE ubicaciones CASCADE;
TRUNCATE TABLE almecenes CASCADE;
TRUNCATE TABLE sucursales CASCADE;
TRUNCATE TABLE productos CASCADE;
TRUNCATE TABLE descuentos CASCADE;
TRUNCATE TABLE lista_de_precios CASCADE;
TRUNCATE TABLE categorias CASCADE;
TRUNCATE TABLE unidades_de_medida CASCADE;
TRUNCATE TABLE formas_de_pago CASCADE;
TRUNCATE TABLE empleados CASCADE;
TRUNCATE TABLE clientes CASCADE;
TRUNCATE TABLE puntos_de_clientes CASCADE;
TRUNCATE TABLE proveedores CASCADE;

-- Maestros mínimos
INSERT INTO categorias (id_categoria, nombre, descripcion)
VALUES
(1,'Bebidas','Bebidas'),(2,'Snacks','Snacks'),(3,'Lácteos','Lácteos'),(4,'Abarrotes','Abarrotes'),(5,'Higiene','Higiene');

INSERT INTO unidades_de_medida (id_unidad, nombre, abreviatura, activo, tipo_unidad)
VALUES
(1,'Pieza','PZA', true,'UNIDAD'),(2,'Litro','L', true,'VOLUMEN'),(3,'Kilogramo','KG', true,'PESO');

INSERT INTO formas_de_pago (id_forma_pago, nombre, descripcion)
VALUES (1,'Efectivo','Pago en efectivo'),(2,'Débito','Tarjeta débito'),(3,'Crédito','Tarjeta crédito');

INSERT INTO descuentos (id_descuento, nombre, valor, es_porcentaje, fecha_inicio, fecha_fin, activo, tipo_descuento)
VALUES (1,'Promo 10%',10.00,true,'2025-01-01','2025-12-31',true,'PROMO');

INSERT INTO lista_de_precios (id_lista, nombre, descripcion, fecha_inicio, fecha_fin, activa)
VALUES (1,'Regular','Lista estándar','2025-01-01','2025-12-31',true);

-- Sucursal / almacén / ubicaciones / cajas
INSERT INTO sucursales (id_sucursal, nombre, direccion, ciudad, codigo_postal)
VALUES (1,'OXXITOS Centro','Av. Principal 123','CDMX','06000'),
       (2,'OXXITOS Norte','Calz. Norte 456','CDMX','07000'),
       (3,'OXXITOS Sur','Av. Sur 789','CDMX','08000');

INSERT INTO almecenes (id_almacen, nombre, direccion, activo)
VALUES (1,'Almacén Central','Zona Industrial 100', true);

INSERT INTO ubicaciones (id_ubicacion, id_almacen, codigo, descripcion)
VALUES (1,1,'A-01','Pasillo A Estante 1'),(2,1,'A-02','Pasillo A Estante 2');

INSERT INTO cajas (id_caja, id_sucursal, numero_caja, saldo_actual, attribute_136)
VALUES (1,1,'Caja 1',1000.00,'ACTIVA'),(2,1,'Caja 2',1000.00,'ACTIVA'),
       (3,2,'Caja 1',1000.00,'ACTIVA'),(4,2,'Caja 2',1000.00,'ACTIVA'),
       (5,3,'Caja 1',1000.00,'ACTIVA'),(6,3,'Caja 2',1000.00,'ACTIVA');

-- Empleados, puntos, clientes, proveedores
INSERT INTO empleados (id_empleado, id_empleado_jefe, nombre, correo, puesto, activo)
VALUES (1,NULL,'Gerente General','gerente@oxxitos.com','Gerente', true),(2,1,'Cajero 1','cajero1@oxxitos.com','Cajero', true),(3,1,'Cajero 2','cajero2@oxxitos.com','Cajero', true);

INSERT INTO puntos_de_clientes (id_punto, fecha, puntos, referencia, tipo_puntos)
VALUES (1,'2025-01-01',100,'Alta','BONO'),(2,'2025-01-02',50,'Compra','COMPRA'),(3,'2025-01-03',75,'Compra','COMPRA');

INSERT INTO clientes (id_cliente, id_punto, nombre, correo, telefono, direccion)
VALUES (1,1,'Cliente Uno','c1@example.com','555-0001','Calle 1 #100'),(2,2,'Cliente Dos','c2@example.com','555-0002','Calle 2 #200'),(3,3,'Cliente Tres','c3@example.com','555-0003','Calle 3 #300');

INSERT INTO proveedores (id_proveedor, nombre, contacto, telefono, correo, direccion, activo)
VALUES (1,'Proveedor A','Laura','555-1001','a@prov.com','Parque 1', true),(2,'Proveedor B','Luis','555-1002','b@prov.com','Parque 2', true),(3,'Proveedor C','Ana','555-1003','c@prov.com','Parque 3', true);

-- 50 productos
INSERT INTO productos (
  id_producto, id_categoria, id_unidad_stock, id_unidad_venta, id_unidad_compra,
  nombre, descripcion, codigo, precio, tipo_producto, es_kit, activo, costo, stock
)
SELECT gs AS id_producto,
       ((gs-1) % 5)+1 AS id_categoria,
       1 AS id_unidad_stock,
       1 AS id_unidad_venta,
       1 AS id_unidad_compra,
       'Producto '||gs AS nombre,
       'Producto gen '||gs AS descripcion,
       'PRD'||LPAD(gs::text,4,'0') AS codigo,
       (5 + (gs % 20))::numeric(10,2) AS precio,
       CASE WHEN ((gs-1)%5)=0 THEN 'BEBIDA' WHEN ((gs-1)%5)=1 THEN 'SNACK' WHEN ((gs-1)%5)=2 THEN 'LACTEO' WHEN ((gs-1)%5)=3 THEN 'ABARRO' ELSE 'HIGIENE' END AS tipo_producto,
       false AS es_kit,
       true AS activo,
       (3 + (gs % 10))::numeric(10,2) AS costo,
       (50 + (gs % 100))::numeric(10,4) AS stock
FROM generate_series(1,50) gs;

-- códigos de barras para 50 productos
INSERT INTO codigo_de_barras (id_codigo, id_producto, codigo, activo)
SELECT gs AS id_codigo, gs AS id_producto, '75000000'||LPAD(gs::text,6,'0') AS codigo, true
FROM generate_series(1,50) gs;

-- precios de productos en lista regular
INSERT INTO precios_de_productos (id_precio, id_producto, id_lista, id_descuento, precio, descuento, fecha_asignacion)
SELECT gs AS id_precio, gs AS id_producto, 1 AS id_lista, NULL::int AS id_descuento,
       (5 + (gs % 20))::numeric(10,2) AS precio,
       0.00::numeric(10,2) AS descuento,
       '2025-01-01'::date
FROM generate_series(1,50) gs;

-- asignar productos a ubicaciones
INSERT INTO productos_por_ubicacion (id_prodxubic, id_ubicacion, id_producto, stock)
SELECT gs AS id_prodxubic,
       CASE WHEN (gs % 2)=0 THEN 2 ELSE 1 END AS id_ubicacion,
       ((gs-1) % 50)+1 AS id_producto,
       (20 + (gs % 60))::numeric(10,4) AS stock
FROM generate_series(1,50) gs;

-- lotes
INSERT INTO lotes_de_productos (id_lote, id_producto, codigo_lote, fecha_ingreso, fecha_caducidad, cantidad)
SELECT gs AS id_lote,
       ((gs-1)%50)+1 AS id_producto,
       'LOT'||LPAD(gs::text,5,'0') AS codigo_lote,
       ('2025-01-01'::date + ((gs-1)%30))::date AS fecha_ingreso,
       '2025-12-31'::date AS fecha_caducidad,
       (10 + (gs % 90))::numeric(10,4) AS cantidad
FROM generate_series(1,50) gs;

-- Sesiones de caja (10 sesiones, usadas por ventas)
INSERT INTO sesiones_de_caja (id_sesion, id_empleado, id_caja, fecha_inicio, fecha_fin, monto_inicial, monto_final, total_ventas, diferencia, observaciones)
SELECT gs AS id_sesion,
       CASE WHEN (gs % 2)=0 THEN 2 ELSE 3 END AS id_empleado,
       (((gs-1) % 6) + 1) AS id_caja,
       ('2025-02-01'::date + (gs-1))::date AS fecha_inicio,
       ('2025-02-01'::date + (gs-1))::date AS fecha_fin,
       1000.00::numeric(10,2) AS monto_inicial,
       1000.00::numeric(10,2) AS monto_final,
       0.00::numeric(10,2) AS total_ventas,
       0.00::numeric(10,2) AS diferencia,
       'Sesión generada' AS observaciones
FROM generate_series(1,10) gs;

-- 100 compras
INSERT INTO compras (id_compra, id_proveedor, fecha, cm_importe, cm_descuento, cm_total)
SELECT gs AS id_compra,
       ((gs-1)%3)+1 AS id_proveedor,
       ('2025-01-01'::date + (gs-1))::date AS fecha,
       (500 + (gs % 1500))::numeric(10,2) AS cm_importe,
       ((500 + (gs % 1500)) * 0.05)::numeric(10,2) AS cm_descuento,
       ((500 + (gs % 1500)) * 0.95)::numeric(10,2) AS cm_total
FROM generate_series(1,100) gs;

-- detalle de compras (1 renglón por compra, producto rotatorio)
INSERT INTO compras_detalle (id_compra_detalle, id_compra, id_producto, cantidad, dc_precio, dc_importe, dc_descuento)
SELECT (comp*10 + r) AS id_compra_detalle,
       comp AS id_compra,
       (((comp + r - 1) % 50) + 1) AS id_producto,
       (10 + ((comp + r) % 40))::numeric(10,4) AS cantidad,
       (3 + ((comp + r) % 10))::numeric(10,2) AS dc_precio,
       ((10 + ((comp + r) % 40)) * (3 + ((comp + r) % 10)))::numeric(10,2) AS dc_importe,
       (((10 + ((comp + r) % 40)) * (3 + ((comp + r) % 10))) * 0.05)::numeric(10,2) AS dc_descuento
FROM generate_series(1,100) AS comp
CROSS JOIN LATERAL generate_series(2, CASE WHEN comp % 5 = 0 THEN 4 WHEN comp % 3 = 0 THEN 3 ELSE 2 END) AS r;

-- 100 ventas (sin factura/descuento obligatorios, FK a sesión)
INSERT INTO ventas (id_venta, id_cliente, id_sesion, id_descuento, id_factura, fecha, subtotal, descuento, cm_importe, estado)
SELECT gs AS id_venta,
       ((gs-1)%3)+1 AS id_cliente,
       ((gs-1)%10)+1 AS id_sesion,
       NULL::int AS id_descuento,
       NULL::int AS id_factura,
       ('2025-03-01'::date + (gs-1))::date AS fecha,
       (50 + (gs % 200))::numeric(10,2) AS subtotal,
       ((50 + (gs % 200)) * 0.10)::numeric(10,2) AS descuento,
       ((50 + (gs % 200)) * 0.90)::numeric(10,2) AS cm_importe,
       'COMPLETADA'::ESTADOS_OPERS AS estado
FROM generate_series(1,100) gs;

-- detalle de ventas (1 renglón por venta)
INSERT INTO ventas_detalle (id_detalle, id_producto, id_venta, cantidad, precio_unitario, descuento, dc_importe)
SELECT (vta*10 + r) AS id_detalle,
       (((vta + r - 1) % 50) + 1) AS id_producto,
       vta AS id_venta,
       (1 + ((vta + r) % 3))::numeric(10,4) AS cantidad,
       (5 + ((vta + r) % 20))::numeric(10,2) AS precio_unitario,
       ((5 + ((vta + r) % 20)) * 0.10)::numeric(10,2) AS descuento,
       (((1 + ((vta + r) % 3)) * (5 + ((vta + r) % 20))) - ((5 + ((vta + r) % 20)) * 0.10))::numeric(10,2) AS dc_importe
FROM generate_series(1,100) AS vta
CROSS JOIN LATERAL generate_series(2, CASE WHEN vta % 3 = 0 THEN 3 ELSE 2 END) AS r;

-- Movimientos de stock básicos: entradas por compras y salidas por ventas
INSERT INTO movimientos_de_stock (id_movimiento, id_ubicacion, id_producto, cantidad, fecha, motivo, referencia, tipo_mov)
SELECT gs AS id_movimiento,
       CASE WHEN (gs % 2)=0 THEN 2 ELSE 1 END AS id_ubicacion,
       ((gs-1)%50)+1 AS id_producto,
       (10 + (gs % 40))::numeric(10,4) AS cantidad,
       ('2025-01-01'::date + (gs-1))::date AS fecha,
       'Compra' AS motivo,
       'COMP'||LPAD(gs::text,4,'0') AS referencia,
       'ENTRADA'::char(10) AS tipo_mov
FROM generate_series(1,10) gs;

INSERT INTO movimientos_de_stock (id_movimiento, id_ubicacion, id_producto, cantidad, fecha, motivo, referencia, tipo_mov)
SELECT 1000+gs AS id_movimiento,
       CASE WHEN (gs % 2)=0 THEN 2 ELSE 1 END AS id_ubicacion,
       ((gs-1)%50)+1 AS id_producto,
       -(1 + (gs % 3))::numeric(10,4) AS cantidad,
       ('2025-03-01'::date + (gs-1))::date AS fecha,
       'Venta' AS motivo,
       'VENT'||LPAD(gs::text,4,'0') AS referencia,
       'SALIDA'::char(10) AS tipo_mov
FROM generate_series(1,10) gs;

SET session_replication_role = DEFAULT;

-- FIN seed masivo 50/100/100

-- ==============================================================
-- RESUMEN DE REGISTROS INSERTADOS
-- ==============================================================

SELECT 'MAESTROS' as categoria, 'categorias' as tabla, COUNT(*) as registros FROM categorias
UNION ALL SELECT 'MAESTROS','unidades_de_medida',COUNT(*) FROM unidades_de_medida
UNION ALL SELECT 'MAESTROS','formas_de_pago',COUNT(*) FROM formas_de_pago
UNION ALL SELECT 'MAESTROS','descuentos',COUNT(*) FROM descuentos
UNION ALL SELECT 'MAESTROS','lista_de_precios',COUNT(*) FROM lista_de_precios

UNION ALL SELECT 'UBICACIONES','sucursales',COUNT(*) FROM sucursales
UNION ALL SELECT 'UBICACIONES','almecenes',COUNT(*) FROM almecenes
UNION ALL SELECT 'UBICACIONES','ubicaciones',COUNT(*) FROM ubicaciones
UNION ALL SELECT 'UBICACIONES','cajas',COUNT(*) FROM cajas

UNION ALL SELECT 'PERSONAS','empleados',COUNT(*) FROM empleados
UNION ALL SELECT 'PERSONAS','puntos_de_clientes',COUNT(*) FROM puntos_de_clientes
UNION ALL SELECT 'PERSONAS','clientes',COUNT(*) FROM clientes
UNION ALL SELECT 'PERSONAS','proveedores',COUNT(*) FROM proveedores

UNION ALL SELECT 'PRODUCTOS','productos',COUNT(*) FROM productos
UNION ALL SELECT 'PRODUCTOS','codigo_de_barras',COUNT(*) FROM codigo_de_barras
UNION ALL SELECT 'PRODUCTOS','precios_de_productos',COUNT(*) FROM precios_de_productos
UNION ALL SELECT 'PRODUCTOS','productos_por_ubicacion',COUNT(*) FROM productos_por_ubicacion
UNION ALL SELECT 'PRODUCTOS','lotes_de_productos',COUNT(*) FROM lotes_de_productos

UNION ALL SELECT 'OPERACION','sesiones_de_caja',COUNT(*) FROM sesiones_de_caja
UNION ALL SELECT 'OPERACION','compras',COUNT(*) FROM compras
UNION ALL SELECT 'OPERACION','compras_detalle',COUNT(*) FROM compras_detalle
UNION ALL SELECT 'OPERACION','ventas',COUNT(*) FROM ventas
UNION ALL SELECT 'OPERACION','ventas_detalle',COUNT(*) FROM ventas_detalle
UNION ALL SELECT 'OPERACION','movimientos_de_stock',COUNT(*) FROM movimientos_de_stock
ORDER BY categoria, tabla;