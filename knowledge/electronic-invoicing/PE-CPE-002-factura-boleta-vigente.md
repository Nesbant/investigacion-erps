---
id: PE-CPE-002
titulo: Factura (01) y boleta de venta (03) electrónicas UBL 2.1 — reglas vigentes
dominio: facturacion-electronica
modulos: [ventas, facturacion-electronica, tesoreria, contabilidad]
normas:
  - RS 097-2012/SUNAT (SEE-Del contribuyente) y modificatorias; anexos 1 (factura), 2 (boleta), 8 (catálogos), 9 y 9-A (validaciones)
  - RS 117-2017/SUNAT (SEE-OSE), arts. 13, 15, 19 a 23
  - RS 193-2020/SUNAT (forma de pago contado/crédito y cuotas; vigente desde 2021-04-01)
  - RS 000003-2023/SUNAT (plazo de envío de la factura: 3 días calendario)
  - RS 239-2018/SUNAT (uso obligatorio de SEE-OSE y/o SEE-SOL para PRICO y agentes)
  - Reglamento de Comprobantes de Pago, RS 007-99/SUNAT (RCP) [NV: texto no descargado]
vigente_desde: 2023-01-06
vigente_hasta: 2026-12-31   # varias reglas cambian el 2027-01-01 (ver PE-CPE-001)
fecha_verificacion: 2026-12-08
nivel_evidencia: A (plazos, forma de pago, OSE) / B (estructura XML, catálogos y códigos de error tomados de Greenter)
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/cpe-vigente/rs-193-2020.pdf
  - sources/oficial/cpe-vigente/rs-000003-2023.pdf
  - sources/oficial/cpe-vigente/rs-117-2017.pdf
  - sources/oficial/cpe-vigente/rs-239-2018.pdf
  - sources/oficial/cpe-vigente/cpe-ajustes-validaciones-v20261125.xlsx → sources/texto/cpe-ajustes-validaciones-v20261125.tsv (Excel oficial de validaciones de SUNAT, versión 25-11-2026; nivel A)
  - sources/repos/thegreenter_sunat-catalog/resources/cpe/ (catálogos y códigos de retorno del Excel de SUNAT del 26-08-2026)
  - sources/repos/thegreenter_xml/src/Xml/Templates/invoice2.1.xml.twig
relacionadas: [PE-CPE-001, PE-CPE-003, PE-CPE-004, PE-TRE-002]
---

> **Sobre las fuentes.** Las resoluciones están en `sources/oficial/cpe-vigente/` y su texto en `sources/texto/cpe-vigente-*.txt`. La RS 097-2012 y la RS 300-2014 descargadas son escaneos sin capa de texto, así que no se pudieron leer. Los catálogos y los códigos de error vienen de `greenter/sunat-catalog`, que los genera a partir del Excel "Reglas de validación 26.08.2026" de SUNAT (sha256 en `resources/cpe/source.php`). Son **nivel C** (repositorio maduro): fieles al Excel, pero no son la norma. El Excel original **v25-11-2026** ya está en local (`sources/oficial/cpe-vigente/cpe-ajustes-validaciones-v20261125.xlsx`) y es más nuevo que el que usa Greenter. Las guías de elaboración UBL 2.1 (factura, boleta, NC, ND) son la **versión 1.0 de mayo de 2017**, sin reediciones; SUNAT no publicó guías nuevas para la RS 000048-2026 y los cambios van en el anexo de esa norma y en el Excel. Siguen pendientes de descarga manual porque `cpe.sunat.gob.pe` responde **403** (ver `sources/urls-manual.txt`). Lo que manda en la práctica es el Excel, no la guía.

## Definición funcional

- **Factura electrónica (01).** Se emite solo a adquirentes con RUC. Permite usar crédito fiscal y sustentar gasto o costo (RS 117-2017, arts. 19.2 y 19.3). La serie empieza con `F` y tiene 4 caracteres alfanuméricos, con correlativo de hasta 8 dígitos (nombre de archivo, PE-CPE-004).
- **Boleta de venta electrónica (03).** Se emite a consumidores finales. No da derecho a crédito fiscal ni, en general, sustenta costo o gasto (RS 117-2017, art. 21.2). La serie empieza con `B`.
- Las dos son XML **UBL 2.1** con `CustomizationID` 2.0, firmados con certificado digital (XMLDSig enveloped en `ext:UBLExtensions`). Fuente: plantilla `invoice2.1.xml.twig` de Greenter (nivel B).
- El documento **solo existe como comprobante** si cumple las condiciones de emisión. En SEE-OSE, la factura se tiene por emitida cuando el OSE emite la CDR (RS 117-2017, art. 13.2 a). Si el envío se hace fuera de plazo, **no hay comprobante** aunque se haya entregado al cliente (RS 000003-2023, art. 5, que modifica el art. 15.1 de la RS 117-2017).

## Ámbito y condiciones

### Plazos de envío vigentes (hasta el 31-12-2026)

| Documento | Plazo | Norma |
|---|---|---|
| Factura y nota vinculada (SEE-Del, SEE-SFS, SEE-OSE) | Fecha de emisión o hasta **3 días calendario** contados desde el día siguiente | RS 000003-2023, arts. 3 a 5 (vigente desde el día siguiente a su publicación, enero de 2023). Antes era "hasta el día siguiente" (RS 193-2020) |
| Boleta y nota vinculada en SEE-OSE, por resumen diario | El día de emisión o hasta el **7.º día calendario** contado desde el día siguiente | RS 117-2017, art. 23.1 |
| Boleta en SEE-OSE, por envío individual (opción) | Mismo plazo que la factura (remite al art. 15.1) | RS 117-2017, art. 15.2 c) |
| Boleta en SEE-Del | Resumen diario o envío individual, hasta 7 días | RS 097-2012, art. 12.2 **[NV]**: el PDF descargado es un escaneo sin texto |
| DAE, recibo de servicios públicos y sus notas | Hasta 7 días | RS 000003-2023, art. 3 |

- Ejemplo: una factura emitida el 2026-12-04 vence el **2026-12-07**, porque se cuentan 3 días calendario desde el 05-12.
- La fecha de emisión puede ser **anterior** al momento en que nace la obligación de emitir, si se quiere anticipar (RS 000003-2023, art. 5, párrafo final).
- Desde el **2027-01-01** el plazo de la factura no cambia (3 días), pero cambian el resumen diario, la baja y la contingencia (PE-CPE-001).

### Boleta: identificación del comprador

- Si el **importe total supera S/ 700.00**, se deben consignar el tipo y número de documento del adquirente. Fuente: código de retorno **2396**, "Si el monto total es mayor a S/. 700.00 debe consignar tipo y numero de documento del adquiriente" (`return-codes.php`, nivel B). La norma de fondo es el RCP, art. 8 **[NV]**: el texto no se descargó.
- Si se consigna el tipo de documento, también debe ir el número, y viceversa (código **3571**).
- Si el DNI corresponde a una persona fallecida a la fecha de emisión, se rechaza (código **2460**).
- **[INFERENCIA]** Por debajo de S/ 700 se puede emitir sin identificar al comprador. El valor exacto que va en `schemeID` en ese caso (p. ej. `0` o `-`) debe tomarse del Excel de validaciones **[NV]**.

### Boleta: resumen diario o envío individual

- En SEE-OSE la regla general es el **resumen diario**. Se puede optar por el envío individual, registrando la opción y su rango de fechas en SOL. El cambio surte efecto al día siguiente (RS 117-2017, art. 15.2 a y b).
- Si se envía más de un resumen del mismo día dentro del plazo, el último **sustituye** al anterior. Si se envía fuera de plazo, el último **reemplaza** al anterior y vale como declaración rectificatoria (art. 23.1).
- Detalle del resumen (RC), sus estados y su ticket: ver PE-CPE-003.

### Obligación de usar OSE

Los emisores que eran principales contribuyentes o agentes de retención o percepción del IGV al 31-12-2018 están obligados a emitir factura, boleta y notas por **SEE-OSE y/o SEE-SOL** desde el 2019-03-01. Quien adquiere esa calidad después queda obligado desde el primer día del cuarto mes siguiente (RS 239-2018, artículo único). El rechazo correspondiente es el código **1078**: "El emisor no se encuentra autorizado a emitir en el SEE-Desde los sistemas del contribuyente". Ver PE-CPE-004.

## Estructura UBL 2.1 por nivel (factura y boleta)

Fuente: `invoice2.1.xml.twig` de Greenter (nivel B) contrastado con los códigos de retorno. La obligatoriedad exacta por campo está en los anexos 1 y 2 de la RS 097-2012 y en el Excel **[NV en norma]**.

### Cabecera

| Dato | Ruta UBL | Regla clave |
|---|---|---|
| Versión UBL y de personalización | `cbc:UBLVersionID` = 2.1; `cbc:CustomizationID` = 2.0 | |
| Serie-correlativo | `cbc:ID` | `F###-NNNNNNNN` / `B###-NNNNNNNN`. Numeración no usada antes (RS 117-2017, art. 13.1 d) |
| Fecha y hora de emisión | `cbc:IssueDate`, `cbc:IssueTime` | Base del cómputo del plazo |
| Fecha de vencimiento | `cbc:DueDate` | Opcional |
| Tipo de documento y de operación | `cbc:InvoiceTypeCode` (01/03) con `@listID` = Cat. 51 | Ver catálogo 51 |
| Leyendas | `cbc:Note` con `@languageLocaleID` = Cat. 52 | 1000 = monto en letras |
| Moneda | `cbc:DocumentCurrencyCode` (ISO 4217, Cat. 02) | |
| Orden de compra y guías | `cac:OrderReference`, `cac:DespatchDocumentReference` (09/31) | Opcionales |
| Documentos relacionados | `cac:AdditionalDocumentReference` (Cat. 12) | Anticipos: 02/03 |
| Emisor | `cac:AccountingSupplierParty`: RUC (`schemeID`=6), razón social, `cac:RegistrationAddress/cbc:AddressTypeCode` (código de establecimiento anexo) | RUC no dado de baja y no "no habido" (art. 13.1) |
| Adquirente | `cac:AccountingCustomerParty`: tipo de documento (Cat. 06) y número, nombre | Factura: RUC (6), salvo excepciones como exportación o turistas (RS 000005-2023 **[NV]**) |
| Medio de pago y detracción | `cac:PaymentMeans` (Cat. 59), `cac:PaymentTerms` | Ver abajo |
| Forma de pago | `cac:PaymentTerms` con `cbc:ID` = `FormaPago` | Ver abajo |
| Anticipos | `cac:PrepaidPayment` | Ver abajo |
| Cargos y descuentos globales | `cac:AllowanceCharge` (Cat. 53, nivel Global) | |
| Totales de tributos | `cac:TaxTotal/cac:TaxSubtotal` por código de tributo (Cat. 05) | |
| Totales monetarios | `cac:LegalMonetaryTotal` | Ver totales |

### Línea (`cac:InvoiceLine`)

| Dato | Ruta | Regla |
|---|---|---|
| Número de ítem | `cbc:ID` | |
| Cantidad y unidad | `cbc:InvoicedQuantity@unitCode` (Cat. 03, UN/ECE Rec. 20) | |
| Valor de venta del ítem (sin IGV) | `cbc:LineExtensionAmount` | = cantidad × valor unitario − descuentos que afectan la base + cargos que afectan la base. Si no cuadra: código 3271 |
| Precio unitario con impuestos | `cac:PricingReference/cac:AlternativeConditionPrice` con `PriceTypeCode` 01 | Si no cuadra con los cálculos: código 3270 |
| Valor referencial (gratuitas) | Igual, con `PriceTypeCode` **02** | Solo en operaciones no onerosas (2425, 2640) |
| Cargos y descuentos del ítem | `cac:AllowanceCharge` (Cat. 53, nivel Ítem: 00, 01, 47, 48) | |
| Impuestos de la línea | `cac:TaxTotal/cac:TaxSubtotal` con `cbc:TaxExemptionReasonCode` (Cat. 07) y `cbc:Percent` | Un solo tributo IGV/IVAP/EXO/INA/EXP por línea (3106) |
| ISC | `TaxSubtotal` 2000/EXC con `TierRange` (sistema, Cat. 08) | Va antes del IGV, porque el ISC integra la base del IGV |
| ICBPER | `TaxSubtotal` 7152/OTH con cantidad de bolsas y monto unitario | |
| Descripción, código y precio unitario | `cac:Item/cbc:Description`, `cac:SellersItemIdentification`, `cac:CommodityClassification` (código de producto SUNAT/UNSPSC), `cac:Price/cbc:PriceAmount` (valor unitario sin IGV; **0.00** si es gratuita) | Exportación: código de producto obligatorio (3001) |

### Totales (`cac:LegalMonetaryTotal` y `cac:TaxTotal`)

| Total | Ruta | Validación |
|---|---|---|
| Valor de venta | `cbc:LineExtensionAmount` | Suma de los valores de venta de las líneas onerosas (3084) |
| Total con impuestos | `cbc:TaxInclusiveAmount` | |
| Descuentos y cargos globales que no afectan la base | `cbc:AllowanceTotalAmount`, `cbc:ChargeTotalAmount` | 3086 y 3087 |
| Anticipos | `cbc:PrepaidAmount` | 4044 |
| Redondeo | `cbc:PayableRoundingAmount` | Valor absoluto ≤ 1,00; si es mayor, error 3303 (Excel 25-11-2026, hoja Factura2_0, campo 56) |
| Importe total | `cbc:PayableAmount` | = valores de venta + tributos + cargos − descuentos que no afectan la base (2519) |
| Subtotales por tributo | `TaxSubtotal` 1000, 1016, 2000, 7152, 9995, 9996, 9997, 9998, 9999 | Cada total debe ser la suma de sus líneas: 3038 IGV, 3039 gravadas, 3040 exportación, 3041 inafectas, 3042 exoneradas, 3057 gratuitas, 3112 IGV gratuito, 3306 ICBPER, 3048 ISC |

## Catálogos clave (Excel del 26-08-2026, vía Greenter, nivel B)

### Catálogo 51 — Tipo de operación (selección)

| Código | Descripción | Comprobantes |
|---|---|---|
| 0101 | Venta interna no sujeta a detracción o percepción | Factura, boleta |
| 0112 | Venta interna que sustenta gastos deducibles de persona natural | Factura |
| 0113 | Venta interna NRUS | Boleta |
| 0200 | Exportación de bienes | Factura, boleta |
| 0201–0208 | Exportación de servicios (varios supuestos) | Según código |
| 0401 | Ventas a no domiciliados que no califican como exportación | Factura, boleta |
| 1001 | Operación sujeta a detracción | Factura, boleta |
| 1002 / 1003 / 1004 | Detracción: recursos hidrobiológicos / transporte de pasajeros / transporte de carga | Factura, boleta |
| 2001 | Operación sujeta a percepción | Factura, boleta |
| 2106 | Venta nacional a turistas (Tax Free) | Factura |

### Catálogo 07 — Afectación del IGV y su tratamiento

| Código | Descripción | Tributo (Cat. 05) | Tratamiento en la línea |
|---|---|---|---|
| 10 | Gravado – operación onerosa | 1000 IGV/VAT | IGV = base × 18 %; suma al importe total |
| 11–16 | Gravado – retiros (premio, donación, retiro, publicidad, bonificación, entrega a trabajadores) | **9996** GRA/FRE | IGV calculado sobre el valor referencial, **no se cobra**; `PriceAmount` = 0.00 y valor referencial con `PriceTypeCode` 02 |
| 17 | Gravado – IVAP | 1016 o 9996 | Tasa del IVAP (no 18 %) |
| 20 | Exonerado – operación onerosa | 9997 EXO/VAT | IGV 0.00 (3101, 3110) |
| 21 | Exonerado – transferencia gratuita | 9996 | Gratuita sin IGV |
| 30 | Inafecto – operación onerosa | 9998 INA/FRE | IGV 0.00 |
| 31–36 | Inafecto – retiros (bonificación, retiro, muestras médicas, convenio colectivo, premio, publicidad) | 9996 | Gratuita sin IGV |
| 37 | Inafecto – transferencia gratuita | 9996 | Gratuita sin IGV |
| 40 | Exportación de bienes o servicios | 9995 EXP/FRE (o 9996 si es gratuita) | IGV 0.00. Si el tipo de operación es de exportación, la afectación debe ser 40 (2642) |

**Reglas de las gratuitas** (códigos de retorno, nivel B):

- Valor referencial con `PriceTypeCode` 02, mayor que 0 y afectación distinta de 10, 20 y 30 (2425).
- Total de gratuitas mayor que cero (2641).
- Leyenda **1002** "Transferencia gratuita…" exige total de gratuitas (2416).
- Si se usa esa leyenda, **todos** los ítems deben ser no onerosos (4025).
- El IGV de las gratuitas gravadas (11–16) se informa en el subtotal 9996 y su total debe cuadrar con las líneas (3112).
- Para exoneradas, inafectas y exportación, el IGV es 0.00 (3000, 3101, 3110).
- **[INFERENCIA]** El IGV de un retiro gravado lo asume el emisor (art. 3 de la Ley del IGV, sobre el retiro de bienes). El ERP debe generar el asiento de IGV por pagar sin cuenta por cobrar (ver Impacto contable).

### Catálogo 53 — Cargos y descuentos

| Nivel | Códigos |
|---|---|
| Ítem | 00 descuento que afecta la base del IGV/IVAP; 01 descuento que no la afecta; 47 cargo que afecta la base; 48 cargo que no la afecta; 07 y 54 factores del DU 010-2004 |
| Global | 02 descuento global que afecta la base; 03 que no la afecta; **04 / 05 / 06 descuento global por anticipo gravado / exonerado / inafecto**; 20 anticipo de ISC; 45 FISE; 46 recargo al consumo y/o propinas; 49 / 50 cargos globales que afectan o no la base; **51 / 52 / 53 percepción**; 61 / 62 / 63 retenciones |

Se informan en `cac:AllowanceCharge` con `ChargeIndicator` (true = cargo, false = descuento), `MultiplierFactorNumeric` (factor), `Amount` y `BaseAmount`. Los totales deben cuadrar con las líneas (3075–3082) y con los globales (3086, 3087).

### Catálogo 52 — Leyendas (selección)

1000 monto en letras · 1002 transferencia gratuita · 2000 comprobante de percepción · 2001, 2002, 2003 Amazonía (exigen total exonerado mayor que 0: 3283–3285) · 2004 agencia de viaje, paquete turístico · 2005 venta itinerante · **2006 operación sujeta a detracción** · 2007 IVAP · 2008 zona comercial de Tacna · 2011 exportación de servicios, DLeg 919.

## Forma de pago: contado o crédito con cuotas

Norma: RS 193-2020, art. 2.1 (texto para SEE-SOL) y art. 3.3 (modifica el anexo 1 de la RS 097-2012, ítems 64-A, 64-B y 88 a 91). Vigente desde el **2021-04-01**.

- **Contado:** el importe total se paga en la fecha de emisión.
- **Crédito:** el importe se paga, total o parcialmente, después de la emisión. Hay que informar el **monto neto pendiente de pago** y la fecha y el monto del pago único o de cada cuota.
- El monto neto pendiente **excluye** las retenciones del IGV, el depósito de detracción y "otras deducciones" (RS 193-2020, art. 2.1 s.ii).
- **XML** (Greenter, nivel B):
  - `cac:PaymentTerms` con `cbc:ID`=`FormaPago`, `cbc:PaymentMeansID`=`Contado` o `Credito` y `cbc:Amount` = monto neto pendiente;
  - un `cac:PaymentTerms` adicional por cuota, con `PaymentMeansID`=`Cuota001`, `Cuota002`…, `Amount` y `PaymentDueDate`.
- **Validaciones** (nivel B):
  - si es crédito, se exigen al menos una cuota (3249) y el monto neto pendiente (3251);
  - no puede haber cuotas si es contado (3252);
  - la suma de las cuotas debe ser igual al neto pendiente (3319);
  - el neto debe ser ≤ al importe total (3265, 3320);
  - la fecha de cada cuota debe ser **posterior** a la emisión (3267, 3321);
  - los identificadores de cuota no se repiten (3248);
  - la forma de pago y la cuota no pueden ir en el mismo `PaymentTerms` (3461).
- Si la operación es sujeta a percepción, la percepción solo se informa en la venta al contado (3330, 3309).
- Para corregir la forma de pago, el neto o las cuotas se usa la **NC motivo 13** (PE-CPE-003).

## Detracción en el CPE

- Tipo de operación **1001** (o 1002, 1003, 1004) y leyenda **2006**.
- **XML** (Greenter, nivel B):
  - `cac:PaymentMeans` con `cbc:ID`=`Detraccion`, `PaymentMeansCode` (Cat. 59) y `cac:PayeeFinancialAccount/cbc:ID` = **cuenta del proveedor en el Banco de la Nación**;
  - `cac:PaymentTerms` con `cbc:ID`=`Detraccion`, `PaymentMeansID` = **código del bien o servicio (Cat. 54)**, `PaymentPercent` (tasa) y `Amount` en **PEN**.
- **Validaciones** (nivel B):
  - el código debe existir (3033) y corresponder al tipo de operación (3127–3129);
  - se exigen cuenta y monto (3034, 3035, 3313, 3314);
  - la tasa debe ser la esperada (3062);
  - la moneda del monto debe ser PEN (3208), aunque la factura esté en USD.
- Transporte de carga (1004): origen, destino, detalle del viaje y valores referenciales (3116–3126). Recursos hidrobiológicos (1002): matrícula y nombre de la embarcación, especie, lugar y fecha de descarga (3063, 3130–3134).
- Las tasas y los montos mínimos están en la RS 183-2004 y sus anexos, que no forman parte de esta ficha. SUNAT anunció cambios de tasas en septiembre de 2026 **[NV]**. El ERP debe leerlos de una tabla con vigencia.
- El depósito por pago masivo se describe en PE-TRE-002.

## Anticipos

- **Factura del anticipo:** factura normal por el monto recibido, gravada si corresponde.
- **Factura final:**
  - referencia a cada anticipo en `cac:AdditionalDocumentReference` (Cat. 12: **02** factura por anticipos, **03** boleta por anticipos) y en `cac:PrepaidPayment` (`cbc:ID` = serie-número, `PaidAmount`);
  - descuento global **04** (gravado), **05** (exonerado) o **06** (inafecto) por el valor del anticipo sin IGV;
  - `LegalMonetaryTotal/cbc:PrepaidAmount` = suma de los anticipos.
- **Validaciones** (nivel B):
  - la factura de anticipo debe existir y no estar de baja (2506, 3218, 3219);
  - el total de anticipos debe ser igual a la suma por documento (2509, 4044);
  - si hay descuento global por anticipo, debe haber total de anticipos y viceversa (3282, 3287, 3220);
  - el RUC emisor del anticipo tiene `schemeID` 6 (2520);
  - los identificadores de pago no se repiten (3212, 3215).
- Relación en la factura final (Excel v25-11-2026, **ERR-3280**, tolerancia ±1): `PayableAmount` = `TaxInclusiveAmount` (total precio de venta) + `ChargeTotalAmount` (cargos que no afectan la base) − `AllowanceTotalAmount` (descuentos que no afectan la base) − `PrepaidAmount` (total anticipos) + `PayableRoundingAmount`. `PrepaidAmount` debe igualar la suma de los anticipos (**ERR-2509**), y si hay descuentos globales por anticipo (códigos 04, 05, 06 o 20) tiene que existir y ser mayor que cero (**ERR-3282**). El caso 6 da la aritmética económica.

## Exportación

- Tipo de operación 0200 (bienes) o 0201–0208 (servicios). Afectación **40** y tributo 9995. IGV 0.00.
- El adquirente es no domiciliado: tipo de documento distinto de RUC según el Cat. 06 **[NV: regla exacta]**.
- Código de producto obligatorio (3001). En ciertos casos se exige el número de DAM (2767) **[NV: en qué supuestos]**.
- Exportación de servicios: leyenda 2011 si aplica el DLeg 919 **[NV: cuándo es obligatoria]**.
- Ajustes posteriores: NC motivo 11 o ND motivo 11 (PE-CPE-003).

## ISC e ICBPER en la línea

- **ISC (2000/EXC):** sistema según el Cat. 08 (al valor, específico o al precio de venta al público). El ISC forma parte de la base del IGV: base IGV = valor de venta + ISC **[INFERENCIA de la Ley del IGV, art. 13; confirmar]**. Los totales deben cuadrar (3045, 3048).
- **ICBPER (7152/OTH):** monto = número de bolsas × tasa vigente. Fuera del IGV. El total debe cuadrar (3306).
  - No aplica a sujetos del NRUS (3240). Hay código de "impuesto no vigente" (2949).
  - Tasa: **S/ 0.50 por bolsa desde 2023** según la Ley 30884 **[NV: no descargada]**. Ojo: openubl xhandler usa 0.20 por defecto (`xhandler-rust/xhandler/src/xbuilder/enricher/mod.rs`), es decir, la tasa de 2020. El ERP debe tenerla parametrizada por fecha.

## Redondeos y tolerancias

- Importes con 2 decimales en el XML. Valores unitarios hasta 10 decimales **[NV: formato exacto en el Excel]**.
- **Regla recomendada para el ERP** [INFERENCIA, coherente con los códigos 3038 y 3039]:
  1. Calcular por línea: base = redondear(cantidad × valor unitario, 2) e IGV = redondear(base × 0.18, 2).
  2. Totales = suma de las líneas redondeadas.
  3. Comprobar que el IGV total difiere de redondear(total de bases × 0.18, 2) en menos de 1.00.
- **Tolerancia SUNAT: ± 1,00**, confirmada en el Excel del 25-11-2026 (hoja Factura2_0). Son **errores** si se exceden: precio unitario (3270), valor de venta por ítem (3271), IGV de línea (3103), ISC (3108), otros tributos (3109), totales por tipo de operación (3273-3277), total valor de venta (3278), subtotal (3279), importe total (3280), cargos y descuentos (3290, 3300, 3301), IGV total (3291) y sumatorias de tributos (3292, 3294). El ICBPER total (3306) se compara **sin tolerancia**.
- Desde el 1-1-2027, la tolerancia del IGV en el **resumen diario** (OBS-4019) se reduce a **1 sol** y se calcula con la tasa declarada (Excel, Control de Cambios, 25-11-2026).
  - La 4232 es una observación (≥ 4000): no rechaza.
  - Las 3xxx son rechazos (rango 2000–3999, según `ReturnCodeType.php` de sunat-catalog).
- **Modo de redondeo (pendiente de decisión):** los casos de esta ficha usan la mitad hacia arriba. OpenUBL (`xhandler-rust/xhandler/src/xbuilder/renderer/mod.rs`) calcula con precisión completa y redondea una sola vez al escribir el XML con `rust_decimal::round_dp`, que aplica **redondeo bancario** (mitad al par): 10,125 da 10,12 y no 10,13. Ninguna fuente local dice qué modo usa el validador de SUNAT **[NV]**. El ERP debe fijar un solo modo y probarlo en beta con importes terminados en 5 en la tercera decimal.
- **Precio unitario con IGV:** se redondea a 2 decimales; no se recalcula la línea desde ese precio (caso 1, línea B).
- **Redondeo del importe total** (`PayableRoundingAmount`): admitido con valor absoluto de hasta **1,00** (3303). Útil en boletas al contado en efectivo.

## Excepciones

- **Contingencia** (falla del sistema o de la conexión): reglas en PE-CPE-003.
- **Nuevo RUS:** usa boleta; tipo de operación 0113 y sin ICBPER (3240).
- **Turistas, Tax Free** (2106): RS 000005-2023 **[NV]**.
- **Empresas supervisadas por la SBS y AFP:** tienen su propio SEE (código 1080). No se cubren aquí.

## Entidades y estados

- **Comprobante:** borrador → firmado → enviado → `aceptado` | `aceptado con observaciones` (CDR ≥ 4000) | `rechazado` (2000–3999) | `excepción` (0100–1999, sin CDR: reintentar o corregir) | `fuera de plazo` (no es comprobante).
  - Después de aceptado: `de baja` o `anulado por NC`.
  - Una numeración rechazada **no se reutiliza**: el código 1032 dice "El comprobante ya esta informado y se encuentra con estado anulado o rechazado" (nivel B) **[NV en norma]**.
- **Datos maestros que el ERP necesita:**
  - por cliente: tipo y número de documento, condición de agente de retención o percepción;
  - por producto: afectación por defecto (Cat. 07), código de producto SUNAT, código de detracción (Cat. 54), sujeto a ISC (sistema y tasa), bolsa plástica (ICBPER);
  - del emisor: cuenta BN de detracciones;
  - tablas con vigencia: IGV, ICBPER y tasas de detracción.
- **Cuotas:** una entidad hija por comprobante (número, fecha, monto), que alimenta las cuentas por cobrar.

## Integraciones (mecanismo)

Envío por SOAP (`sendBill`) a SUNAT, a un OSE o mediante un PSE; el resumen diario por `sendSummary` con ticket. Ver PE-CPE-004 y PE-CPE-003.

## Impacto contable (cuentas PCGE 2019; equivalencia con PCGE 2026 **[NV]**)

| Operación | Debe | Haber |
|---|---|---|
| Venta gravada (factura o boleta) | 1212 Emitidas en cartera (total) | 70xx Ventas (base), 40111 IGV – Cuenta propia (IGV) |
| ICBPER cobrado | 1212 | 4018x Otros impuestos (ICBPER) **[NV: subcuenta]** |
| ISC cobrado | 1212 | 4012 Impuesto selectivo al consumo |
| Exportación | 1212 (moneda extranjera) | 70xx (subcuenta de exterior) |
| Descuento global que afecta la base (02) | Se registra neto: menor 70 y menor 40111 | |
| Descuento que no afecta la base (03) | 1212 menor; si es financiero, 675 Descuentos concedidos por pronto pago | |
| Anticipo recibido (factura de anticipo) | 1212 | 122 Anticipos de clientes (base), 40111 (IGV) |
| Aplicación del anticipo en la factura final | 122 (base del anticipo) + 1212 por el saldo | 70xx (base total), 40111 (IGV del saldo) |
| Transferencia gratuita o retiro gravado (11–16) | 6411 IGV y selectivo (IGV asumido) | 40111 |
| Costo del bien retirado o bonificado | 659x / 69x según política | 20x Mercaderías |
| Detracción: el cliente deposita en la cuenta BN del emisor | 1042 Cuentas corrientes para fines específicos (BN detracciones; PCGE 2019, cuenta 104; igual que PE-ACC-002) | 1212 |
| Percepción cobrada (agente) | 1212 | 40113 IGV – Régimen de percepciones |

## Casos de prueba (datos sintéticos; IGV 18 %, redondeo a 2 decimales con media hacia arriba)

1. **Factura gravada con 3 líneas** (RUC sintético 20000000001):
   - A: 10 × 15.50 = 155.00, IGV 27.90.
   - B: 3 × 42.37 = 127.11, IGV 22.88.
   - C: 1 × 250.00 = 250.00, IGV 45.00.
   - Gravadas 532.11; IGV por suma de líneas 95.78, igual a redondear(532.11 × 0.18) = 95.78. **Total 627.89.**
   - Precio unitario de B con IGV = redondear(42.37 × 1.18) = 50.00. Aunque 3 × 50.00 = 150.00 y la línea suma 149.99, se debe aceptar porque no se recalcula desde el precio redondeado.
2. **Factura con detracción a crédito** (servicio Cat. 54 código 037, tasa ilustrativa 12 % **[NV]**):
   - Base 1,000.00; IGV 180.00; total 1,180.00.
   - Detracción 1,180.00 × 0.12 = 141.60 PEN (tipo 1001 y leyenda 2006).
   - Neto pendiente = 1,180.00 − 141.60 = 1,038.40; dos cuotas de 519.20 con fechas posteriores a la emisión. Suma 1,038.40 (3319 OK).
   - Para el depósito, el monto se redondea según PE-TRE-002 **[NV]**.
3. **Boleta mixta con ICBPER** (sin identificar al comprador porque es menor de S/ 700):
   - Gravado 2 × 8.47 = 16.94, IGV 3.05.
   - Bolsa gravada 2 × 0.10 = 0.20, IGV 0.04.
   - Exonerado 1 × 25.00 = 25.00.
   - ICBPER 2 × 0.50 = 1.00.
   - Gravadas 17.14; IGV 3.09 (igual a redondear(17.14 × 0.18) = 3.09). **Total 17.14 + 3.09 + 25.00 + 1.00 = 46.23.**
4. **Boleta de S/ 700.01 sin documento del comprador:** el ERP la bloquea antes de enviar (2396). Con S/ 700.00 exactos se permite, porque la regla es "mayor a".
5. **Bonificación gravada (15):**
   - 5 × valor referencial 20.00 = 100.00 gratuitas; IGV 18.00 en el subtotal 9996.
   - `PriceAmount` 0.00 y leyenda 1002. `PayableAmount` 0.00.
   - Asiento: 6411 a 40111 por 18.00.
6. **Factura final con anticipo:**
   - Anticipo previo F001-10: base 2,000.00, IGV 360.00, total 2,360.00.
   - Factura final: base 10,000.00; descuento global 04 por 2,000.00; base neta 8,000.00; IGV 1,440.00; saldo por cobrar 9,440.00; `PrepaidAmount` 2,360.00.
   - Control: 2,360.00 + 9,440.00 = 11,800.00 = 10,000.00 × 1.18. La ubicación exacta en `LegalMonetaryTotal` está **[NV]**.
7. **Descuento global del 5 % que afecta la base (02):** gravadas 1,000.00; descuento 50.00 (`BaseAmount` 1,000.00, factor 0.05); base 950.00; IGV 171.00; **total 1,121.00.**
8. **ISC al valor 30 %:** valor 100.00; ISC 30.00; base del IGV 130.00; IGV 23.40; **total 153.40** **[INFERENCIA sobre la base]**.
9. **Plazo:**
   - Factura emitida el 2026-12-04 y enviada el 2026-12-07: dentro de plazo.
   - Enviada el 2026-12-08: el ERP la bloquea y alerta, porque ya no es comprobante.
   - Resumen de boletas del 2026-12-04: vence el 2026-12-11.
10. **Crédito con cuota fechada el mismo día de la emisión:** el ERP la bloquea (3267).
11. **Exportación con afectación 10:** el ERP la bloquea (2642).

## Preguntas abiertas para el especialista

1. Resuelto el 2026-12-08: ± 1,00 (ver Redondeos y tolerancias). Con ese margen, la diferencia entre redondeo bancario y mitad hacia arriba (máximo 0,01 por importe) no provoca rechazo; aun así hay que fijar un solo modo.
2. Factura final con anticipo: ¿`PayableAmount` = `TaxInclusiveAmount` − `PrepaidAmount`, o el descuento 04 ya lo neutraliza?
3. Resuelto el 2026-12-08: valor absoluto ≤ 1,00 (3303).
4. ¿Qué tasa de ICBPER rige hoy y cuál es la norma que la fija?
5. ¿Qué código de documento se usa en una boleta anónima menor de S/ 700?
6. ¿Cuál es el plazo de la boleta en SEE-Del según el texto vigente de la RS 097-2012, art. 12.2? El PDF es un escaneo.
7. ¿Con qué cuentas exactas del PCGE 2026 se registran el ICBPER, la cuenta de detracciones y el IGV de retiros?
