---
id: PE-TRE-002
titulo: Detracciones — archivo de pago masivo (depósito por SOL)
dominio: tesoreria
modulos: [compras, tesoreria, contabilidad]
normas:
  - RS 183-2004/SUNAT y modificatorias (arts. 17 y 19)
  - Instructivo SUNAT "Pago masivo de detracciones" v3 (PDF creado el 2015-10-27)
vigente_desde: null
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local: sources/oficial/detracciones-instructivo-pago-masivo-v3.pdf
---

## Definición funcional

El adquiriente deposita las detracciones de uno o varios proveedores en una sola operación. Sube un archivo de texto de ancho fijo a SUNAT Operaciones en Línea (SOL), paga con cargo en cuenta afiliada o tarjeta y obtiene una "Constancia Virtual de Depósitos Masivos". No hay API: la carga es manual en SOL.

Existe una variante presencial en el Banco de la Nación (mínimo 10 depósitos, cheque de gerencia, detalle de 66 bytes). No se documenta aquí.

## Ámbito y condiciones

- Por internet: desde 1 depósito, sin máximo.
- Archivo `.txt` de hasta 200 000 bytes.
- SOL valida que cada proveedor tenga cuenta de detracciones activa en el BN.
- Si el adquiriente no tiene RUC ni DNI, el depósito debe ser individual en agencia del BN.

## Nombre del archivo

`D` + RUC del depositante (11) + lote `AANNNN` (6) + `.txt`

Ejemplo del instructivo: `D10000000065150002.TXT`. El RUC y el lote deben coincidir con la cabecera.

## Estructura — Caso 1: adquiriente con múltiples proveedores (por internet)

### Cabecera (primera línea, 68 bytes)

| Campo | Long. | Posición | Regla |
|---|---|---|---|
| Indicador | 1 | 01–01 | Siempre `*` |
| RUC del adquiriente | 11 | 02–12 | |
| Nombre / razón social | 35 | 13–47 | Recortar o rellenar con espacios a la derecha |
| N.º de lote | 6 | 48–53 | `AANNNN`; AA = año, NNNN = correlativo anual; no se repite por empresa |
| Importe total del lote | 15 | 54–68 | 13 enteros + 2 decimales `00`, sin punto, ceros a la izquierda |

### Detalle (una línea por depósito, 107 bytes)

| Campo | Long. | Posición | Regla |
|---|---|---|---|
| Tipo de documento del proveedor | 1 | 01–01 | Siempre `6` (RUC) |
| RUC del proveedor | 11 | 02–12 | |
| Nombre del proveedor | 35 | 13–47 | **En blanco** (35 espacios) |
| N.º de proforma | 9 | 48–56 | Opcional: espacios o ceros |
| Código de bien o servicio | 3 | 57–59 | Tabla de bienes y servicios (anexos de la RS 183-2004) |
| Cuenta de detracciones del proveedor (BN) | 11 | 60–70 | Cuenta activa |
| Importe del depósito | 15 | 71–85 | 13 enteros + `00`, sin punto |
| Tipo de operación | 2 | 86–87 | 01 venta o servicio gravado; 02 retiro; 03 traslado no venta; 04 bolsa de productos; 05 venta exonerada |
| Periodo tributario | 6 | 88–93 | `AAAAMM` del comprobante; ≥ 200409 y ≤ mes actual |
| Tipo de comprobante | 2 | 94–95 | 01 factura, 03 boleta, 09 guía de remisión. Nota de débito, ticket y póliza de bolsa van como 01 |
| Serie | 4 | 96–99 | Física numérica; electrónica alfanumérica |
| Número | 8 | 100–107 | Si tiene más de 8 dígitos, los últimos 8 |

## Reglas de validación (rechazo del archivo)

- El total de la cabecera no coincide con la suma del detalle.
- RUC del adquiriente o de algún proveedor inválido.
- Cuenta de detracciones errónea.
- Ancho o posición de un campo incorrectos.
- El lote del nombre no coincide con el de la cabecera.
- Algún periodo no es válido.

## Implicancias para el ERP

- Los importes van **sin decimales** (los dos últimos caracteres son `00`). El monto de la detracción debe redondearse a entero antes de generar el archivo, con la regla de [[PE-TAX-001]]: por el primer decimal, menor que 5 baja y 5 o más sube (RS 183-2004, 5.ª disp. final, incorporada por la RS 178-2005).
- El correlativo de lote es anual y propio de cada RUC: el ERP debe persistirlo y no reutilizarlo, aunque SOL rechace el archivo. **[NV]** Confirmar si un lote rechazado puede reutilizarse.
- La cuenta BN del proveedor es dato maestro y debe validarse antes de exportar.
- Codificación de caracteres no indicada: usar ASCII sin tildes en la razón social. **[NV]**
- Al recibir la constancia, registrar el número de constancia y la fecha por comprobante: sustentan el crédito fiscal y se verifican en traslados.

## Advertencias de vigencia

El instructivo es de 2015. Sus tablas están desactualizadas:

- La tabla 5.4 marca varios códigos "hasta el 31/12/2014". Los códigos vigentes deben tomarse de los anexos actuales de la RS 183-2004 y sus modificatorias, no del instructivo.
- La tabla 5.7 indica serie `G001` para guías electrónicas y `E001`/`FXXX` para facturas. Las GRE remitente emitidas desde sistemas propios usan series que empiezan con `T` (conocimiento previo, sin fuente en este repo). Pendiente: confirmar con SUNAT qué series acepta el validador actual. **[NV]**
- SUNAT anunció en septiembre de 2026 cambios en tasas y servicios de detracciones (ver vigilancia normativa).

## Casos de prueba (datos sintéticos)

1. Archivo con 3 depósitos válidos: la cabecera mide 68 bytes, cada línea 107 y el total coincide.
2. Importe con céntimos (p. ej. 123.45): se redondea según la regla confirmada y termina en `00`.
3. Razón social de 40 caracteres: se trunca a 35.
4. Número de comprobante de 10 dígitos: se usan los últimos 8.
5. Lote del nombre distinto al de la cabecera: el ERP lo bloquea antes de exportar.
6. Periodo posterior al mes actual: el ERP lo bloquea.

## Preguntas abiertas para el especialista

- Series que hoy acepta SOL para GRE y CPE electrónicos.
- Estructura del Caso 2 (proveedor que deposita por sus adquirientes) y su uso real.
- ¿Existe una versión del instructivo posterior a 2015?
