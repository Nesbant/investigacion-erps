# RS 000048-2026/SUNAT — Anexo, parte 2 (líneas 1011–2351)

Fuente: `sources/texto/rs-000048-2026-anexo.txt` (pdftotext -layout). Las citas `L.nnnn` son líneas aproximadas de ese archivo.
Contexto: la RS 000143-2026/SUNAT posterga la vigencia de la RS 048 a 2027 (dato del encargo, no figura en este tramo).

Convenciones: **M** = mandatorio, **C** = condicional. `[INFERENCIA]` = interpretación propia, no literal. `[ILEGIBLE]` = no se pudo reconstruir.
El texto solo reproduce los fragmentos que se modifican; `(…)` en el original indica que el resto del anexo vigente no cambia [INFERENCIA].
**En este tramo no aparece ningún código de error nuevo.**

Siglas: SEE = Sistema de Emisión Electrónica; OSE = Operador de Servicios Electrónicos; PSE = Proveedor de Servicios Electrónicos; DOAE = Documento de Atribución Electrónica (tipo 25); DAE = Documento Autorizado Electrónico; SEAE = servicio aeroportuario (DAE-SEAE, tipo 56) [INFERENCIA sobre el significado de SEAE: por el contenido del formato, aeropuertos/pasajeros]; CCE = contrato de colaboración empresarial.

---

## 1. Mapa del tramo

En el texto, el encabezado “ANEXO N.º x” de la RS 048 viene seguido del anexo de la norma que se sustituye o modifica:

| Anexo RS 048 | Anexo que modifica | Tema | Líneas |
|---|---|---|---|
| (antes del IX) | Anexo N.º 6 | Aspectos técnicos SEE – Del contribuyente (WS-Security, nombres de archivo, lotes) | 1011–1111 |
| IX | Anexo N.º 8 | Catálogos 01, 10, 11, 51 | 1112–1176 |
| X | Anexo N.º G (UBL 2.0) | Resumen diario: gratuitas e IGV de gratuitas | 1177–1223 |
| XI | Anexo N.º G-A (UBL 2.1) | Factura, boleta, NC, ND: bloque CCE; formato DAE-SEAE; formato DOAE | 1224–1734 |
| XII | Anexo N.º 10 | Comunicación de baja | 1735–1766 |
| XIII / XIV | Anexos N.º 23 y 24 | Recibo electrónico SP / SP de gas natural: serie | 1767–1817 |
| XV / XVI | Anexos N.º 25 y 26 | DAE del operador y del partícipe / DAE del adquirente: serie | 1818–1862 |
| XVII | Anexo I y Anexo IV (SFS / facturador) | Archivo plano/JSON `.CCE`; resumen diario `.RDI` y `.TRD` | 1863–2020 |
| XVIII | Anexo B | Aspectos técnicos del emisor al enviar al OSE: nombres de archivo | 2021–2104 |
| XIX | Anexo C | Aspectos técnicos del OSE: envíos a SUNAT, nombres de archivo | 2105–2177 |
| XX | Anexo N.º 1 | Recibo electrónico de servicios públicos y notas | 2178–2229 |
| XXI | Anexo N.º 3 | Comprobante de empresas supervisadas SBS (sistema financiero, seguros, cooperativas) | 2230–2289 |
| XXII | Anexo N.º 4 | Comprobante de empresas supervisadas SBS (AFP) | 2290–2351 |

[INFERENCIA] El Anexo I y el Anexo IV corresponden a las especificaciones de archivos TXT/JSON del facturador SUNAT (SFS), por los nombres `.CCE`, `.RDI` y `.TRD` y las columnas “Archivo Texto / Archivo JSON”.

---

## 2. Anexo N.º 6 — Aspectos técnicos SEE – Del contribuyente (L.1011–1111)

**Propósito y alcance:** reglas de envío por servicio web a SUNAT para emisores en SEE-Del contribuyente.

### 2.1 WS-Security (6.1.2, L.1020–1026)
- Protocolo WS-Security, modelo UsernameToken; credenciales = usuario y Clave SOL del emisor.
- Si se usa PSE, las credenciales son las del PSE.
- **Nuevo:** “No aplica para el Documento de Atribución Electrónica”. El DOAE se envía con las credenciales del propio emisor aunque este use un PSE [INFERENCIA].

### 2.2 Nombre del archivo XML/ZIP (6.1.3 b.1, L.1028–1080)
Aplica a factura, boleta, notas, liquidación de compra, guía de remisión, **DOAE**, **DAE** y DJ informativa por contingencia enviados individualmente.

Patrón: `RRRRRRRRRRR-TT-SSSS-C{1..8}.EXT`

| Posición | Nemotécnico | Regla |
|---|---|---|
| 01–11 | RUC | RUC del emisor |
| 12 | `-` | |
| 13–14 | TT | Tipo de documento (Catálogo 01) |
| 15 | `-` | |
| 16–19 | Serie | `FAAA`, `BAAA`, `CAAA` (DAE-SEAE), `LAAA` (liquidación de compra), `GAAA` (guía) o `NNNN` (DJ por contingencia de documentos impresos o importados por imprenta). La serie numérica debe estar autorizada por SUNAT, salvo en la DJ por contingencia del tipo “28” |
| 20 | `-` | |
| 21–28 | Correlativo | 1 a 8 dígitos; **1 a 9 para DAE-SEAE** |
| 29–32 | `.XML` / `.ZIP` | Posiciones variables según la longitud del correlativo |

Ejemplo literal: `20100066603-01-F001-1.ZIP` / `.XML`.
**Nuevo:** la serie `C` del DAE-SEAE, el correlativo de 9 dígitos y la inclusión del DOAE y los DAE.
[INFERENCIA] No se indica la letra de serie del DOAE (tipo 25). La lista de letras no lo cubre explícitamente. Ver preguntas abiertas.

### 2.3 Envío por lotes (b.4.2, L.1082–1111)
1. Máximo 1000 XML por lote.
2. Todos los XML del lote: misma fecha de emisión y mismo RUC.
3. Cada XML firmado por el emisor o por el PSE autorizado, salvo el DOAE, que no admite firma del PSE [INFERENCIA sobre el alcance de “esto último no aplica”].
4. Cada XML se valida igual que en un envío unitario.
5. Sin numeración duplicada (serie y correlativo) dentro del lote: se rechazan los duplicados.
6. Cada XML se nombra según b.1.
7. ID del lote con correlativo diario y único: `RUC-LT-AAAAMMDD-n` (p. ej. `20100066603-LT-20110522-1`).
8. Rechazo parcial: solo se rechaza el XML que incumple y el resto se procesa.

---

## 3. Anexo N.º 8 — Catálogos (L.1112–1176)

| Catálogo | Código | Descripción | Línea | Cambio |
|---|---|---|---|---|
| 01 Tipo de documento | 25 | Documento de atribución | 1123 | Se lista como modificado o añadido [INFERENCIA: el código 25 ya existía; se reafirma para el DOAE] |
| 01 | **56** | Comprobante de pago SEAE / DAE-SEAE | 1125 | Nuevo [INFERENCIA] |
| 10 Tipo de nota de débito | 03 | Otros conceptos | 1140 | Se reproduce como contexto |
| 10 | **13** | **Penalidades** | 1143 | **Nuevo**: afecta a cualquier emisor de ND |
| 11 Tipo de valor de venta (resumen diario) | **06** | Gratuitas - Gravadas | 1154 | Nuevo |
| 11 | **07** | Gratuitas - Exoneradas | 1155 | Nuevo |
| 11 | **08** | Gratuitas - Inafectas | 1156 | Nuevo |
| 11 | **09** | Gratuitas - Exportaciones | 1157 | Nuevo |
| 51 Tipo de operación | 0101 | Venta interna no sujeta a detracción, retención o percepción; tipo de comprobante asociado: **Factura, Boletas** | 1172 | Se precisa la descripción y la columna “Tipo de comprobante asociado” [INFERENCIA: antes decía “Venta interna”] |

---

## 4. Anexo N.º G (UBL 2.0) — Resumen diario de boletas y notas (L.1177–1223)

| N.º | Dato | Nivel | Cond. | Tipo | Formato | Ruta UBL |
|---|---|---|---|---|---|---|
| 10.3 | Apellidos y nombres o razón social del adquirente o usuario | Ítem | C | an..250 | | `/SummaryDocuments/sac:SummaryDocumentsLine/cac:AccountingCustomerParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName` |
| 18 | Operaciones gratuitas gravadas, exoneradas, inafectas y de exportación | — | C | Nodo | | `/SummaryDocuments/sac:SummaryDocumentsLine/sac:BillingPayment` (con el código del Catálogo 11, 06–09) [INFERENCIA sobre el uso del catálogo] |
| 21.1 | Total IGV/IVAP | Ítem | M | an..15 | n(12,2) | `.../cac:TaxTotal/cbc:TaxAmount`; `.../cac:TaxSubtotal/cbc:TaxAmount`; tasa `.../cac:TaxSubtotal/cac:TaxCategory/cbc:Percent` an..9 n(3,5) |
| 25 | IGV gratuitas | — | C | Nodo | | `/SummaryDocuments/sac:SummaryDocumentsLine/cac:TaxTotal` |
| 25.1 | Total IGV gratuitas | Ítem | M | an..15 | n(12,2) | `cac:TaxTotal/cbc:TaxAmount`; `cac:TaxSubtotal/cbc:TaxAmount`; `cac:TaxCategory/cbc:Percent` an..9 n(3,5) |
| 25.2 | Código de tributo | | | an4 | Cat. 05 | `.../cac:TaxCategory/cac:TaxScheme/cbc:ID` |
| 25.3 | Nombre de tributo | | | an..10 | Cat. 05 | `.../cac:TaxScheme/cbc:Name` |
| 25.4 | Código internacional | | | an3 | Cat. 05 | `.../cac:TaxScheme/cbc:TaxTypeCode` |

**Novedades:** el nombre del adquirente pasa a ser un dato del resumen (C); se informan los totales de gratuitas desagregados en 4 tipos y el IGV de gratuitas en un `TaxTotal` propio; se agrega la tasa (`Percent`) al IGV/IVAP.
[INFERENCIA] El código de tributo de 25.2 sería 9996 (gratuito), como sugiere la columna “Tasa del tributo (1000, 2000, 9996)” del Anexo IV (L.2007).

---

## 5. Anexo N.º G-A (UBL 2.1) — Bloque CCE sin contabilidad independiente (L.1224–1419)

**A quién aplica:**
- (a) emisor **partícipe** de un CCE sin contabilidad independiente que vende o presta servicios como parte del contrato → tipo `1 - Ventas`;
- (b) emisor **proveedor** que vende o presta servicios a un adquirente o usuario que integra el contrato → tipo `2 - Adquisiciones`. El caso (b) afecta a **cualquier proveedor** que facture a un partícipe de un consorcio [INFERENCIA].

### 5.1 Estructura común (`{Raíz}` = `/Invoice`, `/CreditNote` o `/DebitNote`)

| Dato | Nivel | Cond. | Tipo | Valor / formato | Ruta |
|---|---|---|---|---|---|
| Tipo de contrato | Global | C | n1 | `1` (partícipe, ventas) / `2` (proveedor, adquisiciones) | `{Raíz}/cac:ContractDocumentReference/cbc:DocumentTypeCode` |
| Número o denominación del contrato | Global | C | an..50 (ver nota) | | `{Raíz}/cac:ContractDocumentReference/cbc:ID` |
| Tipo o descripción del contrato | Global | C | an..250 | | `{Raíz}/cac:ContractDocumentReference/cbc:DocumentDescription` |
| % de participación (del emisor como partícipe, en (a); del adquirente o usuario, en (b)) | Global | C | an..5 | n(2,2) | `{Raíz}/cac:ContractDocumentReference/cac:IssuerParty/cac:PartyLegalEntity/cac:ShareholderParty/cbc:PartecipationPercent` |

Numeración de los campos en cada formato:

| Comprobante | (a) Partícipe | (b) Proveedor | Líneas |
|---|---|---|---|
| Factura | 177, 178, 179 | 180, 181, 182 | 1234–1267 |
| Boleta | 132, 133, 134 | 135, 136, 137 | 1297–1330 |
| Nota de crédito | 64, 65, 66 | 67, 68, 69 | 1344–1373 |
| Nota de débito | 61, 62, 63 | 64, 65, 66 | 1388–1415 |

Observaciones literales:
- Factura (a), campo 177: aparecen **an..30 y an..50** juntos (L.1240–1241); en los demás casos solo an..50. [ILEGIBLE] cuál aplica al número de contrato. El Anexo I (SFS) usa an..30 (L.1880).
- Boleta (b), campo 135: la ruta `DocumentTypeCode` se rotula “(Tipo de operación)” en lugar de “(Tipo de contrato)” (L.1318). Es un error de rotulado [INFERENCIA].
- ND (b), campo 64: la ruta del número de contrato dice `/CreditNote/...` (L.1408). Debe ser `/DebitNote/...` [INFERENCIA: errata].
- La etiqueta se escribe **`PartecipationPercent`** (con “e”), igual que en el estándar UBL 2.1. Hay que respetarla así.
- Formato n(2,2) del porcentaje: hasta 2 enteros y 2 decimales, sin que se indique cómo se expresa el 100 % [INFERENCIA].

---

## 6. Anexo N.º G-A f) — Documento Autorizado Electrónico SEAE (L.1423–1594)

**Propósito:** formato UBL 2.1 del DAE-SEAE, emitido por el operador aeroportuario por el servicio a pasajeros [INFERENCIA por campos de vuelo, asiento y boleto]. Raíz `Invoice`. **Sectorial (aeropuertos).**

| N.º | Dato | Nivel | Cond. | Tipo | Valor | Ruta |
|---|---|---|---|---|---|---|
| 1 | Versión UBL | Global | M | an3 | "2.1" | `/Invoice/cbc:UBLVersionID` |
| 2 | Versión de la estructura | Global | M | an3 | "2.0"; @schemeAgencyName "PE:SUNAT" (C) | `/Invoice/cbc:CustomizationID` |
| 3 | Serie-número | Global | M | an..14 | `<Serie>-<Número>` | `/Invoice/cbc:ID` |
| 4 | Fecha de emisión | Global | M | an10 | YYYY-MM-DD | `/Invoice/cbc:IssueDate` |
| 5 | Hora de emisión | Global | M | an8 | hh:mm:ss | `/Invoice/cbc:IssueTime` |
| 6 | Tipo de documento | Global | M | an2 | "28" / "56"; atributos de lista Cat. 01 (C) | `/Invoice/cbc:InvoiceTypeCode` |
| 7 | Moneda | Global | M | an3 | Cat. 02 (ISO 4217) | `/Invoice/cbc:DocumentCurrencyCode` |
| 8 | Firma digital | Global | M | an..3000 | | `/Invoice/ext:UBLExtensions/ext:UBLExtension/ext:ExtensionContent/ds:Signature` (el texto dice `ds:SignatureInvoice/cac:Signature`, partido por pdftotext) [INFERENCIA] |
| 9 | RUC del emisor | Global | M | n11; @schemeID n1 "6" | Cat. 06 | `/Invoice/cac:AccountingSupplierParty/cac:Party/cac:PartyIdentification/cbc:ID` |
| 10 | Identificación del aeropuerto | Global | M | [ILEGIBLE tipo] | "6" (?); lista **Catálogo 64 “Codigo de aeropuertos”** | `/Invoice/cac:AccountingSupplierParty/cac:Party/cac:PartyLegalEntity/cac:RegistrationAddress/cbc:AddressTypeCode` |
| 11 | Tipo y número de documento del pasajero | Global | C | an..15; tipo an1 Cat. 06 | | `/Invoice/cac:AccountingCustomerParty/cac:Party/cac:PartyIdentification/cbc:ID` (+@schemeID) |
| 12 | Nombre del pasajero | Global | C | an..250 | | `/Invoice/cac:AccountingCustomerParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName` |
| 13 | Tipo y número de documento del usuario | Global | C | an..15; an1 Cat. 06 | | `/Invoice/cac:AccountingCustomerParty/cac:Party/cac:PartyLegalEntity/cac:ShareholderParty/cac:Party/cac:PartyIdentification/cbc:ID` |
| 14 | Nombre o razón social del usuario | Global | C | an..250 | | `.../cac:ShareholderParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName` |
| 15 | N.º de orden del ítem | Ítem | M | an1 | | `/Invoice/cac:InvoiceLine/cbc:ID` |
| 16 | Tipo de vuelo | Ítem | M | an1 | 1 Nacional, 2 Internacional, 3 Transferencia internacional, 4 Transferencia nacional | `/Invoice/cac:InvoiceLine/cac:Item/cac:AdditionalItemProperty/cbc:Value` |
| 17 | Valor del servicio | Ítem | M | an..15 n(12,2); @currencyID | | `/Invoice/cac:InvoiceLine/cbc:LineExtensionAmount` (el texto dice “Invoce”, errata) |
| 18 | Monto total de tributos | Global | M | an..15 n(12,2) | | `/Invoice/cac:TaxTotal/cbc:TaxAmount` |
| 19 | Total valor del servicio gravado (IGV) | Global | M | an..15 n(12,2) | | `/Invoice/cac:TaxTotal/cac:TaxSubtotal/cbc:TaxableAmount` |
| 20 | Total IGV | Global | [M/C ILEGIBLE] | an..15 n(12,2); código an4 Cat. 05; tasa an9 n(3,5); nombre an..6 (M); código internacional an3 | | `.../cac:TaxSubtotal/cbc:TaxAmount`, `.../cac:TaxCategory/cac:TaxScheme/cbc:ID`, `.../cac:TaxCategory/cbc:Percent`, `.../cbc:Name`, `.../cbc:TaxTypeCode` |
| 21 | Importe total | Global | M | an..15 n(12,2) | | `/Invoice/cac:LegalMonetaryTotal/cbc:PayableAmount` |
| 22 | Compañía de aviación comercial | Ítem | C | @schemeID an1: 1 RUC, 2 código IATA, 3 denominación; ID an..50 | | `/Invoice/cac:InvoiceLine/cac:OriginatorParty/cac:PartyIdentification/cbc:ID` |
| 23 | Número de asiento | Ítem | C | Name an..100 “Número de asiento”; NameCode an4 **“1000”**; Value an..4 | | `cac:InvoiceLine/cac:Item/cac:AdditionalItemProperty` |
| 24 | Número de boleto aéreo | Ítem | C | NameCode **“1001”**; Value an..13 | | idem |
| 25 | Número de vuelo | Ítem | C | NameCode **“1002”**; Value an..10 | | idem |
| 26 | Fecha de vuelo | Ítem | C | NameCode **“1003”**; fecha an10 YYYY-MM-DD | | `.../cac:AdditionalItemProperty/cac:UsabilityPeriod/cbc:StartDate` |
| 27 | Número de tarjeta de embarque | Ítem | C | NameCode **“1004”**; Value an..50 | | idem `cbc:Value` |

Nota: el n.º 6 admite “28” y “56”; el 56 es el nuevo código del Catálogo 01. Catálogo 64 (aeropuertos) se referencia pero su contenido no está en este tramo.

---

## 7. Anexo N.º G-A g) — Documento de Atribución Electrónica, DOAE (L.1599–1734)

**Propósito:** documento que emite el **operador** de un CCE sin contabilidad independiente para atribuir a cada **partícipe** el crédito fiscal, los costos y los gastos del periodo [INFERENCIA sobre el rol del emisor, coherente con los datos “Emisor” y “Partícipe”]. Tipo **25**. Raíz `Invoice`.

| N.º | Dato | Nivel | Cond. | Tipo | Valor | Ruta |
|---|---|---|---|---|---|---|
| 1 | Versión UBL | Global | M | an3 | "2.1" | `/Invoice/cbc:UBLVersionID` |
| 2 | Versión de la estructura | Global | M | an3 | "2.0"; @schemeAgencyName "PE:SUNAT" (C) | `/Invoice/cbc:CustomizationID` |
| 3 | Serie-número | Global | M | an..13 | `<Serie>-<Número>` | `/Invoice/cbc:ID` |
| 4 | **Periodo tributario de atribución** | Global | M | n6 | AAAAMM | `/Invoice/cac:InvoicePeriod/cbc:DescriptionCode` |
| 5 | Fecha de emisión | Global | M | an10 | YYYY-MM-DD | `/Invoice/cbc:IssueDate` |
| 6 | Hora de emisión | Global | **C** | an8 | hh:mm:ss | `/Invoice/cbc:IssueTime` |
| 7 | Tipo de documento | Global | M | an2 | "25"; atributos de Cat. 01 (C) | `/Invoice/cbc:InvoiceTypeCode` |
| 8 | Moneda | Global | M | an3 | Cat. 02 | `/Invoice/cbc:DocumentCurrencyCode` |
| 9 | Firma digital | Global | M | an..3000 | — | — |
| 10 | RUC del emisor | Global | M | an11/n11; @schemeID "6" | Cat. 06 | `/Invoice/cac:AccountingSupplierParty/cac:Party/cac:PartyIdentification/cbc:ID` |
| 11 | Nombre comercial | Global | C | an..250 | | `.../cac:PartyName/cbc:Name` |
| 12 | Razón social del emisor | Global | M | an..250 | | `.../cac:PartyLegalEntity/cbc:RegistrationName` |
| 13 | Domicilio fiscal | Global | C | dirección an..200; urbanización an..25; provincia an..30; ubigeo an6 (Cat. 13, PE:INEI); departamento an..30; distrito an..30; país an2 (Cat. 04, ISO 3166-1) | | `.../cac:PartyLegalEntity/cac:RegistrationAddress/...` (`cac:AddressLine/cbc:Line`, `cbc:CitySubdivisionName`, `cbc:CityName`, `cbc:ID`, `cbc:CountrySubentity`, `cbc:District`, `cac:Country/cbc:IdentificationCode`) |
| 14 | Documento del partícipe | Global | M | n11; tipo an1 Cat. 06 | | `/Invoice/cac:AccountingCustomerParty/cac:Party/cac:PartyIdentification/cbc:ID` (+@schemeID) |
| 15 | Razón social del partícipe | Global | M | an..250 | | `/Invoice/cac:AccountingCustomerParty/cac:Party/cac:PartyLegalEntity/cbc:RegistrationName` |
| 16 | **N.º de resolución** | Global | M | an..21 | `NNN-NNN-NNNNNNN/SUNAT` | `/Invoice/cac:ContractDocumentReference/cbc:DocumentStatusCode` |
| 17 | N.º de contrato | Global | M | an..30 | | `/Invoice/cac:ContractDocumentReference/cbc:ID` |
| 18 | **% de atribución** | Global | M | an..5 | n(2,2) | `/Invoice/cac:ContractDocumentReference/cac:IssuerParty/cac:PartyLegalEntity/cac:ShareholderParty/cbc:PartecipationPercent` |
| 19 | N.º de orden del ítem | Ítem | M | an1 | n1 | `/Invoice/cac:InvoiceLine/cbc:ID` |
| 20 | **Indicador de tipo de monto** | Ítem | M | an1 | "1" valor de operaciones afectas al IGV; "2" valor de operaciones no afectas; "3" IGV de operaciones afectas; "4" costos y gastos no afectos al IGV | `/Invoice/cac:InvoiceLine/cac:Item/cac:SellersItemIdentification/cbc:ID` |
| 21 | Descripción del monto | Ítem | C | an..200 | | `/Invoice/cac:InvoiceLine/cac:Item/cbc:Description` |
| 22 | **Monto por atribuir** | Ítem | M | an..15 n(12,2); @currencyID | | `/Invoice/cac:InvoiceLine/cac:Price/cbc:PriceAmount` |
| 23 | **Monto atribuido** | Ítem | M | an..15 n(12,2); @currencyID | | `/Invoice/cac:InvoiceLine/cbc:LineExtensionAmount` |
| 24 | Total de montos atribuidos | Global | M | an..15 n(12,2) | | `/Invoice/cac:LegalMonetaryTotal/cbc:PayableAmount` |
| 25 | IGV sujeto a régimen de recuperación anticipada | Global | C | an..15 n(12,2) | | `/Invoice/cac:TaxTotal/cbc:TaxAmount` |
| 26 | Norma del régimen de recuperación anticipada | Global | C | ID an..50; tipo an2 **"99" Otros** | | `/Invoice/cac:AdditionalDocumentReference/cbc:ID` y `/cbc:DocumentTypeCode` |

[INFERENCIA] Por el ítem n1/an1, el DOAE tendría como máximo 4 líneas (una por indicador 1–4) y, probablemente, monto atribuido = monto por atribuir × % de atribución. El texto no da la regla de cálculo.
[INFERENCIA] Se emite un DOAE por partícipe y por periodo. Ver preguntas abiertas.

---

## 8. Anexo N.º 10 — Comunicación de baja (L.1735–1766)

| N.º | Campo | Validación |
|---|---|---|
| 1 | Razón social del emisor | Campo lleno |
| 2 | RUC | Válido |
| 3 | Fecha de generación | Campo lleno |
| 4 | Tipo de documento | Cat. 01. La baja de boletas y de sus notas solo se hace por resumen diario (Anexo 5-A) |
| 5 | Serie | Alfanumérica de 4 posiciones, iniciando en **F, C o S** |
| 6 | Correlativo | Hasta 8 numéricos; **1–9 para DAE-SEAE** |
| 7 | Motivo de baja | Campo lleno |

Nota (1): debe cumplir además el inciso f) del Anexo N.º 9 (no está en este tramo).
**Novedad:** la serie `C` (DAE-SEAE) y el correlativo de 9 dígitos.

---

## 9. Anexos N.º 23 y 24 — Recibo electrónico SP y SP de gas natural (L.1767–1817)

Campo 7, numeración: serie alfanumérica de 4 caracteres con `S` inicial (p. ej. S001); para los físicos, una serie distinta de “S”; correlativo **hasta 8** caracteres. Además deben cumplir el literal g) del Anexo N.º 9. **Sectorial (servicios públicos).**
Nota: el Anexo N.º 1 (sección 13) fija el correlativo del recibo de servicios públicos en **hasta 10**. Los Anexos 23/24 (8) y el Anexo 1 (10) difieren [INFERENCIA: son formatos distintos —recibo SP en SEE vs. anexo del recibo de servicios públicos y notas— o hay una inconsistencia].

---

## 10. Anexos N.º 25 y 26 — DAE del operador/partícipe y DAE del rol adquirente (L.1818–1862)

**Propósito:** el DAE del operador y del partícipe (Anexo 25) y el DAE de las empresas con rol adquirente (Anexo 26). Solo se modifica el campo 3, la numeración. [INFERENCIA] Por el nombre, el Anexo 25 regula el DAE del operador y del partícipe de un contrato (aparentemente hidrocarburos u otro sector con DAE; el texto no lo dice).

| Anexo | Campo | Regla |
|---|---|---|
| 25 (L.1826–1839) | 3 Serie-número “Documento del operador” | Serie alfanumérica de 4 con `F` inicial (F001); en contingencia, **numérica**; correlativo hasta 8, inicia en 1. Patrones `F###-NNNNNNNN` / `####-NNNNNNNN`. Debe cumplir el literal H del Anexo N.º 9 |
| 26 (L.1850–1862) | 3 Serie y correlativo | Igual, pero en contingencia dice **“alfanumérica”**; mismos patrones. Debe cumplir el literal I del Anexo N.º 9 |

[INFERENCIA] La diferencia entre “numérica” y “alfanumérica” en contingencia parece una inconsistencia, porque el patrón `####` es el mismo en ambos.

---

## 11. Anexo I (SFS/facturador) — Archivo `.CCE` (L.1863–1941)

Archivo: `RRRRRRRRRRR-CC-XXXX-999999999.CCE` — datos del CCE sin contabilidad independiente. Aplica a factura y boleta (C en ambas); para NC y ND es “el mismo de Factura/Boleta” (L.1924–1928).

| N.º | Dato | Cond. F/B | Tipo | Formato | Orden TXT | Atributo JSON |
|---|---|---|---|---|---|---|
| 1 | Indicador de tipo de contrato (1 = venta o servicio del contrato) | C/C | n1 | 1 | 1 | `operyparTipocce` |
| 2 | Número o denominación del contrato | C/C | an..30 | | 2 | `operyparNumcce` |
| 3 | Tipo o descripción del contrato | C/C | an..50 | | 3 | `operyparDescripcce` |
| 4 | % de participación como partícipe | C/C | an..5 | n(2,2) | 4 | `operyparPorcentpartic` |
| 5 | Indicador de tipo de contrato (2 = adquisición de bienes o servicios para el contrato) | C/C | n1 | 2 | 5 | `operyparTipocce` (repetido, sic) |
| 6 | Número o denominación del contrato | C/C | an.30 (sic) | | 6 | `proNumcce` |
| 7 | Tipo o descripción del contrato | C/C | an..50 | | 7 | `proDescripcce` |
| 8 | % de participación del adquirente o usuario como partícipe | C/C | an..5 | n(2,2) | 8 | `proPorcentpartic` |

Reglas TXT/JSON (L.1907–1911): el último campo de cada línea TXT siempre lleva un valor (en su defecto, `-`); un campo C vacío o sin tag se acepta; un campo M vacío lo rechaza el validador XSD; los textos van en CDATA; los importes siempre son positivos o 0.00.
Diferencias con el UBL: la descripción es an..50 aquí y an..250 en el UBL; el número es an..30 aquí y an..50 en el UBL. El atributo JSON del campo 5 repite `operyparTipocce` [INFERENCIA: debería ser `proTipocce`].

---

## 12. Anexo IV (SFS) — Resumen diario `.RDI` / `.TRD` (L.1943–2020)

### Cabecera `RRRRRRRRRRR-RC-YYYYMMDD-CCC.RDI`
| N.º | Dato | Cond. | Tipo | Formato | Orden | JSON |
|---|---|---|---|---|---|---|
| 1 | Fecha de generación del documento | M | an..10 | YYYY-MM-DD | 1 | `fecEmision` |
| 2 | Fecha de generación del resumen | M | an..10 | YYYY-MM-DD | 2 | `fecResumen` |
| 3 | Tipo de documento | [sin condición] | an2 | Cat. 01 | 3 | `tipDocResumen` |
| 4 | Serie y número | M | an..4-n..8 | XXXX-99999999 | 4 | `idDocResumen` |
| 5 | Tipo de documento de identidad del adquirente | M | an | | 5 | `tipDocUsuario` |
| **5-A** | **Nombre o razón social del adquirente** | **C** | an..250 | | [sin orden ni atributo, ILEGIBLE/omitido] | [ILEGIBLE] |
| 6 | Número de documento del adquirente | M | an..100 | | 6 | `numDocUsuario` |
| 7 | Moneda | M | an3 | | 7 | `tipMoneda` |
| 8 | Total gravadas | M | n(12,2) | | 8 | `totValGrabado` |
| 9 | Total exoneradas | M | n(12,2) | | 9 | `totValExoneado` |
| 10 | Total inafectas | M | n(12,2) | | 10 | `totValInafecto` |
| 11 | Total exportación | M | n(12,2) | | “12” (sic) | `totValGratuitoGrav` (sic) [INFERENCIA: errata; debería ser orden 11 y `totValExportado` o similar] |
| **12** | **Total gratuitas gravadas** | M | n(12,2) | | 12 | `totValGratuitoGrav` |
| **13** | **Total gratuitas exoneradas** | M | n(12,2) | | 12 (sic) | `totValGratuitoExo` |
| **14** | **Total gratuitas inafectas** | M | n(12,2) | | 12 (sic) | `totValGratuitoIna` |
| **15** | **Total gratuitas exportación** | M | n(12,2) | | 12 (sic) | `totValGratuitoExp` |
| 16 | Total otros cargos del ítem | M | n(12,2) | | 13 | `totOtroCargo` |
| 17 | Importe total | M | n(12,2) | | 14 | `totImpCpe` |
| 18 | Tipo de documento que modifica | C | n2 | | 15 | `tipDocModifico` |
| 19 | Serie de la boleta que modifica | C | an..4 | | 16 | `serDocModifico` |
| 20 | Correlativo de la boleta que modifica | C | an..8 | | 17 | `numDocModifico` |
| 21 | Régimen de percepción | C | an2 | | 18 | `tipRegPercepcion` |
| 22 | % de percepción | C | n(3,2) | | 19 | `porPercepcion` |
| 23 | Base de la percepción | C | n(12,2) | | 20 | `monBasePercepcion` |
| 24 | Monto de la percepción | C | n(12,2) | | 21 | `monPercepcion` |
| 25 | Total con percepción | C | n(12,2) | | 22 | `monTotIncPercepcion` |
| 26 | Estado | M | n1 | 1 adicionar, 2 modificar, 3 anulado | 23 | `tipEstado` |

[ILEGIBLE] El orden de columnas 11–15 está corrupto en el original (todos “12”); no se puede derivar el orden TXT real de los campos de gratuitas.

### Tributos `RRRRRRRRRRR-RC-YYYYMMDD-CCC.TRD` (raíz `tributosDocResumen`)
| N.º | Dato | Cond. | Tipo | Formato | Orden | JSON |
|---|---|---|---|---|---|---|
| 1 | Línea del documento | M | n8 | n(8) | 1 | `idLineaRd` |
| 2 | Identificador de tributo | M | n4 | Cat. 05: Id | 2 | `ideTributoRd` |
| 3 | Nombre de tributo | M | an..4 | Cat. 05: name | 3 | `nomTributoRd` |
| 4 | Código de tipo de tributo | M | an4 | Cat. 05 | 4 | `codTipTributoRd` |
| 5 | Base imponible | M | an..15 | n(12,2) | 5 | `mtoBaseImponibleRd` |
| 6 | Monto del tributo | M | an..15 | n(12,2) | 6 | `mtoTributoRd` |
| 7 | **Tasa del tributo (1000, 2000, 9996)** | M | an..9 | n(3,5) | 7 | `TasTributo` |

**Novedad:** la tasa por tributo es obligatoria para IGV (1000), ISC (2000) y gratuito (9996).

---

## 13. Anexos B y C — Nombres de archivo vía OSE (L.2021–2177)

- **Anexo B (emisor → OSE), b.1:** mismo patrón que el Anexo 6, para factura, boleta, notas, **DOAE, DAE** y DJ por contingencia. Series `F`, `B`, `C` (DAE-SEAE) y `NNNN`; correlativo de 1–8 dígitos, **1–9 para DAE-SEAE** (L.2035–2101).
- **Anexo C (OSE → SUNAT):** se agrega el **Documento de Atribución Electrónica** entre los tipos que el OSE envía a SUNAT (L.2116–2117). Nombres para facturas, boletas, notas, percepción, retención, DOAE, DAE y DJ por contingencia; CDR-OSE `R-<nombre>.XML`. Ejemplos: `R-20100066603-01-F001-1.XML`, `20100066603-20-R001-00000251.ZIP` (L.2124–2176).
- [INFERENCIA] En el Anexo C la serie `R` del ejemplo de retención (tipo 20) no figura en la lista de primeras letras (F/B/C/NNNN). Es una omisión del texto.

---

## 14. Anexo N.º 1 — Recibo electrónico de servicios públicos y notas (L.2178–2229)

**Sectorial:** empresas de servicios públicos (agua, luz, telecomunicaciones, etc.) [INFERENCIA sobre los sectores].

| N.º | Campo | Tipo | Formato | Validación | Descripción | Req. mínimos SP / notas / representación impresa |
|---|---|---|---|---|---|---|
| 2 | Serie | an4 | `<AAAA>` | Primer carácter `S` si es electrónico y distinto de `S` si es físico | | X / X / X |
| 3 | Correlativo | **n..10** | | Hasta 10 caracteres | Si es un documento físico, consignar los últimos 10 caracteres | X / X / X |
| 23A | **Tasa del IGV** (nuevo) | an..9 | n(3,5) | Campo lleno | Si no corresponde, consignar 0.00 | X / X / X |
| 33 | Serie del comprobante que modifica | an..4 | `<AAAA>` o `"-"` | Obligatorio si el tipo de documento es **87 u 88** | Si modifica un físico, consignar `-` o una letra distinta de `S` | — / X / X |

[INFERENCIA] 87 y 88 son los tipos de nota de crédito y débito especiales para servicios públicos y SBS (Cat. 01).

---

## 15. Anexos N.º 3 y 4 — Comprobante de empresas supervisadas SBS y notas (L.2230–2351)

**Sectorial:**
- **Anexo 3:** empresas del sistema financiero, de seguros y cooperativas de ahorro y crédito no autorizadas a captar recursos del público. Serie `F`.
- **Anexo 4:** administradoras privadas de fondos de pensiones (AFP). Serie `B`.

| Anexo | N.º | Campo | Tipo | Formato | Regla |
|---|---|---|---|---|---|
| 3 | 2 | Serie | an4 | `<FAAA>` / `<C001>` | Primer carácter `F`; si es físico, la serie es `C001` |
| 3 | 3 | Correlativo | n..10 | | Hasta 10 caracteres; si es físico, los últimos 10 |
| 3 | 17 | Serie que modifica | an4 | `<FAAA>`, `<BAAA>`, `<C001>` | Obligatorio si el tipo es 87 u 88; si es físico, `-` o `C001` |
| 4 | 2 | Serie | an4 | `<BAAA>` / `<C001>` | Primer carácter `B`; si es físico, `C001` |
| 4 | 3 | Correlativo | n..10 | | Hasta 10 dígitos; si es físico, los últimos 10 |
| 4 | 16 | Serie que modifica | an4 | `<BAAA>` / `<C001>` | Obligatorio si el tipo es 87 u 88; si es físico, `-` o `C001` |

Requisitos mínimos: los campos 2 y 3 aplican al comprobante, a las notas y a la representación impresa; el campo de la serie que modifica aplica a las notas y a la representación impresa.
[INFERENCIA] Novedad: la serie `C001` como convención para referenciar comprobantes físicos y el correlativo ampliado a 10.

---

## 16. Datos para contratos de colaboración empresarial (resumen)

| Dónde | Datos | Rol |
|---|---|---|
| Factura, boleta, NC, ND (UBL `cac:ContractDocumentReference`) | tipo 1/2, número, descripción, % de participación | Emisor partícipe (1) o proveedor que vende a un partícipe (2) |
| SFS `.CCE` | lo mismo, en TXT/JSON | idem |
| DOAE (tipo 25) | periodo AAAAMM, RUC y nombre del partícipe, n.º de resolución SUNAT `NNN-NNN-NNNNNNN/SUNAT`, n.º de contrato, % de atribución, líneas por indicador 1–4 (monto por atribuir y monto atribuido), total atribuido, IGV de recuperación anticipada y su norma | Emisor = operador [INFERENCIA]; receptor = partícipe |
| Envío del DOAE | sin credenciales ni firma del PSE; se incluye en los lotes y en el flujo del OSE | Operador |

---

## Impacto para un ERP

### A. Cualquier empresa emisora (factura, boleta, notas)
1. **Catálogo 10:** agregar el código **13 “Penalidades”** a los motivos de nota de débito (UI, validación y mapeo XML).
2. **Catálogo 11 y resumen diario:** soportar los códigos 06–09 (gratuitas gravadas, exoneradas, inafectas y exportación); en el resumen diario (UBL 2.0 y TXT/JSON) desagregar los totales de gratuitas, agregar el `TaxTotal` de IGV gratuito (9996) y la tasa `Percent` n(3,5) en cada tributo.
3. **Resumen diario:** nuevo campo opcional con el **nombre o razón social del adquirente** (an..250) por línea.
4. **Catálogo 51:** actualizar la descripción de 0101 y su asociación a factura y boleta.
5. **Proveedores de consorcios:** al facturar a un cliente que es partícipe de un CCE sin contabilidad independiente, emitir el bloque `ContractDocumentReference` con tipo `2`, número, descripción y % de participación del cliente. Hace falta guardar en el maestro de clientes y por pedido los datos del contrato y el porcentaje [INFERENCIA: el ERP debe permitir elegir el contrato por venta].
6. **Lotes:** validar en origen un máximo de 1000 XML, misma fecha y RUC, sin duplicados; ID `RUC-LT-AAAAMMDD-n` único por día; manejar el rechazo parcial (estado por documento).
7. **Nomenclatura de archivos:** aceptar correlativos de longitud variable y las series C, L, G y NNNN; para el OSE, nombre del CDR `R-...XML`.

### B. Empresas partícipes u operadoras de un CCE sin contabilidad independiente (consorcios)
1. Maestro de contratos: n.º y denominación, descripción, n.º de resolución SUNAT, partícipes y % (n(2,2)), operador.
2. Ventas del partícipe: bloque CCE con tipo `1` en factura, boleta, NC y ND (TXT/JSON `.CCE` si se usa SFS).
3. **Nuevo documento DOAE (tipo 25):** generación periódica (AAAAMM) por partícipe, con cuatro conceptos (1 operaciones afectas, 2 no afectas, 3 IGV, 4 costos y gastos no afectos), monto por atribuir y monto atribuido, IGV de recuperación anticipada. Firma y credenciales propias, no del PSE. Requiere acumular en contabilidad los montos del contrato por periodo y concepto [INFERENCIA].
4. Recepción del DOAE por el partícipe para registrar el crédito fiscal atribuido [INFERENCIA].

### C. Solo sectores específicos
- **Aeropuertos (DAE-SEAE, tipo 56, serie C, correlativo de 9):** formato UBL completo (pasajero, usuario, tipo de vuelo, aerolínea, asiento 1000, boleto 1001, vuelo 1002, fecha 1003, embarque 1004, Catálogo 64).
- **Servicios públicos (Anexos 1, 23, 24):** serie `S`, correlativo de hasta 10 en el Anexo 1 (8 en los Anexos 23/24), nueva **tasa del IGV 23A**, serie que modifica `-` para físicos en las notas 87/88.
- **SBS (Anexos 3 y 4):** serie F (financieras, seguros, cooperativas) o B (AFP), `C001` para físicos, correlativo de hasta 10, serie que modifica en las notas 87/88.
- **DAE de operador, partícipe y adquirente (Anexos 25 y 26):** serie `F###` o numérica `####` en contingencia, correlativo de hasta 8.

---

## Preguntas abiertas

1. ¿Qué letra de serie usa el DOAE (tipo 25)? La nomenclatura de archivos no lo dice.
2. Número de contrato en factura (a): ¿an..30 o an..50? El UBL muestra ambos (L.1240–1241) y el SFS usa an..30. La descripción también difiere (an..250 en el UBL, an..50 en el SFS).
3. ¿Cómo se expresa un porcentaje de 100 % con n(2,2)? ¿En base 100 o como fracción?
4. DOAE: ¿regla de cálculo monto atribuido = por atribuir × %? ¿Cuál es la frecuencia de emisión y el plazo de envío? Este tramo no trae plazos.
5. DOAE: “no aplica” el PSE en WS-Security y firma. ¿Puede enviarse por OSE? El Anexo C sí lo incluye.
6. ¿Qué contenido tienen el Catálogo 64 (aeropuertos) y los literales f), g), H e I del Anexo N.º 9 (validaciones)? Están fuera de este tramo.
7. Erratas a confirmar con el XSD o las validaciones de SUNAT: `/CreditNote` en ND (L.1408), orden y atributo de los totales de exportación y gratuitas en el `.RDI` (L.1970–1974), `operyparTipocce` repetido en `.CCE` (L.1887), contingencia “numérica” vs. “alfanumérica” (Anexos 25 y 26).
8. Correlativo del recibo SP: ¿8 (Anexos 23/24) o 10 (Anexo 1)?
9. ¿Desde qué fecha de 2027 rige cada cambio según la RS 143? ¿Hay vigencias escalonadas por tipo de documento?
10. ¿Hay códigos de error u observación nuevos asociados (penalidades, CCE, DOAE)? No aparecen en este tramo.
