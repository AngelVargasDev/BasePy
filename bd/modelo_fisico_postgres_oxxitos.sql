/*==============================================================*/
/* DBMS name:      PostgreSQL 9.x                               */
/* Created on:     31/10/2025 09:09:08 a. m.                    */
/*==============================================================*/


drop index ALMECENES_PK;

drop table almecenes;

drop index SUCURSALES__CAJAS_FK;

drop index CAJAS_PK;

drop table cajas;

drop index CATEGORIAS_PK;

drop table categorias;

drop index CLIENTES__PUNTOS_FK;

drop index CLIENTES_PK;

drop table clientes;

drop index PRODUCTOS__CODIGOS_FK;

drop index CODIGO_DE_BARRAS_PK;

drop table codigo_de_barras;

drop index PROVEEDOR__COMPRA_FK;

drop index COMPRAS_PK;

drop table compras;

drop index PRODUCTOS__COMPRA_FK;

drop index COMPRA__DETCOMPRA_FK;

drop index COMPRAS_DETALLE_PK;

drop table compras_detalle;

drop index UNIDADCONVERSION_FK;

drop index UNIDADBASE_FK;

drop index CONVERSIONES_DE_UNIDAD_PK;

drop table conversiones_de_unidad;

drop index RELATIONSHIP_46_FK;

drop index CUENTAS_POR_COBRAR_PK;

drop table cuentas_por_cobrar;

drop index PROVEEDOR__CXP_FK;

drop index CUENTAS_POR_PAGAR_PK;

drop table cuentas_por_pagar;

drop index DESCUENTOS_PK;

drop table descuentos;

drop index JEFE__EMPLEADO_FK;

drop index EMPLEADOS_PK;

drop table empleados;

drop index FACTURAS_PK;

drop table facturas;

drop index FACTURAS__DETALLE_FK;

drop index PRODUCTO__FACTDETALLE_FK;

drop index FACTURAS_DETALLE_PK;

drop table facturas_detalle;

drop index FORMAS_DE_PAGO_PK;

drop table formas_de_pago;

drop index FACTURA__IMPUESTOS_FK;

drop index IMPUESTOS_PK;

drop table impuestos;

drop index COMPONENTE__PRODUCTO_FK;

drop index PRODUCTO__KIT_FK;

drop index KITS_DE_PRODUCTOS_PK;

drop table kits_de_productos;

drop index LISTA_DE_PRECIOS_PK;

drop table lista_de_precios;

drop index LOTES__PRODUCTO_FK;

drop index LOTES_DE_PRODUCTOS_PK;

drop table lotes_de_productos;

drop index PRODUCTO__MOVIMIENTO_FK;

drop index UBICACION__MOVSSTOCK_FK;

drop index MOVIMIENTOS_DE_STOCK_PK;

drop table movimientos_de_stock;

drop index CPP__PAGOSAPROVEEDOR_FK;

drop index FORMAPAGO__PAGOSPROVEEDOR_FK;

drop index PAGOS_A_PROVEEDORES_PK;

drop table pagos_a_proveedores;

drop index FORMAPAGO__PAGOSCLIENTE_FK;

drop index CXC__PAGOSCLIENTE_FK;

drop index PAGOS_DE_CLIENTES_PK;

drop table pagos_de_clientes;

drop index USUARIOS__PERMISOS_FK;

drop index ROLES__PERMISOS_FK;

drop index PERMISOS_PK;

drop table permisos;

drop index DESCUENTOS__PRECIOS_FK;

drop index LISTAS__PRECIOS_FK;

drop index PRODUCTOS__PRECIOS_FK;

drop index PRECIOS_DE_PRODUCTOS_PK;

drop table precios_de_productos;

drop index CLIENTES__LISTAS_FK;

drop index LISTA__CLIENTE_FK;

drop index PRECIOS_POR_CLIENTE_PK;

drop table precios_por_cliente;

drop index UDEMCOMPRA_FK;

drop index UDEMSTOCK_FK;

drop index UDEMVENTA_FK;

drop index CATEGORIAS__PRODUCTOS_FK;

drop index PRODUCTOS_PK;

drop table productos;

drop index PRODUCTOS__UBICACIONES_FK;

drop index UBICACIONES__PRODUCTOS_FK;

drop index PRODUCTOS_POR_UBICACION_PK;

drop table productos_por_ubicacion;

drop index PROVEEDORES_PK;

drop table proveedores;

drop index PUNTOS_DE_CLIENTES_PK;

drop table puntos_de_clientes;

drop index EMPLEADOS__RECEPCIONES_FK;

drop index RECEPCIONES_PK;

drop table recepciones;

drop index PRODUCTO__RECEPCION_FK;

drop index UBICACION__RECEPCION_FK;

drop index RECEPCIONES_DETALLE_FK;

drop index RECEPCIONES_DETALLE_PK;

drop table recepciones_detalle;

drop index CLIENTES__RECOMPENSAS_FK;

drop index RECOMPENSAS_PK;

drop table recompensas;

drop index ROLES_PK;

drop table roles;

drop index CAJA__SESIONES_FK;

drop index EMPLEADO__SESIONES_FK;

drop index SESIONES_DE_CAJA_PK;

drop table sesiones_de_caja;

drop index SUCURSALES_PK;

drop table sucursales;

drop index ALMACEN__UBICACIONES_FK;

drop index UBICACIONES_PK;

drop table ubicaciones;

drop index UNIDADES_DE_MEDIDA_PK;

drop table unidades_de_medida;

drop index USUARIOS_PK;

drop table usuarios;

drop index FACTURA__VENTAS_FK;

drop index DESCUENTO__VENTAS_FK;

drop index SESIONES__VENTAS_FK;

drop index CLIENTES__VENTAS_FK;

drop index VENTAS_PK;

drop table ventas;

drop index VENTAS__DETALLE_FK;

drop index DETVENTAS__PRODUCTOS_FK;

drop index VENTAS_DETALLE_PK;

drop table ventas_detalle;

drop domain ESTADOS_CAJA;

drop domain ESTADOS_CUENTAS;

drop domain ESTADOS_OPERS;

drop domain TIPO_DE_IMPUESTO;

drop domain TIPO_DE_UNIDAD;

drop domain TIPO_PRODUCTO;

/*==============================================================*/
/* Domain: ESTADOS_CAJA                                         */
/*==============================================================*/
create domain ESTADOS_CAJA as CHAR(10);

/*==============================================================*/
/* Domain: ESTADOS_CUENTAS                                      */
/*==============================================================*/
create domain ESTADOS_CUENTAS as CHAR(10);

/*==============================================================*/
/* Domain: ESTADOS_OPERS                                        */
/*==============================================================*/
create domain ESTADOS_OPERS as CHAR(10);

/*==============================================================*/
/* Domain: TIPO_DE_IMPUESTO                                     */
/*==============================================================*/
create domain TIPO_DE_IMPUESTO as CHAR(10);

/*==============================================================*/
/* Domain: TIPO_DE_UNIDAD                                       */
/*==============================================================*/
create domain TIPO_DE_UNIDAD as CHAR(10);

/*==============================================================*/
/* Domain: TIPO_PRODUCTO                                        */
/*==============================================================*/
create domain TIPO_PRODUCTO as CHAR(10);

/*==============================================================*/
/* Table: almecenes                                             */
/*==============================================================*/
create table almecenes (
   id_almacen           SERIAL               not null,
   nombre               VARCHAR(60)          null,
   direccion            TEXT                 null,
   activo               BOOL                 null,
   constraint PK_ALMECENES primary key (id_almacen)
);

/*==============================================================*/
/* Index: ALMECENES_PK                                          */
/*==============================================================*/
create unique index ALMECENES_PK on almecenes (
id_almacen
);

/*==============================================================*/
/* Table: cajas                                                 */
/*==============================================================*/
create table cajas (
   id_caja              SERIAL               not null,
   id_sucursal          INT4                 null,
   numero_caja          TEXT                 null,
   saldo_actual         NUMERIC(10,2)        null,
   attribute_136        ESTADOS_CAJA         null,
   constraint PK_CAJAS primary key (id_caja)
);

/*==============================================================*/
/* Index: CAJAS_PK                                              */
/*==============================================================*/
create unique index CAJAS_PK on cajas (
id_caja
);

/*==============================================================*/
/* Index: SUCURSALES__CAJAS_FK                                  */
/*==============================================================*/
create  index SUCURSALES__CAJAS_FK on cajas (
id_sucursal
);

/*==============================================================*/
/* Table: categorias                                            */
/*==============================================================*/
create table categorias (
   id_categoria         SERIAL               not null,
   nombre               VARCHAR(60)          null,
   descripcion          TEXT                 null,
   constraint PK_CATEGORIAS primary key (id_categoria)
);

/*==============================================================*/
/* Index: CATEGORIAS_PK                                         */
/*==============================================================*/
create unique index CATEGORIAS_PK on categorias (
id_categoria
);

/*==============================================================*/
/* Table: clientes                                              */
/*==============================================================*/
create table clientes (
   id_cliente           SERIAL               not null,
   id_punto             INT4                 null,
   nombre               VARCHAR(60)          null,
   correo               VARCHAR(100)         null,
   telefono             VARCHAR(20)          null,
   direccion            TEXT                 null,
   constraint PK_CLIENTES primary key (id_cliente)
);

/*==============================================================*/
/* Index: CLIENTES_PK                                           */
/*==============================================================*/
create unique index CLIENTES_PK on clientes (
id_cliente
);

/*==============================================================*/
/* Index: CLIENTES__PUNTOS_FK                                   */
/*==============================================================*/
create  index CLIENTES__PUNTOS_FK on clientes (
id_punto
);

/*==============================================================*/
/* Table: codigo_de_barras                                      */
/*==============================================================*/
create table codigo_de_barras (
   id_codigo            SERIAL               not null,
   id_producto          INT4                 null,
   codigo               VARCHAR(50)          null,
   activo               BOOL                 null,
   constraint PK_CODIGO_DE_BARRAS primary key (id_codigo)
);

/*==============================================================*/
/* Index: CODIGO_DE_BARRAS_PK                                   */
/*==============================================================*/
create unique index CODIGO_DE_BARRAS_PK on codigo_de_barras (
id_codigo
);

/*==============================================================*/
/* Index: PRODUCTOS__CODIGOS_FK                                 */
/*==============================================================*/
create  index PRODUCTOS__CODIGOS_FK on codigo_de_barras (
id_producto
);

/*==============================================================*/
/* Table: compras                                               */
/*==============================================================*/
create table compras (
   id_compra            SERIAL               not null,
   id_proveedor         INT4                 null,
   fecha                DATE                 not null,
   cm_importe           NUMERIC(10,2)        null,
   cm_descuento         NUMERIC(10,2)        null,
   cm_total             NUMERIC(10,2)        null,
   constraint PK_COMPRAS primary key (id_compra)
);

/*==============================================================*/
/* Index: COMPRAS_PK                                            */
/*==============================================================*/
create unique index COMPRAS_PK on compras (
id_compra
);

/*==============================================================*/
/* Index: PROVEEDOR__COMPRA_FK                                  */
/*==============================================================*/
create  index PROVEEDOR__COMPRA_FK on compras (
id_proveedor
);

/*==============================================================*/
/* Table: compras_detalle                                       */
/*==============================================================*/
create table compras_detalle (
   id_compra_detalle    SERIAL               not null,
   id_compra            INT4                 null,
   id_producto          INT4                 null,
   cantidad             NUMERIC(10,4)        null,
   dc_precio            NUMERIC(10,2)        null,
   dc_importe           NUMERIC(10,2)        null,
   dc_descuento         NUMERIC(10,2)        null,
   constraint PK_COMPRAS_DETALLE primary key (id_compra_detalle)
);

/*==============================================================*/
/* Index: COMPRAS_DETALLE_PK                                    */
/*==============================================================*/
create unique index COMPRAS_DETALLE_PK on compras_detalle (
id_compra_detalle
);

/*==============================================================*/
/* Index: COMPRA__DETCOMPRA_FK                                  */
/*==============================================================*/
create  index COMPRA__DETCOMPRA_FK on compras_detalle (
id_compra
);

/*==============================================================*/
/* Index: PRODUCTOS__COMPRA_FK                                  */
/*==============================================================*/
create  index PRODUCTOS__COMPRA_FK on compras_detalle (
id_producto
);

/*==============================================================*/
/* Table: conversiones_de_unidad                                */
/*==============================================================*/
create table conversiones_de_unidad (
   id_conversion        SERIAL               not null,
   id_unidad            INT4                 null,
   uni_id_unidad        INT4                 null,
   factor               NUMERIC(10,4)        null,
   constraint PK_CONVERSIONES_DE_UNIDAD primary key (id_conversion)
);

/*==============================================================*/
/* Index: CONVERSIONES_DE_UNIDAD_PK                             */
/*==============================================================*/
create unique index CONVERSIONES_DE_UNIDAD_PK on conversiones_de_unidad (
id_conversion
);

/*==============================================================*/
/* Index: UNIDADBASE_FK                                         */
/*==============================================================*/
create  index UNIDADBASE_FK on conversiones_de_unidad (
id_unidad
);

/*==============================================================*/
/* Index: UNIDADCONVERSION_FK                                   */
/*==============================================================*/
create  index UNIDADCONVERSION_FK on conversiones_de_unidad (
uni_id_unidad
);

/*==============================================================*/
/* Table: cuentas_por_cobrar                                    */
/*==============================================================*/
create table cuentas_por_cobrar (
   id_cxc               SERIAL               not null,
   id_cliente           INT4                 null,
   fecha_vencimiento    DATE                 null,
   monto                NUMERIC(10,2)        null,
   saldo                NUMERIC(12,2)        null,
   estado_cxc           ESTADOS_CUENTAS      not null,
   constraint PK_CUENTAS_POR_COBRAR primary key (id_cxc)
);

/*==============================================================*/
/* Index: CUENTAS_POR_COBRAR_PK                                 */
/*==============================================================*/
create unique index CUENTAS_POR_COBRAR_PK on cuentas_por_cobrar (
id_cxc
);

/*==============================================================*/
/* Index: RELATIONSHIP_46_FK                                    */
/*==============================================================*/
create  index RELATIONSHIP_46_FK on cuentas_por_cobrar (
id_cliente
);

/*==============================================================*/
/* Table: cuentas_por_pagar                                     */
/*==============================================================*/
create table cuentas_por_pagar (
   id_cxp               SERIAL               not null,
   id_proveedor         INT4                 null,
   fecha_vencimiento    DATE                 null,
   monto                NUMERIC(10,2)        null,
   saldo                NUMERIC(12,2)        null,
   estado_cxp           ESTADOS_CUENTAS      not null,
   constraint PK_CUENTAS_POR_PAGAR primary key (id_cxp)
);

/*==============================================================*/
/* Index: CUENTAS_POR_PAGAR_PK                                  */
/*==============================================================*/
create unique index CUENTAS_POR_PAGAR_PK on cuentas_por_pagar (
id_cxp
);

/*==============================================================*/
/* Index: PROVEEDOR__CXP_FK                                     */
/*==============================================================*/
create  index PROVEEDOR__CXP_FK on cuentas_por_pagar (
id_proveedor
);

/*==============================================================*/
/* Table: descuentos                                            */
/*==============================================================*/
create table descuentos (
   id_descuento         SERIAL               not null,
   nombre               VARCHAR(60)          null,
   valor                NUMERIC(5,2)         null,
   es_porcentaje        BOOL                 null,
   fecha_inicio         DATE                 null,
   fecha_fin            DATE                 null,
   activo               BOOL                 null,
   tipo_descuento       CHAR(10)             null,
   constraint PK_DESCUENTOS primary key (id_descuento)
);

/*==============================================================*/
/* Index: DESCUENTOS_PK                                         */
/*==============================================================*/
create unique index DESCUENTOS_PK on descuentos (
id_descuento
);

/*==============================================================*/
/* Table: empleados                                             */
/*==============================================================*/
create table empleados (
   id_empleado          SERIAL               not null,
   id_empleado_jefe     INT4                 null,
   nombre               VARCHAR(60)          null,
   correo               VARCHAR(100)         null,
   puesto               VARCHAR(50)          null,
   activo               BOOL                 null,
   constraint PK_EMPLEADOS primary key (id_empleado)
);

/*==============================================================*/
/* Index: EMPLEADOS_PK                                          */
/*==============================================================*/
create unique index EMPLEADOS_PK on empleados (
id_empleado
);

/*==============================================================*/
/* Index: JEFE__EMPLEADO_FK                                     */
/*==============================================================*/
create  index JEFE__EMPLEADO_FK on empleados (
id_empleado_jefe
);

/*==============================================================*/
/* Table: facturas                                              */
/*==============================================================*/
create table facturas (
   id_factura           SERIAL               not null,
   fecha_emision        DATE                 null,
   folio                VARCHAR(50)          null,
   metodo_pago          VARCHAR(20)          null,
   forma_pago           VARCHAR(50)          null,
   moneda               VARCHAR(10)          null,
   subtotal             NUMERIC(10,2)        null,
   impuestos            NUMERIC(10,2)        null,
   cm_importe           NUMERIC(10,2)        null,
   estado               ESTADOS_OPERS        not null,
   constraint PK_FACTURAS primary key (id_factura)
);

/*==============================================================*/
/* Index: FACTURAS_PK                                           */
/*==============================================================*/
create unique index FACTURAS_PK on facturas (
id_factura
);

/*==============================================================*/
/* Table: facturas_detalle                                      */
/*==============================================================*/
create table facturas_detalle (
   id_factura_detalle   SERIAL               not null,
   id_producto          INT4                 null,
   id_factura           INT4                 null,
   fecha_caducidad      DATE                 null,
   cantidad             NUMERIC(10,4)        null,
   constraint PK_FACTURAS_DETALLE primary key (id_factura_detalle)
);

/*==============================================================*/
/* Index: FACTURAS_DETALLE_PK                                   */
/*==============================================================*/
create unique index FACTURAS_DETALLE_PK on facturas_detalle (
id_factura_detalle
);

/*==============================================================*/
/* Index: PRODUCTO__FACTDETALLE_FK                              */
/*==============================================================*/
create  index PRODUCTO__FACTDETALLE_FK on facturas_detalle (
id_producto
);

/*==============================================================*/
/* Index: FACTURAS__DETALLE_FK                                  */
/*==============================================================*/
create  index FACTURAS__DETALLE_FK on facturas_detalle (
id_factura
);

/*==============================================================*/
/* Table: formas_de_pago                                        */
/*==============================================================*/
create table formas_de_pago (
   id_forma_pago        SERIAL               not null,
   nombre               VARCHAR(60)          null,
   descripcion          TEXT                 null,
   constraint PK_FORMAS_DE_PAGO primary key (id_forma_pago)
);

/*==============================================================*/
/* Index: FORMAS_DE_PAGO_PK                                     */
/*==============================================================*/
create unique index FORMAS_DE_PAGO_PK on formas_de_pago (
id_forma_pago
);

/*==============================================================*/
/* Table: impuestos                                             */
/*==============================================================*/
create table impuestos (
   id_impuesto          SERIAL               not null,
   id_factura           INT4                 null,
   tasa                 NUMERIC(5,2)         null,
   monto                NUMERIC(10,2)        null,
   tipo_impuesto        TIPO_DE_IMPUESTO     null,
   constraint PK_IMPUESTOS primary key (id_impuesto)
);

/*==============================================================*/
/* Index: IMPUESTOS_PK                                          */
/*==============================================================*/
create unique index IMPUESTOS_PK on impuestos (
id_impuesto
);

/*==============================================================*/
/* Index: FACTURA__IMPUESTOS_FK                                 */
/*==============================================================*/
create  index FACTURA__IMPUESTOS_FK on impuestos (
id_factura
);

/*==============================================================*/
/* Table: kits_de_productos                                     */
/*==============================================================*/
create table kits_de_productos (
   id_kit_producto      SERIAL               not null,
   id_producto_kit      INT4                 null,
   id_producto          INT4                 null,
   cantidad             NUMERIC(10,4)        null,
   constraint PK_KITS_DE_PRODUCTOS primary key (id_kit_producto)
);

/*==============================================================*/
/* Index: KITS_DE_PRODUCTOS_PK                                  */
/*==============================================================*/
create unique index KITS_DE_PRODUCTOS_PK on kits_de_productos (
id_kit_producto
);

/*==============================================================*/
/* Index: PRODUCTO__KIT_FK                                      */
/*==============================================================*/
create  index PRODUCTO__KIT_FK on kits_de_productos (
id_producto
);

/*==============================================================*/
/* Index: COMPONENTE__PRODUCTO_FK                               */
/*==============================================================*/
create  index COMPONENTE__PRODUCTO_FK on kits_de_productos (
id_producto_kit
);

/*==============================================================*/
/* Table: lista_de_precios                                      */
/*==============================================================*/
create table lista_de_precios (
   id_lista             SERIAL               not null,
   nombre               VARCHAR(60)          null,
   descripcion          TEXT                 null,
   fecha_inicio         DATE                 null,
   fecha_fin            DATE                 null,
   activa               BOOL                 null,
   constraint PK_LISTA_DE_PRECIOS primary key (id_lista)
);

/*==============================================================*/
/* Index: LISTA_DE_PRECIOS_PK                                   */
/*==============================================================*/
create unique index LISTA_DE_PRECIOS_PK on lista_de_precios (
id_lista
);

/*==============================================================*/
/* Table: lotes_de_productos                                    */
/*==============================================================*/
create table lotes_de_productos (
   id_lote              SERIAL               not null,
   id_producto          INT4                 null,
   codigo_lote          VARCHAR(50)          null,
   fecha_ingreso        DATE                 null,
   fecha_caducidad      DATE                 null,
   cantidad             NUMERIC(10,4)        null,
   constraint PK_LOTES_DE_PRODUCTOS primary key (id_lote)
);

/*==============================================================*/
/* Index: LOTES_DE_PRODUCTOS_PK                                 */
/*==============================================================*/
create unique index LOTES_DE_PRODUCTOS_PK on lotes_de_productos (
id_lote
);

/*==============================================================*/
/* Index: LOTES__PRODUCTO_FK                                    */
/*==============================================================*/
create  index LOTES__PRODUCTO_FK on lotes_de_productos (
id_producto
);

/*==============================================================*/
/* Table: movimientos_de_stock                                  */
/*==============================================================*/
create table movimientos_de_stock (
   id_movimiento        SERIAL               not null,
   id_ubicacion         INT4                 null,
   id_producto          INT4                 null,
   cantidad             NUMERIC(10,4)        null,
   fecha                DATE                 null,
   motivo               TEXT                 null,
   referencia           TEXT                 null,
   tipo_mov             CHAR(10)             null,
   constraint PK_MOVIMIENTOS_DE_STOCK primary key (id_movimiento)
);

/*==============================================================*/
/* Index: MOVIMIENTOS_DE_STOCK_PK                               */
/*==============================================================*/
create unique index MOVIMIENTOS_DE_STOCK_PK on movimientos_de_stock (
id_movimiento
);

/*==============================================================*/
/* Index: UBICACION__MOVSSTOCK_FK                               */
/*==============================================================*/
create  index UBICACION__MOVSSTOCK_FK on movimientos_de_stock (
id_ubicacion
);

/*==============================================================*/
/* Index: PRODUCTO__MOVIMIENTO_FK                               */
/*==============================================================*/
create  index PRODUCTO__MOVIMIENTO_FK on movimientos_de_stock (
id_producto
);

/*==============================================================*/
/* Table: pagos_a_proveedores                                   */
/*==============================================================*/
create table pagos_a_proveedores (
   id_pago_proveedor    SERIAL               not null,
   id_forma_pago        INT4                 null,
   id_cxp               INT4                 null,
   fecha                DATE                 null,
   monto                NUMERIC(10,2)        null,
   referencia           TEXT                 null,
   constraint PK_PAGOS_A_PROVEEDORES primary key (id_pago_proveedor)
);

/*==============================================================*/
/* Index: PAGOS_A_PROVEEDORES_PK                                */
/*==============================================================*/
create unique index PAGOS_A_PROVEEDORES_PK on pagos_a_proveedores (
id_pago_proveedor
);

/*==============================================================*/
/* Index: FORMAPAGO__PAGOSPROVEEDOR_FK                          */
/*==============================================================*/
create  index FORMAPAGO__PAGOSPROVEEDOR_FK on pagos_a_proveedores (
id_forma_pago
);

/*==============================================================*/
/* Index: CPP__PAGOSAPROVEEDOR_FK                               */
/*==============================================================*/
create  index CPP__PAGOSAPROVEEDOR_FK on pagos_a_proveedores (
id_cxp
);

/*==============================================================*/
/* Table: pagos_de_clientes                                     */
/*==============================================================*/
create table pagos_de_clientes (
   id_pago_cliente      SERIAL               not null,
   id_cxc               INT4                 null,
   id_forma_pago        INT4                 null,
   fecha                DATE                 null,
   monto                NUMERIC(10,2)        null,
   referencia           TEXT                 null,
   constraint PK_PAGOS_DE_CLIENTES primary key (id_pago_cliente)
);

/*==============================================================*/
/* Index: PAGOS_DE_CLIENTES_PK                                  */
/*==============================================================*/
create unique index PAGOS_DE_CLIENTES_PK on pagos_de_clientes (
id_pago_cliente
);

/*==============================================================*/
/* Index: CXC__PAGOSCLIENTE_FK                                  */
/*==============================================================*/
create  index CXC__PAGOSCLIENTE_FK on pagos_de_clientes (
id_cxc
);

/*==============================================================*/
/* Index: FORMAPAGO__PAGOSCLIENTE_FK                            */
/*==============================================================*/
create  index FORMAPAGO__PAGOSCLIENTE_FK on pagos_de_clientes (
id_forma_pago
);

/*==============================================================*/
/* Table: permisos                                              */
/*==============================================================*/
create table permisos (
   id_permiso           SERIAL               not null,
   id_usuario           INT4                 null,
   id_rol               INT4                 null,
   read                 BOOL                 null,
   write                BOOL                 null,
   delete               BOOL                 null,
   "create"             BOOL                 null,
   constraint PK_PERMISOS primary key (id_permiso)
);

/*==============================================================*/
/* Index: PERMISOS_PK                                           */
/*==============================================================*/
create unique index PERMISOS_PK on permisos (
id_permiso
);

/*==============================================================*/
/* Index: ROLES__PERMISOS_FK                                    */
/*==============================================================*/
create  index ROLES__PERMISOS_FK on permisos (
id_rol
);

/*==============================================================*/
/* Index: USUARIOS__PERMISOS_FK                                 */
/*==============================================================*/
create  index USUARIOS__PERMISOS_FK on permisos (
id_usuario
);

/*==============================================================*/
/* Table: precios_de_productos                                  */
/*==============================================================*/
create table precios_de_productos (
   id_precio            SERIAL               not null,
   id_producto          INT4                 null,
   id_lista             INT4                 null,
   id_descuento         INT4                 null,
   precio               NUMERIC(10,2)        null,
   descuento            NUMERIC(10,2)        null,
   fecha_asignacion     DATE                 null,
   constraint PK_PRECIOS_DE_PRODUCTOS primary key (id_precio)
);

/*==============================================================*/
/* Index: PRECIOS_DE_PRODUCTOS_PK                               */
/*==============================================================*/
create unique index PRECIOS_DE_PRODUCTOS_PK on precios_de_productos (
id_precio
);

/*==============================================================*/
/* Index: PRODUCTOS__PRECIOS_FK                                 */
/*==============================================================*/
create  index PRODUCTOS__PRECIOS_FK on precios_de_productos (
id_producto
);

/*==============================================================*/
/* Index: LISTAS__PRECIOS_FK                                    */
/*==============================================================*/
create  index LISTAS__PRECIOS_FK on precios_de_productos (
id_lista
);

/*==============================================================*/
/* Index: DESCUENTOS__PRECIOS_FK                                */
/*==============================================================*/
create  index DESCUENTOS__PRECIOS_FK on precios_de_productos (
id_descuento
);

/*==============================================================*/
/* Table: precios_por_cliente                                   */
/*==============================================================*/
create table precios_por_cliente (
   id_cliente_lista     SERIAL               not null,
   id_lista             INT4                 null,
   id_cliente           INT4                 null,
   precio               NUMERIC(10,2)        null,
   descuento            NUMERIC(10,2)        null,
   fecha_asignacion     DATE                 null,
   constraint PK_PRECIOS_POR_CLIENTE primary key (id_cliente_lista)
);

/*==============================================================*/
/* Index: PRECIOS_POR_CLIENTE_PK                                */
/*==============================================================*/
create unique index PRECIOS_POR_CLIENTE_PK on precios_por_cliente (
id_cliente_lista
);

/*==============================================================*/
/* Index: LISTA__CLIENTE_FK                                     */
/*==============================================================*/
create  index LISTA__CLIENTE_FK on precios_por_cliente (
id_lista
);

/*==============================================================*/
/* Index: CLIENTES__LISTAS_FK                                   */
/*==============================================================*/
create  index CLIENTES__LISTAS_FK on precios_por_cliente (
id_cliente
);

/*==============================================================*/
/* Table: productos                                             */
/*==============================================================*/
create table productos (
   id_producto          SERIAL               not null,
   id_categoria         INT4                 null,
   id_unidad_stock      INT4                 null,
   id_unidad_venta      INT4                 null,
   id_unidad_compra     INT4                 null,
   nombre               VARCHAR(60)          null,
   descripcion          TEXT                 null,
   codigo               VARCHAR(50)          null,
   precio               NUMERIC(10,2)        null,
   tipo_producto        TIPO_PRODUCTO        null,
   es_kit               BOOL                 null,
   activo               BOOL                 null,
   costo                NUMERIC(10,2)        null,
   stock                NUMERIC(10,4)        null,
   constraint PK_PRODUCTOS primary key (id_producto)
);

/*==============================================================*/
/* Index: PRODUCTOS_PK                                          */
/*==============================================================*/
create unique index PRODUCTOS_PK on productos (
id_producto
);

/*==============================================================*/
/* Index: CATEGORIAS__PRODUCTOS_FK                              */
/*==============================================================*/
create  index CATEGORIAS__PRODUCTOS_FK on productos (
id_categoria
);

/*==============================================================*/
/* Index: UDEMVENTA_FK                                          */
/*==============================================================*/
create  index UDEMVENTA_FK on productos (
id_unidad_stock
);

/*==============================================================*/
/* Index: UDEMSTOCK_FK                                          */
/*==============================================================*/
create  index UDEMSTOCK_FK on productos (
id_unidad_venta
);

/*==============================================================*/
/* Index: UDEMCOMPRA_FK                                         */
/*==============================================================*/
create  index UDEMCOMPRA_FK on productos (
id_unidad_compra
);

/*==============================================================*/
/* Table: productos_por_ubicacion                               */
/*==============================================================*/
create table productos_por_ubicacion (
   id_prodxubic         SERIAL               not null,
   id_ubicacion         INT4                 null,
   id_producto          INT4                 null,
   stock                NUMERIC(10,4)        null,
   constraint PK_PRODUCTOS_POR_UBICACION primary key (id_prodxubic)
);

/*==============================================================*/
/* Index: PRODUCTOS_POR_UBICACION_PK                            */
/*==============================================================*/
create unique index PRODUCTOS_POR_UBICACION_PK on productos_por_ubicacion (
id_prodxubic
);

/*==============================================================*/
/* Index: UBICACIONES__PRODUCTOS_FK                             */
/*==============================================================*/
create  index UBICACIONES__PRODUCTOS_FK on productos_por_ubicacion (
id_ubicacion
);

/*==============================================================*/
/* Index: PRODUCTOS__UBICACIONES_FK                             */
/*==============================================================*/
create  index PRODUCTOS__UBICACIONES_FK on productos_por_ubicacion (
id_producto
);

/*==============================================================*/
/* Table: proveedores                                           */
/*==============================================================*/
create table proveedores (
   id_proveedor         SERIAL               not null,
   nombre               VARCHAR(60)          null,
   contacto             VARCHAR(100)         null,
   telefono             VARCHAR(20)          null,
   correo               VARCHAR(100)         null,
   direccion            TEXT                 null,
   activo               BOOL                 null,
   constraint PK_PROVEEDORES primary key (id_proveedor)
);

/*==============================================================*/
/* Index: PROVEEDORES_PK                                        */
/*==============================================================*/
create unique index PROVEEDORES_PK on proveedores (
id_proveedor
);

/*==============================================================*/
/* Table: puntos_de_clientes                                    */
/*==============================================================*/
create table puntos_de_clientes (
   id_punto             SERIAL               not null,
   fecha                DATE                 null,
   puntos               INT4                 null,
   referencia           TEXT                 null,
   tipo_puntos          CHAR(10)             null,
   constraint PK_PUNTOS_DE_CLIENTES primary key (id_punto)
);

/*==============================================================*/
/* Index: PUNTOS_DE_CLIENTES_PK                                 */
/*==============================================================*/
create unique index PUNTOS_DE_CLIENTES_PK on puntos_de_clientes (
id_punto
);

/*==============================================================*/
/* Table: recepciones                                           */
/*==============================================================*/
create table recepciones (
   id_recepcion         SERIAL               not null,
   id_empleado          INT4                 null,
   fecha                DATE                 null,
   recibido_por         INT4                 null,
   observaciones        TEXT                 null,
   constraint PK_RECEPCIONES primary key (id_recepcion)
);

/*==============================================================*/
/* Index: RECEPCIONES_PK                                        */
/*==============================================================*/
create unique index RECEPCIONES_PK on recepciones (
id_recepcion
);

/*==============================================================*/
/* Index: EMPLEADOS__RECEPCIONES_FK                             */
/*==============================================================*/
create  index EMPLEADOS__RECEPCIONES_FK on recepciones (
id_empleado
);

/*==============================================================*/
/* Table: recepciones_detalle                                   */
/*==============================================================*/
create table recepciones_detalle (
   id_detallee          SERIAL               not null,
   id_recepcion         INT4                 null,
   id_ubicacion         INT4                 null,
   id_producto          INT4                 null,
   codigo_lote          VARCHAR(50)          null,
   fecha_caducidad      DATE                 null,
   cantidad             NUMERIC(10,4)        null,
   constraint PK_RECEPCIONES_DETALLE primary key (id_detallee)
);

/*==============================================================*/
/* Index: RECEPCIONES_DETALLE_PK                                */
/*==============================================================*/
create unique index RECEPCIONES_DETALLE_PK on recepciones_detalle (
id_detallee
);

/*==============================================================*/
/* Index: RECEPCIONES_DETALLE_FK                                */
/*==============================================================*/
create  index RECEPCIONES_DETALLE_FK on recepciones_detalle (
id_recepcion
);

/*==============================================================*/
/* Index: UBICACION__RECEPCION_FK                               */
/*==============================================================*/
create  index UBICACION__RECEPCION_FK on recepciones_detalle (
id_ubicacion
);

/*==============================================================*/
/* Index: PRODUCTO__RECEPCION_FK                                */
/*==============================================================*/
create  index PRODUCTO__RECEPCION_FK on recepciones_detalle (
id_producto
);

/*==============================================================*/
/* Table: recompensas                                           */
/*==============================================================*/
create table recompensas (
   id_recompensa        SERIAL               not null,
   id_cliente           INT4                 null,
   nombre               VARCHAR(60)          null,
   puntos_requeridos    INT4                 null,
   descripcion          TEXT                 null,
   activo               BOOL                 null,
   constraint PK_RECOMPENSAS primary key (id_recompensa)
);

/*==============================================================*/
/* Index: RECOMPENSAS_PK                                        */
/*==============================================================*/
create unique index RECOMPENSAS_PK on recompensas (
id_recompensa
);

/*==============================================================*/
/* Index: CLIENTES__RECOMPENSAS_FK                              */
/*==============================================================*/
create  index CLIENTES__RECOMPENSAS_FK on recompensas (
id_cliente
);

/*==============================================================*/
/* Table: roles                                                 */
/*==============================================================*/
create table roles (
   id_rol               SERIAL               not null,
   nombre               VARCHAR(60)          null,
   constraint PK_ROLES primary key (id_rol)
);

/*==============================================================*/
/* Index: ROLES_PK                                              */
/*==============================================================*/
create unique index ROLES_PK on roles (
id_rol
);

/*==============================================================*/
/* Table: sesiones_de_caja                                      */
/*==============================================================*/
create table sesiones_de_caja (
   id_sesion            SERIAL               not null,
   id_empleado          INT4                 null,
   id_caja              INT4                 null,
   fecha_inicio         DATE                 null,
   fecha_fin            DATE                 null,
   monto_inicial        NUMERIC(10,2)        null,
   monto_final          NUMERIC(10,2)        null,
   total_ventas         NUMERIC(10,2)        null,
   diferencia           NUMERIC(10,2)        null,
   observaciones        TEXT                 null,
   constraint PK_SESIONES_DE_CAJA primary key (id_sesion)
);

/*==============================================================*/
/* Index: SESIONES_DE_CAJA_PK                                   */
/*==============================================================*/
create unique index SESIONES_DE_CAJA_PK on sesiones_de_caja (
id_sesion
);

/*==============================================================*/
/* Index: EMPLEADO__SESIONES_FK                                 */
/*==============================================================*/
create  index EMPLEADO__SESIONES_FK on sesiones_de_caja (
id_empleado
);

/*==============================================================*/
/* Index: CAJA__SESIONES_FK                                     */
/*==============================================================*/
create  index CAJA__SESIONES_FK on sesiones_de_caja (
id_caja
);

/*==============================================================*/
/* Table: sucursales                                            */
/*==============================================================*/
create table sucursales (
   id_sucursal          SERIAL               not null,
   nombre               VARCHAR(60)          null,
   direccion            TEXT                 null,
   ciudad               TEXT                 null,
   codigo_postal        TEXT                 null,
   constraint PK_SUCURSALES primary key (id_sucursal)
);

/*==============================================================*/
/* Index: SUCURSALES_PK                                         */
/*==============================================================*/
create unique index SUCURSALES_PK on sucursales (
id_sucursal
);

/*==============================================================*/
/* Table: ubicaciones                                           */
/*==============================================================*/
create table ubicaciones (
   id_ubicacion         SERIAL               not null,
   id_almacen           INT4                 null,
   codigo               VARCHAR(50)          null,
   descripcion          TEXT                 null,
   constraint PK_UBICACIONES primary key (id_ubicacion)
);

/*==============================================================*/
/* Index: UBICACIONES_PK                                        */
/*==============================================================*/
create unique index UBICACIONES_PK on ubicaciones (
id_ubicacion
);

/*==============================================================*/
/* Index: ALMACEN__UBICACIONES_FK                               */
/*==============================================================*/
create  index ALMACEN__UBICACIONES_FK on ubicaciones (
id_almacen
);

/*==============================================================*/
/* Table: unidades_de_medida                                    */
/*==============================================================*/
create table unidades_de_medida (
   id_unidad            SERIAL               not null,
   nombre               VARCHAR(60)          null,
   abreviatura          VARCHAR(10)          null,
   activo               BOOL                 null,
   tipo_unidad          TIPO_DE_UNIDAD       null,
   constraint PK_UNIDADES_DE_MEDIDA primary key (id_unidad)
);

/*==============================================================*/
/* Index: UNIDADES_DE_MEDIDA_PK                                 */
/*==============================================================*/
create unique index UNIDADES_DE_MEDIDA_PK on unidades_de_medida (
id_unidad
);

/*==============================================================*/
/* Table: usuarios                                              */
/*==============================================================*/
create table usuarios (
   id_usuario           SERIAL               not null,
   usuario              VARCHAR(20)          null,
   nombre               VARCHAR(60)          null,
   password             VARCHAR(20)          null,
   constraint PK_USUARIOS primary key (id_usuario)
);

/*==============================================================*/
/* Index: USUARIOS_PK                                           */
/*==============================================================*/
create unique index USUARIOS_PK on usuarios (
id_usuario
);

/*==============================================================*/
/* Table: ventas                                                */
/*==============================================================*/
create table ventas (
   id_venta             SERIAL               not null,
   id_cliente           INT4                 null,
   id_sesion            INT4                 null,
   id_descuento         INT4                 null,
   id_factura           INT4                 null,
   fecha                DATE                 null,
   subtotal             NUMERIC(10,2)        null,
   descuento            NUMERIC(10,2)        null,
   cm_importe           NUMERIC(10,2)        null,
   estado               ESTADOS_OPERS        not null,
   constraint PK_VENTAS primary key (id_venta)
);

/*==============================================================*/
/* Index: VENTAS_PK                                             */
/*==============================================================*/
create unique index VENTAS_PK on ventas (
id_venta
);

/*==============================================================*/
/* Index: CLIENTES__VENTAS_FK                                   */
/*==============================================================*/
create  index CLIENTES__VENTAS_FK on ventas (
id_cliente
);

/*==============================================================*/
/* Index: SESIONES__VENTAS_FK                                   */
/*==============================================================*/
create  index SESIONES__VENTAS_FK on ventas (
id_sesion
);

/*==============================================================*/
/* Index: DESCUENTO__VENTAS_FK                                  */
/*==============================================================*/
create  index DESCUENTO__VENTAS_FK on ventas (
id_descuento
);

/*==============================================================*/
/* Index: FACTURA__VENTAS_FK                                    */
/*==============================================================*/
create  index FACTURA__VENTAS_FK on ventas (
id_factura
);

/*==============================================================*/
/* Table: ventas_detalle                                        */
/*==============================================================*/
create table ventas_detalle (
   id_detalle           SERIAL               not null,
   id_producto          INT4                 null,
   id_venta             INT4                 null,
   cantidad             NUMERIC(10,4)        null,
   precio_unitario      NUMERIC(10,2)        null,
   descuento            NUMERIC(10,2)        null,
   dc_importe           NUMERIC(10,2)        null,
   constraint PK_VENTAS_DETALLE primary key (id_detalle)
);

/*==============================================================*/
/* Index: VENTAS_DETALLE_PK                                     */
/*==============================================================*/
create unique index VENTAS_DETALLE_PK on ventas_detalle (
id_detalle
);

/*==============================================================*/
/* Index: DETVENTAS__PRODUCTOS_FK                               */
/*==============================================================*/
create  index DETVENTAS__PRODUCTOS_FK on ventas_detalle (
id_producto
);

/*==============================================================*/
/* Index: VENTAS__DETALLE_FK                                    */
/*==============================================================*/
create  index VENTAS__DETALLE_FK on ventas_detalle (
id_venta
);

alter table cajas
   add constraint FK_CAJAS_SUCURSALE_SUCURSAL foreign key (id_sucursal)
      references sucursales (id_sucursal)
      on delete restrict on update restrict;

alter table clientes
   add constraint FK_CLIENTES_CLIENTES__PUNTOS_D foreign key (id_punto)
      references puntos_de_clientes (id_punto)
      on delete restrict on update restrict;

alter table codigo_de_barras
   add constraint FK_CODIGO_D_PRODUCTOS_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table compras
   add constraint FK_COMPRAS_PROVEEDOR_PROVEEDO foreign key (id_proveedor)
      references proveedores (id_proveedor)
      on delete restrict on update restrict;

alter table compras_detalle
   add constraint FK_COMPRAS__COMPRA__D_COMPRAS foreign key (id_compra)
      references compras (id_compra)
      on delete restrict on update restrict;

alter table compras_detalle
   add constraint FK_COMPRAS__PRODUCTOS_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table conversiones_de_unidad
   add constraint FK_CONVERSI_UNIDADBAS_UNIDADES foreign key (id_unidad)
      references unidades_de_medida (id_unidad)
      on delete restrict on update restrict;

alter table conversiones_de_unidad
   add constraint FK_CONVERSI_UNIDADCON_UNIDADES foreign key (uni_id_unidad)
      references unidades_de_medida (id_unidad)
      on delete restrict on update restrict;

alter table cuentas_por_cobrar
   add constraint FK_CUENTAS__RELATIONS_CLIENTES foreign key (id_cliente)
      references clientes (id_cliente)
      on delete restrict on update restrict;

alter table cuentas_por_pagar
   add constraint FK_CUENTAS__PROVEEDOR_PROVEEDO foreign key (id_proveedor)
      references proveedores (id_proveedor)
      on delete restrict on update restrict;

alter table empleados
   add constraint FK_EMPLEADO_JEFE__EMP_EMPLEADO foreign key (id_empleado_jefe)
      references empleados (id_empleado)
      on delete restrict on update restrict;

alter table facturas_detalle
   add constraint FK_FACTURAS_FACTURAS__FACTURAS foreign key (id_factura)
      references facturas (id_factura)
      on delete restrict on update restrict;

alter table facturas_detalle
   add constraint FK_FACTURAS_PRODUCTO__PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table impuestos
   add constraint FK_IMPUESTO_FACTURA___FACTURAS foreign key (id_factura)
      references facturas (id_factura)
      on delete restrict on update restrict;

alter table kits_de_productos
   add constraint FK_KITS_DE__COMPONENT_PRODUCTO foreign key (id_producto_kit)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table kits_de_productos
   add constraint FK_KITS_DE__PRODUCTO__PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table lotes_de_productos
   add constraint FK_LOTES_DE_LOTES__PR_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table movimientos_de_stock
   add constraint FK_MOVIMIEN_PRODUCTO__PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table movimientos_de_stock
   add constraint FK_MOVIMIEN_UBICACION_UBICACIO foreign key (id_ubicacion)
      references ubicaciones (id_ubicacion)
      on delete restrict on update restrict;

alter table pagos_a_proveedores
   add constraint FK_PAGOS_A__CPP__PAGO_CUENTAS_ foreign key (id_cxp)
      references cuentas_por_pagar (id_cxp)
      on delete restrict on update restrict;

alter table pagos_a_proveedores
   add constraint FK_PAGOS_A__FORMAPAGO_FORMAS_D foreign key (id_forma_pago)
      references formas_de_pago (id_forma_pago)
      on delete restrict on update restrict;

alter table pagos_de_clientes
   add constraint FK_PAGOS_DE_CXC__PAGO_CUENTAS_ foreign key (id_cxc)
      references cuentas_por_cobrar (id_cxc)
      on delete restrict on update restrict;

alter table pagos_de_clientes
   add constraint FK_PAGOS_DE_FORMAPAGO_FORMAS_D foreign key (id_forma_pago)
      references formas_de_pago (id_forma_pago)
      on delete restrict on update restrict;

alter table permisos
   add constraint FK_PERMISOS_ROLES__PE_ROLES foreign key (id_rol)
      references roles (id_rol)
      on delete restrict on update restrict;

alter table permisos
   add constraint FK_PERMISOS_USUARIOS__USUARIOS foreign key (id_usuario)
      references usuarios (id_usuario)
      on delete restrict on update restrict;

alter table precios_de_productos
   add constraint FK_PRECIOS__DESCUENTO_DESCUENT foreign key (id_descuento)
      references descuentos (id_descuento)
      on delete restrict on update restrict;

alter table precios_de_productos
   add constraint FK_PRECIOS__LISTAS__P_LISTA_DE foreign key (id_lista)
      references lista_de_precios (id_lista)
      on delete restrict on update restrict;

alter table precios_de_productos
   add constraint FK_PRECIOS__PRODUCTOS_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table precios_por_cliente
   add constraint FK_PRECIOS__CLIENTES__CLIENTES foreign key (id_cliente)
      references clientes (id_cliente)
      on delete restrict on update restrict;

alter table precios_por_cliente
   add constraint FK_PRECIOS__LISTA__CL_LISTA_DE foreign key (id_lista)
      references lista_de_precios (id_lista)
      on delete restrict on update restrict;

alter table productos
   add constraint FK_PRODUCTO_CATEGORIA_CATEGORI foreign key (id_categoria)
      references categorias (id_categoria)
      on delete restrict on update restrict;

alter table productos
   add constraint FK_PRODUCTO_UDEMCOMPR_UNIDADES foreign key (id_unidad_compra)
      references unidades_de_medida (id_unidad)
      on delete restrict on update restrict;

alter table productos
   add constraint FK_PRODUCTO_UDEMSTOCK_UNIDADES foreign key (id_unidad_venta)
      references unidades_de_medida (id_unidad)
      on delete restrict on update restrict;

alter table productos
   add constraint FK_PRODUCTO_UDEMVENTA_UNIDADES foreign key (id_unidad_stock)
      references unidades_de_medida (id_unidad)
      on delete restrict on update restrict;

alter table productos_por_ubicacion
   add constraint FK_PRODUCTO_PRODUCTOS_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table productos_por_ubicacion
   add constraint FK_PRODUCTO_UBICACION_UBICACIO foreign key (id_ubicacion)
      references ubicaciones (id_ubicacion)
      on delete restrict on update restrict;

alter table recepciones
   add constraint FK_RECEPCIO_EMPLEADOS_EMPLEADO foreign key (id_empleado)
      references empleados (id_empleado)
      on delete restrict on update restrict;

alter table recepciones_detalle
   add constraint FK_RECEPCIO_PRODUCTO__PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table recepciones_detalle
   add constraint FK_RECEPCIO_RECEPCION_RECEPCIO foreign key (id_recepcion)
      references recepciones (id_recepcion)
      on delete restrict on update restrict;

alter table recepciones_detalle
   add constraint FK_RECEPCIO_UBICACION_UBICACIO foreign key (id_ubicacion)
      references ubicaciones (id_ubicacion)
      on delete restrict on update restrict;

alter table recompensas
   add constraint FK_RECOMPEN_CLIENTES__CLIENTES foreign key (id_cliente)
      references clientes (id_cliente)
      on delete restrict on update restrict;

alter table sesiones_de_caja
   add constraint FK_SESIONES_CAJA__SES_CAJAS foreign key (id_caja)
      references cajas (id_caja)
      on delete restrict on update restrict;

alter table sesiones_de_caja
   add constraint FK_SESIONES_EMPLEADO__EMPLEADO foreign key (id_empleado)
      references empleados (id_empleado)
      on delete restrict on update restrict;

alter table ubicaciones
   add constraint FK_UBICACIO_ALMACEN___ALMECENE foreign key (id_almacen)
      references almecenes (id_almacen)
      on delete restrict on update restrict;

alter table ventas
   add constraint FK_VENTAS_CLIENTES__CLIENTES foreign key (id_cliente)
      references clientes (id_cliente)
      on delete restrict on update restrict;

alter table ventas
   add constraint FK_VENTAS_DESCUENTO_DESCUENT foreign key (id_descuento)
      references descuentos (id_descuento)
      on delete restrict on update restrict;

alter table ventas
   add constraint FK_VENTAS_FACTURA___FACTURAS foreign key (id_factura)
      references facturas (id_factura)
      on delete restrict on update restrict;

alter table ventas
   add constraint FK_VENTAS_SESIONES__SESIONES foreign key (id_sesion)
      references sesiones_de_caja (id_sesion)
      on delete restrict on update restrict;

alter table ventas_detalle
   add constraint FK_VENTAS_D_DETVENTAS_PRODUCTO foreign key (id_producto)
      references productos (id_producto)
      on delete restrict on update restrict;

alter table ventas_detalle
   add constraint FK_VENTAS_D_VENTAS__D_VENTAS foreign key (id_venta)
      references ventas (id_venta)
      on delete restrict on update restrict;

