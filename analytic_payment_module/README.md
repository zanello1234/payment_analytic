# Analytic Payment Module

## Descripción

Este módulo agrega funcionalidad de cuentas analíticas a los pagos y cobros en Odoo. Permite asignar una cuenta analítica a los pagos que se trasladará automáticamente a las líneas del asiento contable correspondiente.

## Características

- Agregar campo de cuenta analítica en el formulario de pagos
- Agregar campo de cuenta analítica en el wizard de registro de pagos
- Transferencia automática de la cuenta analítica a las líneas del asiento contable
- Compatible con Odoo 17.0

## Instalación

1. Coloque el módulo en su directorio de addons de Odoo
2. Actualice la lista de aplicaciones
3. Instale el módulo "Analytic Payment"

## Uso

1. Al crear o editar un pago, seleccione la cuenta analítica deseada
2. Al confirmar el pago, la cuenta analítica se aplicará automáticamente a las líneas del asiento contable correspondientes
3. La cuenta analítica solo se aplica a las cuentas de tipo por cobrar/por pagar, no a las cuentas de liquidez (banco/caja)

## Dependencias

- account
- analytic

## Licencia

LGPL-3
