-- ============================================================
-- Trigger para calcular automáticamente subtotal, descuento y cm_importe
-- en la tabla ventas basándose en los registros de ventas_detalle
-- ============================================================

-- Función que calcula y actualiza los totales de la venta
CREATE OR REPLACE FUNCTION calcular_totales_venta()
RETURNS TRIGGER AS $$
DECLARE
    v_subtotal NUMERIC(10,2) := 0;
    v_descuento NUMERIC(10,2) := 0;
    v_cm_importe NUMERIC(10,2) := 0;
    v_id_venta INT4;
BEGIN
    -- Obtener el id_venta según el evento
    IF TG_OP = 'DELETE' THEN
        v_id_venta := OLD.id_venta;
    ELSE
        v_id_venta := NEW.id_venta;
    END IF;
    
    -- Si no hay id_venta, salir
    IF v_id_venta IS NULL THEN
        RETURN COALESCE(NEW, OLD);
    END IF;
    
    -- Calcular subtotal: suma de (cantidad * precio_unitario) de todos los detalles
    SELECT COALESCE(SUM(COALESCE(cantidad, 0) * COALESCE(precio_unitario, 0)), 0)
    INTO v_subtotal
    FROM ventas_detalle
    WHERE id_venta = v_id_venta;
    
    -- Calcular descuento total: suma de todos los descuentos de los detalles
    SELECT COALESCE(SUM(COALESCE(descuento, 0)), 0)
    INTO v_descuento
    FROM ventas_detalle
    WHERE id_venta = v_id_venta;
    
    -- Calcular importe final: subtotal - descuento
    v_cm_importe := v_subtotal - v_descuento;
    
    -- Actualizar los campos en la tabla ventas
    UPDATE ventas
    SET subtotal = v_subtotal,
        descuento = v_descuento,
        cm_importe = v_cm_importe
    WHERE id_venta = v_id_venta;
    
    -- Retornar el registro apropiado según el evento
    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

-- ============================================================
-- Crear triggers que se disparan después de INSERT, UPDATE o DELETE
-- en la tabla ventas_detalle
-- ============================================================

-- Trigger para INSERT
DROP TRIGGER IF EXISTS trigger_calcular_totales_venta_insert ON ventas_detalle;
CREATE TRIGGER trigger_calcular_totales_venta_insert
    AFTER INSERT ON ventas_detalle
    FOR EACH ROW
    EXECUTE FUNCTION calcular_totales_venta();

-- Trigger para UPDATE
DROP TRIGGER IF EXISTS trigger_calcular_totales_venta_update ON ventas_detalle;
CREATE TRIGGER trigger_calcular_totales_venta_update
    AFTER UPDATE ON ventas_detalle
    FOR EACH ROW
    EXECUTE FUNCTION calcular_totales_venta();

-- Trigger para DELETE
DROP TRIGGER IF EXISTS trigger_calcular_totales_venta_delete ON ventas_detalle;
CREATE TRIGGER trigger_calcular_totales_venta_delete
    AFTER DELETE ON ventas_detalle
    FOR EACH ROW
    EXECUTE FUNCTION calcular_totales_venta();

