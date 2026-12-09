---
id: PE-ACC-005
titulo: PLE — nombre de archivo, formatos que siguen vigentes fuera del SIRE, campos clave y tablas del Anexo 3
dominio: contabilidad
modulos: [contabilidad, inventarios, activos, tesoreria]
normas:
  - RS 234-2006/SUNAT, art. 13 (información mínima y formatos) y anexos de tablas
  - RS 286-2009/SUNAT (Sistema de Libros Electrónicos y PLE), arts. 7–13
  - RS 108-2020/SUNAT, Anexo II (estructuras 3.7, 7.1, 8.1, 12.1, 13.1, 14.1 y tabla 13 del Anexo 3)
  - RS 169-2015/SUNAT, Anexo 3 "Tablas" (última publicación completa; XLS oficial guardado el 02-11-2015)
  - RS 000112-2021/SUNAT, Anexos A y B (CAR en el Libro Diario, formato 5.1 campo 20)
vigente_desde: 2010-08-01   # PLE 1.0 utilizable desde agosto de 2010 (RS 286-2009, art. 3)
vigente_hasta: null
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/rs-234-2006.htm (texto: sources/texto/rs-234-2006.txt)
  - sources/oficial/sire-ple/rs-286-2009.doc (texto: sources/texto/rs-286-2009.txt; extraído sin anexos)
  - sources/oficial/sire-ple/rs-108-2020-anexos.pdf (texto: sources/texto/rs-108-2020-anexos.txt)
  - sources/oficial/sire-ple/rs-108-2020.pdf (texto: sources/texto/rs-108-2020.txt)
  - sources/oficial/rs-112-2021-anexo.pdf (texto: sources/texto/rs-112-2021-anexo.txt)
  - sources/oficial/ple/ple-anexo3-tablas.xls (texto: sources/texto/ple-anexo3-tablas.tsv; https://www.sunat.gob.pe/orientacion/amazon/ple/PLEAnexo3TABLASfinal.xls)
---

Obligación por tramo de ingresos: [[PE-ACC-001]]. Ventas y Compras ya no van por PLE desde el período octubre de 2026: [[PE-ACC-004]]. Catálogos de CPE que alimentan estas tablas: [[PE-REF-001]].

## Definición funcional

El PLE (Programa de Libros Electrónicos) valida archivos TXT que arma el contribuyente, uno por libro y período, y emite una constancia de recepción. Con la primera constancia el libro se considera generado y autorizado (RS 286-2009, art. 7.2). El contenido mínimo de cada libro está en el art. 13 de la RS 234-2006; la estructura campo a campo está en el Anexo 2 y las tablas en el Anexo 3 de la RS 286-2009, modificados varias veces (por ejemplo, RS 108-2020).

## Ámbito y condiciones

- Afiliación al sistema: opcional y definitiva para quien la ejerce (RS 286-2009, arts. 4–5); obligatoria para ciertos sujetos por otras RS. Los tramos de obligación actuales del PLE no se revisaron. **[NV]**
- El registro va en orden cronológico o correlativo, en moneda nacional y en castellano, con el plan de cuentas vigente al nivel mínimo de dígitos del plan (RS 286-2009, art. 8).
- Si en un mes o ejercicio no hay operaciones, se elige la opción "sin información" del PLE (art. 8). En el nombre del archivo eso es el indicador I = 0 [INFERENCIA, por analogía con la tabla 6 de la RS 112-2021].
- El Libro de Inventarios y Balances lo firman el generador o su representante y el contador, cada uno con su clave SOL (art. 8).
- Plazos máximos de atraso: Anexo 2 de la RS 234-2006 y modificatorias (RS 286-2009, art. 7.1). La tabla vigente no se releyó. **[NV]**
- Versión del PLE: la RS 108-2020 menciona la versión 5.2. La versión vigente en 2026 no se verificó. **[NV]**

## Excepciones

- **Ventas y Compras (8.x y 14.x):** se llevan en el SIRE. El PLE solo se admitió para ellos hasta el período septiembre de 2026 ([[PE-ACC-001]]). Los formatos 8.1 y 14.1 quedan para **ajustes de períodos anteriores** al SIRE (códigos de oportunidad 04 y 05 de la tabla 6 de la RS 112-2021 y la tabla 13 de la RS 040-2022) [INFERENCIA].
- **Caja y Bancos:** no se lleva si su información está en el Libro Mayor (RS 286-2009, art. 13, 1.3).
- **Inventario en unidades físicas (12.1):** no se lleva si se lleva el valorizado (13.1) (RS 286-2009, art. 13, "Registro de Inventario Permanente Valorizado").
- **Formato 3.7:** no es obligatorio para quien lleva el inventario permanente valorizado (RS 234-2006, art. 13, 3.6 g)).
- **Diario simplificado (5.2):** el texto original de la RS 234-2006 (art. 13, 5.3) lo permitía con ingresos menores a 100 UIT; el tramo vigente es hasta 300 UIT según la LIR ([[PE-ACC-001]]).

## Fórmulas y parámetros (con vigencia)

### Nombre del archivo

Forma de 33 caracteres: `LE RRRRRRRRRRR AAAA MM DD LLLLLL CC O I M G .txt`

El patrón `LERRRRRRRRRRRAAAAMM00LLLLCCOIM1.txt` de la tarea tiene 31 caracteres: junta el identificador del libro (6 dígitos) con el código de oportunidad (2). La forma correcta separa **LLLLLL** y **CC**.

| Pos. | Nemotécnico | Significado | Fuente |
|---|---|---|---|
| 1–2 | LE | Fijo | RS 112-2021 tabla 6 (misma estructura) |
| 3–13 | R×11 | RUC del generador | Ídem |
| 14–17 | AAAA | Año | Ídem |
| 18–19 | MM | Mes; `00` en libros anuales | Ídem ("para los demás consigne '00'") |
| 20–21 | DD | Día; solo Inventarios y Balances, en los demás `00` | **[NV]** (en la tabla del SIRE siempre es 00) |
| 22–27 | LLLLLL | Libro: `FF SS 00` = formato y subformato con ceros. Ejemplos oficiales: 140100 Ventas, 080100 y 080200 Compras | RS 112-2021, Anexo B, campo 20 |
| 28–29 | CC | Código de oportunidad de los EE.FF.; `00` en los demás libros | **[NV]** |
| 30 | O | 0 cierre por baja; 1 operativa; 2 cierre del libro | RS 112-2021 tabla 6 |
| 31 | I | 1 con información; 0 sin información | Ídem |
| 32 | M | 1 soles; 2 dólares | Ídem |
| 33 | G | **1** = generado por el PLE (el SIRE usa 2) | **[INFERENCIA]**: la tabla del SIRE fija "2" para su sistema |

Identificadores derivados por la regla `FFSS00` **[INFERENCIA]**: 010100 (1.1), 010200 (1.2), 030100–032000 (3.1–3.20), 050100 (5.1), 050200 (5.2), 050300 (5.3), 060100 (6.1), 070100 (7.1), 120100 (12.1), 130100 (13.1).

### Formatos que siguen en el PLE

| Formato | Libro | Periodicidad | Fuente |
|---|---|---|---|
| 1.1 | Caja y Bancos — movimientos del efectivo | Mensual | RS 234-2006 art. 13, 1.2 |
| 1.2 | Caja y Bancos — cuenta corriente | Mensual | Ídem |
| 3.1–3.20 | Inventarios y Balances: balance, detalle de saldos de cuentas 10, 12, 14, 16, 19, 20/21, 31, 34, 40, 41, 42, 46, 47, 49, 50; balance de comprobación (3.17); flujo de efectivo (3.18); cambios en el patrimonio (3.19); resultados por función (3.20) | Anual y en fechas especiales | RS 234-2006 art. 13, 3.5 |
| 5.1 | Libro Diario | Mensual | RS 234-2006 art. 13, 5.2 |
| 5.2 | Libro Diario simplificado | Mensual | Ídem, 5.3 |
| 5.3 | Detalle del plan contable utilizado | Con el Diario | **[NV]** |
| 6.1 | Libro Mayor | Mensual | RS 234-2006 art. 13, 6.2 |
| 7.1 | Activos fijos revaluados y no revaluados | Anual | RS 108-2020, Anexo II; ver [[PE-AF-001]] |
| 12.1 | Inventario permanente en unidades físicas | Mensual, por existencia y almacén | RS 234-2006 art. 13, 12 |
| 13.1 | Inventario permanente valorizado | Mensual, por existencia y almacén | RS 234-2006 art. 13, 13 |

El flujo de efectivo y los cambios en el patrimonio (3.18 y 3.19) son obligatorios desde el ejercicio 2010 para quien tuvo ingresos brutos mayores a 1 500 UIT el ejercicio anterior (RS 286-2009, art. 13, 2.5 y 2.6).

### Campos clave comunes (CUO, correlativo, estado)

Se repiten en 12.1, 13.1 y 7.1 (RS 108-2020, Anexo II) y en los registros (RS 112-2021, Anexo 5):

| Campo | Regla |
|---|---|
| 1 Período | `AAAAMM00`; menor o igual al período informado |
| 2 CUO | Hasta 40 caracteres. Clave única del software contable que identifica el asiento; **debe ser el mismo del Libro Diario**. Si viene de un asiento consolidado, se agrega un secuencial separado por guion. No acepta `&` |
| 3 Correlativo del asiento | Empieza con **A** (apertura), **M** (movimiento o ajuste del mes) o **C** (cierre) |
| Estado de la operación (último campo antes de los CLU) | **1** operación del período; **8** de un período anterior no anotada; **9** ajuste de una operación ya anotada en un período anterior. En el 8.1 hay además estados de oportunidad del crédito fiscal (6 y 7 según los 12 meses) |

Libro Diario 5.1:

- Información mínima: correlativo o CUO, fecha, glosa, referencia (libro según tabla 8, correlativo, documento), cuenta (código al máximo nivel y denominación), debe, haber (RS 234-2006, art. 13, 5.2).
- **Campo 20:** "Dato estructurado" de hasta 27 caracteres. Si el contribuyente lleva el RVIE en el SIRE, va el **CAR**. Si no, va `código del libro & campo 1 & campo 2 & campo 3` del registro de ventas o compras (códigos 140100, 080100, 080200). Solo es obligatorio si el asiento no es consolidado (RS 112-2021, Anexo B).
- Lista completa de los campos del 5.1 vigente: no se obtuvo. **[NV]**

### Estructura del 12.1 (RS 108-2020, Anexo II)

1 período · 2 CUO · 3 correlativo · 4 establecimiento (4 dígitos del anexo en el RUC, `9999` si es de un tercero, más un correlativo de hasta 3) · 5 catálogo (tabla 13) · 6 tipo de existencia (tabla 5) · 7 código propio (hasta 24) · 8 catálogo GS1/UNSPSC (tabla 13, no acepta 9) · 9 código UNSPSC o GTIN (hasta 128) · 10 fecha del documento · 11 tipo de documento (tabla 10; `00` permitido salvo tipos de operación 01–06) · 12 serie · 13 número · 14 tipo de operación (tabla 12) · 15 descripción · 16 unidad de medida (tabla 6) · 17 entradas (la primera línea es el saldo inicial) · 18 salidas (en negativo) · 19 estado · 20–40 campos libres.

### Estructura del 13.1 (RS 108-2020, Anexo II)

Campos 1–16 como el 12.1, más 17 método de valuación (tabla 14) · 18–20 entradas (cantidad, costo unitario, costo total) · 21–23 salidas · 24–26 saldo final · 27 estado · 28–56 campos libres.

Desde el 1-1-2021, el código UNSPSC o GTIN (campos 8–9) es obligatorio en 12.1 y 13.1 para entradas y salidas de mercaderías y productos terminados **si figura en el CPE** (RS 108-2020, Anexo II).

### Campos de 8.1 y 14.1 (para ajustes de períodos anteriores)

- 8.1 Registro de Compras: 42 campos + campos libres 43–84 (RS 108-2020, Anexo II).
- 14.1 Registro de Ventas: 35 campos + campos libres 36–70 (RS 108-2020, Anexo II).
- Ambos incluyen ICBPER en una columna propia desde la RS 108-2020.

### Tablas del Anexo 3

| Tabla | Contenido | Estado de la evidencia |
|---|---|---|
| 5 Tipo de existencia | Usado en 3.7, 12.1 y 13.1. 01 mercaderías, 02 productos terminados, 03 materias primas, 04 envases, 05 materiales auxiliares, 06 suministros, 07 repuestos, 08 embalajes, 09 subproductos, 10 desechos y desperdicios, 91–98 otros 1–8, 99 otros. Nota de la tabla: los servicios de producción llevan un código distinto | XLS oficial Anexo 3 |
| 6 Unidad de medida | Códigos **UN/ECE** de hasta 3 caracteres (62 códigos): KGM kilogramo, GRM gramo, NIU unidad (bienes), ZZ unidad (servicios), LTR litro, BX caja, MTR metro, TNE toneladas, etc. **Corrección:** la ficha daba códigos numéricos (01 kilogramos, 07 unidades…), que no figuran en la tabla oficial. El catálogo 03 del CPE puede traer más códigos que esta tabla **[NV]** | XLS oficial Anexo 3 |
| 10 Tipo de comprobante o documento | 00 a 98, con huecos (no existen 38, 39, 47, 57–86, 90, 92–95). **No hay código 99.** Incluye 25 documento de atribución y 56 comprobante SEAE. En el SIRE equivale a la tabla 3 (RVIE) y la tabla 11 (RCE), que agregan reglas de serie y número | XLS oficial Anexo 3; correspondencia por títulos **[INFERENCIA]** |
| 12 Tipo de operación (kardex) | 01 venta nacional, 02 compra nacional, 03/04 consignación recibida/entregada, 05/06 devolución recibida/entregada, **07 bonificación** (no "promoción"), 08 premio, 09 donación, 10 salida a producción, 11 salida por transferencia entre almacenes, 12 retiro, 13 mermas, 14 desmedros, 15 destrucción, 16 saldo inicial, 17 exportación, 18 importación, 19 entrada de producción, 20 entrada por devolución de producción, 21 entrada por transferencia entre almacenes, 22/23 entrada/salida por identificación errónea, 24 entrada por devolución del cliente, 25 salida por devolución al proveedor, 26/27 entrada/salida por servicio de producción, 28 ajuste por diferencia de inventario, 29/30 bienes en préstamo, 31/32 bienes en custodia, 33 muestras médicas, 34 publicidad, 35 gastos de representación, 36 retiro para entrega a trabajadores, 37 retiro por convenio colectivo, 38 retiro por sustitución de bien siniestrado, 91–98 otros 1–8, 99 otros. No es el "tipo de operación" del CPE (catálogo 51). 13 y 14 enlazan con [[PE-INV-002]] | XLS oficial Anexo 3 |
| 13 Catálogo de existencias | **1** Naciones Unidas (UNSPSC), **3** GTIN, **9** otros. El XLS de 2015 dice "3 GS1 (EAN-UCC)"; la redacción vigente es la de la RS 042-2018 / 108-2020 | RS 108-2020, Anexo II (A) |
| 14 Método de valuación | Usado en 3.7 y 13.1. 1 promedio ponderado, 2 PEPS, 3 existencias básicas, 4 detallista, 5 identificación específica, 9 otros | XLS oficial Anexo 3 |
| 17 Plan de cuentas | 01 PCGE, 02 PCG revisado, 03–06 planes SBS, 07 Plan Contable Gubernamental, 99 otros. No distingue versiones del PCGE: el de 2026 iría con 01 salvo que SUNAT cree un código nuevo **[INFERENCIA]** | XLS oficial Anexo 3 |

**Versión de las tablas.** SUNAT no publica un Anexo 3 consolidado después de la RS 169-2015: el PDF escaneado (`https://www.sunat.gob.pe/legislacion/superin/2015/anexo3-rs169-2015.pdf`) y el XLS son de 2015–2016. La única modificación posterior encontrada es la tabla 13 (RS 042-2018 y 108-2020). La tabla 2 del PLE solo tiene 0, 1, 4, 6, 7 y A; la tabla 1 del SIRE agrega B–G (la G, salvoconducto, por la RS 000138-2023). El SIRE tiene su propio "Anexo N.° 1 – Tablas" con otra numeración: PLE 2 → SIRE 1; PLE 4 → SIRE 2; PLE 10 → SIRE 3 y 11; PLE 11 → SIRE 4; PLE 35 → SIRE 16 **[INFERENCIA por títulos]**. El ERP guarda cada tabla con su origen (PLE o SIRE) y su versión.

## Entidades y estados

- `LibroPLE` (empresa, formato, período, moneda, indicador O/I, nombre del archivo, hash, constancia).
- `AsientoContable.cuo` único por empresa y ejercicio, estable aunque se renumere el correlativo; `correlativo` con prefijo A/M/C [INFERENCIA, a partir de la regla del campo 2].
- `MovimientoKardex` con almacén = establecimiento anexo SUNAT (4 dígitos) + correlativo; tipo de existencia, unidad, tipo de operación y catálogo como claves de tablas versionadas.
- Estado de la anotación 1/8/9 calculado comparando la fecha de la operación con el período en que se exporta.

## Integraciones (mecanismo)

- Exportar TXT con separador `|` y nombre de 33 caracteres; el contribuyente lo valida y envía con el PLE de escritorio. No hay API para el PLE. **[NV]**: confirmar si SUNAT Operaciones en Línea permite cargas sin PLE para estos libros.
- Guardar el TXT enviado y la constancia como evidencia del período.

## Impacto contable (cuentas PCGE 2019 / 2026)

- El CUO une el Diario (5.1) con el Mayor (6.1), el kardex (12.1/13.1) y los activos (7.1): el mismo asiento debe poder rastrearse en todos.
- El 13.1 debe cuadrar con los saldos de las cuentas 20 y 21 (formato 3.7) y con el costo de ventas (69) y la variación de existencias (61) del período.
- Las mermas y desmedros (tipos de operación 13 y 14) generan asientos de gasto y su sustento tributario: ver [[PE-INV-002]].
- El 3.17 (balance de comprobación) debe cuadrar con el Mayor al cierre.
- Las cuentas citadas son del PCGE a nivel de cuenta; contrastar con el PCGE 2026. **[NV]**

## Casos de prueba (datos sintéticos)

RUC sintético **20999999990** (dígito verificador calculado en [[PE-REF-001]]).

| # | Caso | Resultado esperado |
|---|---|---|
| 1 | Diario de octubre 2026, operativa, con datos, soles | `LE2099999999020261000050100001111.txt` (33 caracteres) |
| 2 | Kardex valorizado de octubre 2026 | `LE2099999999020261000130100001111.txt` |
| 3 | Registro de activos fijos 2026 (anual) | `LE2099999999020260000070100001111.txt` |
| 4 | Diario de un mes sin operaciones | Indicador I = 0: `LE2099999999020261000050100001011.txt` |
| 5 | Patrón de la tarea con 31 caracteres | Rechazar: falta separar LLLLLL y CC |
| 6 | Asiento 125 del mes en el Diario | Campo 3 = `M125`; CUO estable, por ejemplo `2026-10-000125` |
| 7 | Compra de octubre registrada en diciembre en el kardex | Estado 8 |
| 8 | Corrección de una salida ya registrada en septiembre | Estado 9 y CUO original |
| 9 | Almacén en local de un tercero | Campo 4 = `9999001` |
| 10 | Primera línea del 12.1 en enero | Campo 17 = saldo inicial; tipo de operación 16 (tabla 12) |
| 11 | Producto con GTIN en la factura de compra | Campos 8 = 3 y 9 = GTIN obligatorios desde 2021 |
| 12 | Código de libro del Registro de Activos Fijos | **070100** (formato 7.1). `090100` es el Registro de Consignaciones (formato 9.1, RS 234-2006): usarlo para activos es incorrecto |

## Preguntas abiertas para el especialista

- Texto de la tabla 13 tras la RS 042-2018 / 108-2020 (el XLS oficial sigue en la versión 2015).
- ¿El PLE acepta unidades de medida del catálogo 03 del CPE que no están en la tabla 6?
- Lista completa de campos del formato 5.1 y 6.1 vigentes y si existe el formato 5.3/5.4 (plan de cuentas).
- Códigos de oportunidad (CC) del Libro de Inventarios y Balances y uso del día (DD).
- Versión vigente del PLE en 2026 y tramos de obligación del PLE.
- Tabla vigente de plazos máximos de atraso (Anexo 2 de la RS 234-2006).
