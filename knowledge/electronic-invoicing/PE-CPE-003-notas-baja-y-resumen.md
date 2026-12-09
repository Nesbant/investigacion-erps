---
id: PE-CPE-003
titulo: Notas de crédito (07) y débito (08), comunicación de baja (RA) y resumen diario (RC) — reglas vigentes
dominio: facturacion-electronica
modulos: [ventas, facturacion-electronica, cuentas-por-cobrar, contabilidad]
normas:
  - RS 117-2017/SUNAT (SEE-OSE), arts. 16, 17, 23, 26, 27 y 28
  - RS 097-2012/SUNAT (SEE-Del), arts. 14, 22 y 23 y anexos 3, 4, 5, 10 [NV: PDF escaneado, sin texto]
  - RS 193-2020/SUNAT (NC para corregir forma de pago y cuotas; vigente desde 2021-04-01)
  - RS 000003-2023/SUNAT (plazo de 3 días para la factura y su nota)
  - RS 300-2014/SUNAT (contingencia) [NV: PDF escaneado, sin texto]
vigente_desde: 2023-01-06
vigente_hasta: 2026-12-31   # baja, resumen diario, contingencia y catálogos 10 y 11 cambian el 2027-01-01 (PE-CPE-001)
fecha_verificacion: 2026-12-08
nivel_evidencia: A (plazos y condiciones de SEE-OSE) / B (catálogos, estructura XML, códigos de error y estados de ticket, de Greenter)
estado: borrador
validado_por: null
fuente_local:
  - sources/texto/cpe-vigente-rs-117-2017.txt
  - sources/texto/cpe-vigente-rs-193-2020.txt
  - sources/texto/cpe-vigente-rs-000003-2023.txt
  - sources/repos/thegreenter_sunat-catalog/resources/cpe/catalogs/09.php, 10.php, 11.php, 19.php
  - sources/repos/thegreenter_sunat-catalog/resources/cpe/return-codes.php
  - sources/repos/thegreenter_xml/src/Xml/Templates/summary.xml.twig, voided.xml.twig, notacr2.1.xml.twig
  - sources/repos/thegreenter_greenter/packages/ws/src/Ws/Services/ExtService.php
relacionadas: [PE-CPE-001, PE-CPE-002, PE-CPE-004]
---

> **Sobre las fuentes.** El texto de la RS 117-2017 descargado es la **versión original de 2017**. Sus modificaciones a los plazos (RS 193-2020 y RS 000003-2023) sí se revisaron, pero puede haber otras sin revisar **[NV]**. Las resoluciones de SEE-Del (097-2012) y de contingencia (300-2014) están escaneadas y no se pudieron leer. El Excel de validaciones v25-11-2026 ya está en local (`sources/oficial/cpe-vigente/`). Las guías UBL de `cpe.sunat.gob.pe` dan **403** con descarga automática. **No existe guía UBL 2.1 de resumen diario ni de comunicación de baja**: siguen en UBL 2.0 (la guía de resumen diario es de 11-01-2018), y el anexo de la RS 000048-2026 mantiene el "Anexo 9 – Estándar UBL 2.0" para ambos. Desde el 1-1-2027 el resumen diario agrega nombre del adquirente, tasa de IGV e IGV de gratuitas (ver PE-CPE-001).

## Definición funcional

| Documento | Para qué sirve | Cómo se envía |
|---|---|---|
| **Nota de crédito (07)** | Anula, descuenta, devuelve o corrige un comprobante otorgado al **mismo adquirente** | XML UBL 2.1 `CreditNote`, como la factura. Si modifica una boleta, va en el resumen diario o se envía individualmente |
| **Nota de débito (08)** | Aumenta el valor: intereses, penalidades, aumento de valor | XML UBL 2.1 `DebitNote` |
| **Comunicación de baja (RA)** | Da de baja la numeración de documentos **no otorgados**: facturas y sus notas (y otros, salvo boletas) | XML `VoidedDocuments` UBL 2.0, por `sendSummary` con ticket |
| **Resumen diario (RC)** | Informa boletas y sus notas de un día: alta, modificación o anulación | XML `SummaryDocuments` UBL 2.0, `CustomizationID` 1.1, por `sendSummary` con ticket |

## Notas de crédito y débito

### Condiciones (SEE-OSE, nivel A)

- **Documento de referencia:**
  - NC: factura o DAE con **CDR**, o boleta, que debe tener CDR si se envió individualmente (RS 117-2017, art. 26.1);
  - ND: mismas condiciones (art. 27.1).
- Solo se emite a comprobantes **otorgados al mismo adquirente con anterioridad** (arts. 26.2 y 27.2).
- Una nota puede modificar **una o más** facturas o boletas si se cumplen los anexos 3, 4, 9 y 9-A. Los documentos deben ser del mismo tipo (2884).
  - Excepción: la NC motivo 13 modifica **un solo** comprobante (3261).
- **Serie:** la de una nota que modifica una factura empieza con `F`; la de una que modifica una boleta, con `B` (2116, 2399, 2400) **[NV: regla de la serie en el anexo]**.
- **Fecha:** la de la nota debe ser ≥ a la de los documentos que modifica (2885).
- **Monto:** el total de la NC debe ser ≤ al del documento que modifica (3286, que es rechazo; 4028, que es observación).
- **Plazo de envío:** el de su comprobante. Una nota de factura tiene 3 días (RS 000003-2023, arts. 3 a 5). Una nota de boleta sigue el resumen diario.
- **XML** (Greenter `notacr2.1.xml.twig`):
  - `cac:DiscrepancyResponse` con `cbc:ReferenceID` (documento afectado), `cbc:ResponseCode` (motivo, Cat. 09 o 10) y `cbc:Description` (sustento);
  - `cac:BillingReference/cac:InvoiceDocumentReference` con el ID y el tipo del documento afectado;
  - solo un `DiscrepancyResponse` (2413–2415) y un solo tipo de nota (3203).

### Catálogo 09 — Tipo de nota de crédito (Excel del 26-08-2026)

| Código | Motivo | Notas para el ERP |
|---|---|---|
| 01 | Anulación de la operación | Revierte el 100 %. El comprobante queda anulado para el cliente |
| 02 | Anulación por error en el RUC | Sujeto distinto del adquirente (art. 26.4.1). Se emite un nuevo comprobante al adquirente correcto y se consigna su número en la NC (o se mantiene un control computarizado) |
| 03 | Corrección por error en la descripción | El catálogo extraído por Greenter **viene sin descripción**; el nombre se toma del código 4032 y del art. 26.4.2 a) **[NV: texto del Excel]**. No cambia montos; exige descripción del ítem (4032) |
| 04 | Descuento global | |
| 05 | Descuento por ítem | |
| 06 | Devolución total | |
| 07 | Devolución por ítem | |
| 08 | Bonificación | |
| 09 | Disminución en el valor | |
| 10 | Otros conceptos | Exige otros documentos relacionados (2535) |
| 11 | Ajustes de operaciones de exportación | |
| 12 | Ajustes afectos al IVAP | |
| 13 | Corrección del monto neto pendiente de pago y/o de las fechas de vencimiento o montos de las cuotas | Solo para **factura al crédito** (3259, 3260). Lleva la nueva información de crédito (3257) y **importe total 0.00** (3315). Base: RS 193-2020, art. 3.2 |

**Plazo de las NC excepcionales** (motivos 02, 03 y 13):

- SEE-OSE: hasta el **15.º día hábil del mes siguiente** a la emisión del comprobante (RS 117-2017, art. 26.5, texto original).
- SEE-SOL: la RS 193-2020 fijó el **10.º día hábil** (art. 2.2, que modifica la RS 188-2010).
- **[NV]** Falta confirmar si el plazo de SEE-OSE y SEE-Del se cambió después. Mientras tanto, el ERP debería usar el más corto (10 días hábiles) y parametrizarlo.

### Catálogo 10 — Tipo de nota de débito

| Código | Motivo |
|---|---|
| 01 | Intereses por mora |
| 02 | Aumento en el valor |
| 03 | Penalidades / otros conceptos |
| 11 | Ajustes de operaciones de exportación |
| 12 | Ajustes afectos al IVAP |
| 13 | Penalidades. **Ya está en el Excel, pero rige desde 2027-01-01** (RS 000048-2026, ver PE-CPE-001). No usar antes |

## Comunicación de baja (RA)

- **Alcance** (RS 117-2017, art. 17.1): da de baja la numeración de documentos **no otorgados**, aunque tengan CDR.
  - Un lote puede incluir varios documentos, siempre que se hayan **generado o emitido el mismo día**.
  - Si el comprobante **ya se entregó**, la vía es la **NC 01** **[INFERENCIA del art. 17.1]**.
- **Boletas y sus notas:** no van en la RA. Se dan de baja en el **resumen diario con estado 3 "Anulado"** (Cat. 19).
- **Plazo vigente:**
  - **[NV]** El texto original de la RS 117-2017 (art. 17.2) no fija plazo. El de SEE-Del (RS 097-2012, art. 14) no se pudo leer.
  - Los códigos 2374, 2957 y 2958 confirman que hay un plazo contado desde la **emisión** y otro desde la **recepción** (nivel B).
  - Por conocimiento general, el plazo sería de 7 días calendario desde la recepción de la CDR **[NV]**.
  - Desde 2027-01-01 rige otra regla: hasta el 7.º día calendario contado desde la **generación** del documento (RS 000048-2026; ver PE-CPE-001).
- **XML** (`voided.xml.twig`):
  - raíz `VoidedDocuments`, `UBLVersionID` 2.0, `CustomizationID` 1.0;
  - `cbc:ID` = `RA-AAAAMMDD-n`;
  - `ReferenceDate` = fecha de emisión de los documentos y `IssueDate` = fecha de generación de la RA;
  - por línea: `DocumentTypeCode`, `DocumentSerialID`, `DocumentNumberID` y `VoidReasonDescription` (motivo obligatorio).
- **Validaciones** (nivel B):
  - el documento debe estar registrado en SUNAT (2105) y no estar ya de baja (2106, 2323);
  - no puede estar rechazado (2398);
  - las fechas deben coincidir (2342, 2375);
  - la fecha de generación debe ser ≥ a la de emisión (2671);
  - el archivo no puede presentarse dos veces (2324).
- **Nombre del archivo:** `RUC-RA-AAAAMMDD-n.zip`. Greenter construye `RUC-` + el ID (`Voided.php`, `getName()`).

## Resumen diario de boletas y notas (RC)

- **Obligación** (SEE-OSE, art. 23.1): enviarlo el día de emisión o hasta el **7.º día calendario** contado desde el día siguiente.
  - Dentro del plazo, el último resumen del mismo día **sustituye** al anterior.
  - Fuera del plazo, el último **reemplaza** al anterior y vale como **rectificatoria**.
- **Respuesta:** CDR-resumen si cumple las condiciones; si no, comunicación de inconsistencias (art. 23.3).
- **XML** (`summary.xml.twig`):
  - raíz `SummaryDocuments`, `UBLVersionID` 2.0, `CustomizationID` **1.1**;
  - `cbc:ID` = `RC-AAAAMMDD-n`; `ReferenceDate` = fecha de emisión de las boletas; `IssueDate` = fecha de generación.
  - Por línea (`sac:SummaryDocumentsLine`):
    - tipo (03, 07 u 08) y serie-número;
    - adquirente (tipo y número de documento);
    - `BillingReference` si es nota;
    - percepción, si existe;
    - `cac:Status/cbc:ConditionCode` (Cat. 19: **1 adicionar, 2 modificar, 3 anulado**);
    - `TotalAmount`;
    - `sac:BillingPayment` por tipo de valor de venta (Cat. 11: 01 gravado, 02 exonerado, 03 inafecto, 04 exportación, 05 gratuitas);
    - cargos;
    - `TaxTotal` por tributo (IGV con `Percent`, ISC, otros, ICBPER).
- **Catálogo 11, hoy:** se usa **05 Gratuitas**. Los códigos 06–09 ya figuran en el Excel, pero son del régimen de 2027 (PE-CPE-001). **[NV]** No está claro si el validador de hoy ya acepta o exige 06–09.
- **Validaciones** (nivel B):
  - la fecha del nombre debe ser igual a la fecha de generación (2346);
  - la fecha de generación debe ser ≥ a la de emisión (2671);
  - la versión de UBL y de personalización debe ser correcta (2212, 2214);
  - aviso si el resumen tiene menos series que el envío anterior del mismo día (4038);
  - baja de boleta fuera de plazo (2376, 2379).
- **Límite de líneas por resumen:** **[NV]**. Por conocimiento general, unas 500 líneas; confirmar con el Excel. Una boleta enviada por `sendBill` cuando debía ir en resumen se rechaza con **1079**, y un resumen enviado por `sendBill` se rechaza con **0152**.
- **[INFERENCIA]** Una boleta informada por resumen no tiene CDR individual: su estado se deriva del CDR del resumen. Para emitir una NC sobre una boleta basta con que la boleta exista (art. 26.1 b); solo se exige CDR si se envió individualmente.

## Tickets y estados (envíos asíncronos RA y RC)

- `sendSummary` devuelve un **ticket**. `getStatus(ticket)` devuelve `statusCode` (Greenter `ExtService.php`, nivel B):

| statusCode | Significado | Acción del ERP |
|---|---|---|
| 98 | En proceso | Volver a consultar con espera creciente (*backoff*) |
| 0 | Procesado correctamente; trae el CDR en zip | Leer el `ResponseCode` del CDR |
| 99 | Procesado con errores; puede traer el CDR | Leer el error y marcar el resumen como rechazado |

- **Ticket de otro usuario o inexistente:** códigos 0126 y 0127.
- **[INFERENCIA]** El ticket debe guardarse con el resumen. Si se pierde, la consulta por comprobante (PE-CPE-004) sirve para reconciliar.

## Códigos de respuesta y CDR

Rangos (sunat-catalog `ReturnCodeType.php`, verificados por el mantenedor contra las hojas del Excel; nivel B):

| Rango | Tipo | Efecto | Acción |
|---|---|---|---|
| 0 | Aceptado | CDR con `ResponseCode` 0 | Estado `aceptado` |
| 0100–1999 | Excepción | **No se procesa**; normalmente es un *SOAP fault*, sin CDR | Corregir (credenciales, zip, nombre) o reintentar si es un error del servicio (0100, 0109, 0130, 0200) |
| 2000–3999 | Error | **Rechazo**. El documento no es válido y la numeración queda "rechazada" (1032) | Corregir y emitir con **otra** numeración **[NV en norma]** |
| ≥ 4000 | Observación | **Aceptado** con observaciones | Registrar las observaciones y corregirlas en futuros envíos |

Greenter trata como aceptado el código 0 o ≥ 4000 (`CdrResponse::isAccepted`).

Códigos útiles para conciliar:

- 0402 o 2223: ya enviado antes;
- 1033: registrado antes con otros datos;
- 2108 / 2600 / 2950: presentación fuera de plazo.

## Contingencia vigente (hasta 2026-12-31)

- Ante una falla del sistema o de la conexión, el emisor puede emitir **comprobantes impresos o importados por imprenta autorizada**, con serie **numérica** (p. ej. `0001`), y luego **informarlos** a SUNAT (RS 300-2014, art. 4).
  - Para pedir una nueva autorización de impresión, hay que haber informado al menos el **90 %** de lo autorizado la vez anterior (art. 4.2.2 a.1, modificado por la RS 202-2021, art. 1, vigente desde 2022-04-01).
- El medio, el plazo y el formato del "resumen de comprobantes de contingencia" están en la RS 300-2014 y su anexo **[NV: PDF escaneado]**.
  - El código **1084** dice: "Comprobante de contingencia ya fue informado por su resumen, si desea modificarse debe realizarse por su primer canal de presentación". Es decir, hay un resumen específico y no se puede cambiar de canal.
- **Desde 2027-01-01:** solo factura o boleta impresa, más una declaración jurada informativa por documento en 7 días (PE-CPE-001).

## Excepciones

- **NC sobre comprobantes no electrónicos** (impresos o documentos autorizados): RS 117-2017, art. 28. Cubre ciertos casos con el mismo adquirente, enviados por el SEE. No se detalla aquí.
- **Recibo de servicios públicos:** no se da de baja por SEE-Del (2581).
- **Factura de anticipo comunicada de baja:** no puede deducirse en la factura final (2506).

## Entidades y estados

- **Nota:** igual que el comprobante (PE-CPE-002), más una relación N:1 o N:M con los documentos de referencia y el motivo.
  - La NC 13 actualiza el **cronograma de cuotas** de la cuenta por cobrar sin cambiar montos contables.
- **Lote RA o RC:** `generado` → `enviado (ticket)` → `en proceso (98)` → `aceptado (0)` | `rechazado (99)`.
  - El RC tiene versiones: un mismo día puede tener varios RC, y el último sustituye o rectifica a los anteriores.
- **Correlativo `n` del RA/RC:** diario y por tipo de resumen **[INFERENCIA]**. No se reutiliza dentro del día (2324, 2223).
- **Documento:**
  - `vigente`;
  - `en baja (pendiente de ticket)`;
  - `dado de baja` (no se puede volver a usar la numeración);
  - `anulado por NC 01` (sigue vigente para SUNAT, pero neutralizado contablemente).

## Integraciones (mecanismo)

| Documento | Servicio | Respuesta |
|---|---|---|
| NC y ND de factura | `sendBill` (síncrono) | CDR inmediato |
| NC y ND de boleta | En el RC (`sendSummary`) o `sendBill` si se optó por el envío individual | Ticket o CDR |
| RA y RC | `sendSummary` + `getStatus` | Ticket → CDR |

Detalle de los endpoints y del nombre de los archivos: PE-CPE-004.

## Impacto contable (PCGE 2019; equivalencia con PCGE 2026 **[NV]**)

| Operación | Debe | Haber |
|---|---|---|
| NC por devolución o descuento de una venta gravada | 709 Devoluciones sobre ventas (base) / 74 Descuentos, rebajas y bonificaciones concedidos, según el motivo; 40111 IGV | 1212 Emitidas en cartera |
| Reingreso de mercadería por devolución (07) | 20x Mercaderías | 69x Costo de ventas |
| NC 01 o 02 (anulación) | Reverso total del asiento de venta (o 709) | 1212 |
| NC 13 (corrige cuotas) | Sin asiento; solo cambia el vencimiento en cuentas por cobrar | |
| ND por intereses por mora (01) | 1212 | 7722 Rendimientos ganados – cuentas por cobrar comerciales; 40111 si está gravada **[NV: los intereses moratorios no están gravados con IGV; confirmar]** |
| ND por aumento de valor (02) | 1212 | 70xx, 40111 |
| Baja (RA o RC estado 3) de un documento no otorgado | Reversión del asiento si se llegó a contabilizar | |

## Casos de prueba (datos sintéticos; IGV 18 %)

1. **NC 07 parcial:** factura F001-100 de base 1,000.00, IGV 180.00, total 1,180.00. Se devuelven ítems por una base de 300.00: IGV 54.00, **NC 354.00** (menor que 1,180.00). Asiento: 709 300.00 y 40111 54.00 contra 1212 354.00.
2. **NC 13 sobre factura al crédito:**
   - neto pendiente 1,038.40 en 2 cuotas de 519.20 se cambia a 3 cuotas: 346.13 + 346.13 + 346.14 = 1,038.40;
   - **importe total 0.00** (3315) y un solo documento (3261);
   - sobre una factura al contado se bloquea (3260).
3. **NC con fecha anterior a la factura:** el ERP la bloquea (2885).
4. **NC de 1,200.00 sobre una factura de 1,180.00:** el ERP la bloquea (3286).
5. **Baja:**
   - RA con dos facturas del 2026-12-01 en un solo lote: OK;
   - una del 01-12 y otra del 02-12: el ERP genera dos RA.
6. **Boleta B001-50** emitida el 2026-12-04 y no entregada: va en el RC del 04-12 con estado 3; vence el **2026-12-11**. No va en una RA.
7. **Ticket:**
   - `getStatus` devuelve 98 tres veces y luego 0: el ERP reintenta con *backoff* y registra el CDR;
   - si devuelve 99: el resumen queda rechazado y se corrige con un nuevo RC del mismo día (sustitutorio).
8. **ND 13 (penalidades) con fecha 2026-12-15:** el ERP la bloquea; solo se permite desde el 2027-01-01.
9. **Envío de RC por `sendBill`:** el ERP no lo permite (0152).
10. **Reenvío de una factura rechazada con la misma numeración:** el ERP lo bloquea (1032).

## Preguntas abiertas para el especialista

1. ¿Cuál es el plazo vigente de la comunicación de baja en SEE-Del y SEE-OSE hasta el 31-12-2026, y desde cuándo se cuenta: emisión o recepción de la CDR?
2. ¿El plazo de las NC excepcionales en SEE-OSE y SEE-Del es de 10 o de 15 días hábiles?
3. ¿Cuántas líneas admite un RC como máximo y cuál es la regla del correlativo `n`?
4. ¿Hoy el validador acepta los códigos 06–09 del Cat. 11 o solo el 05?
5. ¿Cuál es el formato y el plazo vigentes del resumen de comprobantes de contingencia (RS 300-2014)?
6. ¿Puede reutilizarse la numeración de un comprobante rechazado? El código 1032 sugiere que no.
7. ¿Los intereses moratorios de la ND 01 llevan IGV?
