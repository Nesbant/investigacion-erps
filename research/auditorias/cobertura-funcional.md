# Cobertura funcional de la base de conocimiento frente a un ERP peruano mínimo viable

> **Histórico (2026-12-04).** Evaluó las 9 fichas que existían ese día; varias conclusiones ya no aplican. El estado actual está en `docs/registro-fichas.md` y `docs/matriz-modulos.md`.

- **Fecha:** 2026-12-04
- **Pregunta:** ¿Con la base de conocimiento actual, un equipo de software podría construir un ERP para pymes peruanas? ¿Qué falta?
- **Perspectiva:** consultor funcional de ERP en Perú (contabilidad, SUNAT, planillas, logística), escéptico.
- **Material leído:** `plan-investigacion-erp-peru.md` (v0.3), las 9 fichas de `knowledge/`, `research/informes/conocimiento-erp-mercado-peruano/informe.md` (vistazo), `research/casos-industria/benchmark-odoo-enterprise-y-sap-b1-peru.md`. Se revisó además qué fuentes crudas existen en `sources/` y `regulations/changelog.md`, sin leerlas a fondo.
- **Búsquedas web:** ninguna. Todo lo que se marca como faltante es obligación conocida y estable (gratificaciones, vacaciones, CTS, boleta de pago, representación impresa del CPE, cronograma de vencimientos); no hizo falta confirmarlo.

## Criterios

**Estado de cobertura**

| Código | Significado |
|---|---|
| **C** | Cubierto con norma: hay ficha en `knowledge/` con `nivel_evidencia: A` que trata el proceso |
| **C\*** | Cubierto solo en parte: la ficha A trata un aspecto (por ejemplo, solo los cambios de 2027), no el proceso completo |
| **M** | Mencionado sin detalle: aparece en el plan, el informe o el benchmark (a veces con norma citada), pero sin ficha |
| **X** | Ausente: no aparece o solo figura como "pendiente" |

**Suficiencia**

| Nivel | Exige |
|---|---|
| **Especificar** | Saber qué hace el proceso, sus reglas de negocio, parámetros y norma: suficiente para escribir una historia de usuario o una spec funcional |
| **Implementar** | Además: estructura exacta de archivo o XML (posiciones, rutas, catálogos), reglas de cálculo con fórmula, validaciones y casos de prueba |

Valores: **Sí**, **Parcial**, **No**.

Una salvedad transversal: **las 9 fichas están en `estado: borrador` con `validado_por: null`**. "Cubierto" significa "leído en norma por el equipo", no "validado por un contador". El plan lo reconoce (encabezado y sección 7, decisión 2).

## Matriz de cobertura

### 1. Ventas y comprobantes de pago electrónicos (CPE)

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| V1 | Factura electrónica (01), UBL 2.1 | M | Parcial | No | Plan §2.4 y §2.6 (SOAP, UBL 2.1); benchmark "cómo resuelve la facturación" (catálogo 07 por línea, 51 en cabecera, UNSPSC) | No existe ficha del CPE vigente hoy; PE-CPE-001 solo trata los cambios de 2027. Faltan rutas XML, catálogos 01/05/06/07/16/51, reglas de redondeo, Excel de validaciones (descarga manual pendiente, plan §5.2 n.º 3). Atajo nivel C: Greenter en `sources/repos/thegreenter_greenter` |
| V2 | Boleta de venta (03) y reglas de identificación del adquirente | M | Parcial | No | Benchmark (boletas como tipo de documento); informe "Greenter y OpenUBL" | Reglas de boleta (cuándo identificar al cliente, envío individual frente a resumen), sin ficha |
| V3 | Resumen diario de boletas | C\* | Parcial | No | PE-CPE-001 "Cambios que afectan a cualquier emisor", ítems 2, 3 y 6 (solo deltas 2027: catálogo 11, gratuitas 06–09) | Estructura base del resumen, estados (adición, modificación, anulación), ticket asíncrono |
| V4 | Notas de crédito y débito | C\* | Parcial | No | PE-CPE-001 ítems 1 y 9 (ND motivo 13, NC sobre DAE); PE-TAX-011 "Implicancias" (tasa del original, [NV]) | Catálogos 09 y 10 completos, reglas por motivo (descuento global, anulación, corrección de RUC), referencias al documento afectado |
| V5 | Comunicación de baja | C\* | Parcial | No | PE-CPE-001 ítems 5–7 (plazo de 7 días, lotes del mismo día, 1 000 XML) | Estructura del XML de baja, ticket y CDR, motivos |
| V6 | Anticipos (factura de anticipo y deducción) | M | No | No | Benchmark: Odoo hace un "rodeo manual" con NC | Regla SUNAT de deducción de anticipos en la factura final (líneas y totales `PrepaidPayment`), tratamiento del IGV, casos |
| V7 | Exportación de bienes y servicios | M | No | No | Benchmark: "documento extranjero, operación de exportación e impuestos EXP" | Tipos de operación 0200–0208, Apéndice V de la LIGV (servicios exportables), sustento con DAM, tipo de cambio |
| V8 | Ciclo de envío: SEE-SOL / OSE / PSE, CDR, estados, reintentos, contingencia | M | Parcial | No | Plan §2.6; benchmark lección 4 (estados); PE-CPE-001 ítem 8 (contingencia 2027) | Códigos de retorno (2 077 según plan §2.4) sin destilar, mapeo de errores a acciones, firma y gestión del certificado digital |
| V9 | Leyendas y operaciones con SPOT, percepción y retención en el CPE (op. 1001, 2001, cargos 51–53) | M | Parcial | No | Benchmark (op. 1001 para detracción); informe "Percepciones" (2001, cargos 51–53, error 3330; nivel E) | Rutas XML, catálogo 54 de bienes SPOT, leyendas obligatorias |
| V10 | Representación impresa (PDF, QR, hash) | X | No | No | — | Contenido mínimo obligatorio, formato del QR, plazo de puesta a disposición |
| V11 | Recepción y validación de CPE de proveedores | M | Parcial | No | Plan §2.6 (Consulta Integrada, OAuth2); PE-CPE-001 "Lado compras" (DAE 56, DOAE 25) | Contrato de la API, estados de respuesta, flujo de rechazo |
| V12 | Liquidación de compra (04) | M | No | No | PE-CPE-001 ítem 5 (solo plazo de envío) | Supuestos de uso, retención de IGV y renta asociada |
| V13 | Guía de remisión electrónica (remitente y transportista) | M | No | No | Plan §2.5 (RS 000108-2026, API REST con ticket); benchmark (Odoo `l10n_pe_edi_stock`); PE-TRE-002 "Advertencias" (series T, [NV]) | Ficha completa: obligados, motivos de traslado (catálogo 20), modalidades, datos de vehículo y conductor, JSON/XML, casos |
| V14 | Factura negociable (CAVALI) | M | Parcial | No | Plan §2.6; informe "Tesorería" | Fuera del MVP; sin API pública |

### 2. Compras y registros electrónicos (SIRE)

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| C1 | Determinar quién lleva RVIE y RCE en SIRE y desde cuándo | C | Sí | Sí | PE-ACC-001 "SIRE (RVIE y RCE)" y casos 7 | Nada esencial; incisos a)–d) [NV] |
| C2 | RVIE: descargar propuesta, ajustar, aceptar, generar | M | Parcial | No | Plan §2.3 (Manual API SIRE Ventas v32, sin destilar); PE-ACC-001 "Implicancias" | Endpoints, autenticación, flujo de tickets, estructura de campos y de los archivos de reemplazo, casos |
| C3 | RCE: propuesta, ajustes, no domiciliados (8.2) | M | Parcial | No | Plan §2.3 (Manual v29) | Ídem C2; registro de no domiciliados no tratado |
| C4 | Bancarización (S/ 2 000 o US$ 500) | M | Sí | Parcial | Informe "La tasa del IGV…" (A en el informe; ficha candidata PE-TAX-014 sin escribir, plan §5.1) | Ficha, regla de tipo de cambio para el umbral en dólares, casos |
| C5 | Crédito fiscal: requisitos, plazo de 12 meses, prorrata | X | No | No | — | Arts. 18, 19 y 23 de la LIGV y art. 6 del reglamento; sin esto no se determina el IGV |

### 3. Tributos: IGV, ISC, ICBPER, retenciones, percepciones, detracciones y renta

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| T1 | IGV general 18 % y afectaciones (gravado, exonerado, inafecto, gratuito, IVAP, exportación) | M | Parcial | No | Informe (18 % = 16 % + 2 % IPM); benchmark lección 5 (catálogo 07 por línea) | Ficha con catálogo 07 completo, base imponible, gratuitas (tributo 9996) |
| T2 | IGV MYPE restaurantes y hoteles (10,5 % / 15 %) | C | Sí | Parcial | PE-TAX-011 completa, con casos 1–5 | Confirmar porcentajes aceptados en el Excel de validaciones; regla exacta del 70 % y de los 12 meses (preguntas abiertas) |
| T3 | ISC (tres sistemas) | M | No | No | Informe; plan §2.13 ("montos 2026 sin obtener") | Montos, apéndices, efecto en la base del IGV. P1 para pymes no licoreras |
| T4 | ICBPER | M | Sí | Parcial | Informe (S/ 0,50, código 7152, fuera de base del IGV; A en el informe) | Ficha y casos; ruta XML |
| T5 | Retenciones del IGV como agente (3 %, comprobante 20, PDT 626) | M | Parcial | No | Plan §2.7 (tasa 3 %, RS 037-2002, padrón) | Umbral de aplicación, exclusiones, comprobante de retención 20 (XML), PDT 626, casos |
| T6 | Retenciones y percepciones sufridas: aplicación contra el IGV | X | No | No | — | Arrastre de saldos y compensación en el PDT 621 |
| T7 | Percepciones en venta interna | C\* | Parcial | No | PE-TAX-012 (solo listado de exceptuados); informe "Percepciones" (2 %/0,5 %/1 %, nivel A/E) | Bienes sujetos (Apéndice 1 Ley 29173), comprobante 40, cálculo, casos; la propia ficha lo marca "Pendiente" |
| T8 | Percepciones en importación | M | Parcial | No | Informe (3,5/5/10 %, D. Leg. 1714) | Ficha PE-TAX-013 sin escribir. P1 |
| T9 | Detracciones: determinación (anexos, tasas, monto mínimo, momento) | M | No | No | Plan §2.7; PE-TRE-002 "Advertencias de vigencia" (tabla 5.4 desactualizada; reforma anunciada) | Anexos 1–3 vigentes de la RS 183-2004 con tasas y montos mínimos; fórmula y redondeo |
| T10 | Detracciones: depósito masivo (TXT por SOL) | C | Sí | Sí | PE-TRE-002 completa (cabecera 68 bytes, detalle 107, validaciones, casos 1–6) | Regla de redondeo [NV]; códigos de bien vigentes (dependen de T9) |
| T11 | Detracciones: constancia, liberación (FV 1697), recaudación (D. Leg. 1713) | M | Parcial | No | Plan §2.7; PE-TRE-002 "Implicancias" (registrar constancia) | Flujo y asientos; uso de la cuenta BN para pagar tributos |
| T12 | Pagos a cuenta de renta por régimen | M | No | No | Informe "El régimen tributario…" (nivel E); ficha PE-TAX-010 (P0) sin escribir | Fórmulas (RG: coeficiente o 1,5 %; RMT: 1 % hasta 300 UIT; RER: 1,5 %), suspensión, casos |
| T13 | Determinación mensual y PDT 621 | M | No | No | PE-TAX-011 "Requisitos" (menciona el FV 621) | Papel de trabajo IGV-renta: débito, crédito, saldo a favor, retenciones y percepciones, pago a cuenta; relación con la propuesta SIRE |
| T14 | DJ anual de renta (adiciones, deducciones, ITAN, participación) | M | No | No | PE-AF-001 y PE-INV-002 ("adición en la DJ anual", de pasada) | Ficha de conciliación tributaria; P1 si el ERP no la genera, pero debe entregar los datos |
| T15 | Retención de 4.ª categoría (recibos por honorarios) | M | Parcial | Parcial | PE-LAB-002 estructura 20 `.4ta` (campo a campo) | Tasa, umbral y suspensión de retenciones; casos de cálculo |
| T16 | No domiciliados: retención de renta | X | No | No | — | P2 para pymes |

### 4. Tesorería y bancos

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| B1 | Tipo de cambio SBS vía API BCRP y regla del art. 34 RLIR | M | Sí | Parcial | Plan §2.6 (series PD04639PD/PD04640PD); informe "La tesorería…" (compra para ingresos y activos, venta para pasivos; A) | Ficha PE-TRE-001 sin escribir: día sin publicación, uso en CPE frente a contabilidad, casos |
| B2 | ITF (0,005 %) | M | Sí | Parcial | Informe "La tesorería…" | Casos y asiento; conciliación desde extracto |
| B3 | Pagos masivos a proveedores y haberes | M | No | No | Plan §2.10 (BCP, layouts no públicos); informe (BBVA hasta 2 000) | Layouts por banco: dependen de un cliente con cuenta empresarial |
| B4 | Extractos y conciliación bancaria | M | No | No | Informe tabla de tesorería (MT940/camt.053 sin evidencia) | Formatos por banco, reglas de conciliación |
| B5 | Validación de CCI | M | Parcial | Parcial | Informe (20 dígitos; algoritmo no publicado) | Dígito de control (pedir a la CCE) |
| B6 | Cobranza y pagos aplicando detracción, retención y anticipos al saldo | X | No | No | — | Reglas de neto a cobrar y asientos; sin esto cuentas por cobrar no cuadran en clientes con SPOT |

### 5. Contabilidad

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| A1 | PCGE 2019 vigente y migración al PCGE 2026 (2028) | M | Parcial | No | Plan §2.1; PDF del PCGE 2026 en `sources/oficial/`; Odoo `l10n_pe` (C) | Catálogo 2019 cargable en `reference-data/` (la carpeta no existe); tabla de equivalencias |
| A2 | Dinámica contable: asientos automáticos (ventas, compras con destino clase 9 y 79, planilla, SPOT, diferencia de cambio) | X | No | No | La plantilla del plan §5 exige "Impacto contable (cuentas PCGE)" y **ninguna de las 9 fichas lo llena** | Ficha por tipo de transacción con cuentas, naturaleza y momento |
| A3 | Libros obligatorios por tramo de ingresos | C | Sí | Sí | PE-ACC-001 "Regla" y casos 1–6 | Tramos PLE de libros no SIRE (pregunta abierta) |
| A4 | PLE: estructuras de libros no SIRE (1.1, 1.2, 3.x, 5.1, 5.2, 6.1, 7.1, 12.1, 13.1), nombre de archivo y tablas | M | Parcial | No | Informe "El kardex…" (formatos); benchmark (Odoo `l10n_pe_reports`); plan §2.13 ("tablas PLE solo en PDF") | Campo a campo de cada formato (fuente cruda en `sources/texto/rs-112-2021-anexo.txt` y `rs-234-2006.txt`, sin destilar), tablas PLE |
| A5 | Diferencia de cambio y ajuste de saldos al cierre | M | Parcial | No | Informe (art. 34 RLIR, Informe SUNAT 039-2017) | Art. 61 LIR, cuentas 676/776, partidas monetarias, casos |
| A6 | Cierre mensual y anual, bloqueo de periodos | X | No | No | PE-AF-001 (bloqueo de ejercicios cerrados, solo activos) | Secuencia de cierre, asientos de cierre y apertura, regularización de la clase 9 |
| A7 | Estados financieros | X | No | No | — | Formatos (3.x del PLE, EEFF de la DJ anual), NIIF para pymes |
| A8 | Doble libro e impuesto diferido (NIC 12) | M | Parcial | No | PE-AF-001 "Implicancias" | Fórmula, cuentas y conciliación |
| A9 | Registro de costos (10.1–10.3) y centros de costo | M | Parcial | No | PE-ACC-001 (umbral > 1 500 UIT); informe | Estructuras y reglas de asignación. P1 para pymes |

### 6. Inventarios y costeo

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| I1 | Obligación de kardex (unidades / valorizado) por tramo | C | Sí | Sí | PE-ACC-001 "Libros adicionales" y "Ambigüedades" (art. 35 RLIR) | — |
| I2 | Kardex 12.1 / 13.1: estructura y tablas 5, 6, 10, 12 | M | Parcial | No | Informe "El kardex…" (A en el informe); plan principio 10; ficha PE-INV-001 sin escribir | Campo a campo, tablas 5/6/10/12 versionadas, casos |
| I3 | Métodos de valuación (art. 62 LIR) y bloqueo de cambio | C\* | Sí | Parcial | PE-ACC-001 "Otros" y "Ambigüedades" | Fórmulas de promedio ponderado/móvil y PEPS con casos numéricos; tratamiento de devoluciones y ajustes de costo posteriores |
| I4 | Mermas y desmedros | C | Sí | Parcial | PE-INV-002 completa, casos 1–4 | Códigos de tabla 12 y procedimiento RS 237-2023 [NV] |
| I5 | Importaciones y costeo de la DAM | M | Parcial | No | Informe "El kardex…" (prorrateo, tributos); ficha PE-IMP-001 sin escribir | P1 según cliente |
| I6 | Inventario físico y ajustes | M | Parcial | Parcial | PE-ACC-001 "Ambigüedades" (inventario anual refrendado) | Flujo y asientos |

### 7. Activos fijos

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| F1 | Depreciación tributaria, menor cuantía y bloqueo de ejercicios | C | Sí | Sí | PE-AF-001 completa, casos 1–5 | Regímenes especiales [NV]; prorrateo del mes de inicio (pregunta abierta) |
| F2 | Registro de Activos Fijos (formatos 7.1–7.4), bajas, revaluación, leasing | M | Parcial | No | PE-AF-001 (cita formatos); informe | Estructuras de los formatos, asientos de baja y venta |

### 8. Planillas

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| P1 | Maestro del trabajador y T-Registro (altas, bajas, plazos) | M | Parcial | No | PE-LAB-002 "Archivos de T-Registro" ("Pendiente transcribirlas") | Destilar las estructuras de `sources/texto/plame-anexo3/` (el insumo existe), plazos de alta y baja |
| P2 | Remuneración, RMV y conceptos derivados | M | Sí | Parcial | Plan §2.8 y principio 8; informe "Las planillas…" (RMV S/ 1 230, asignación S/ 123; A) | Ficha PE-LAB-001 sin escribir; casos |
| P3 | Jornada, horas extras (25 % / 35 %), trabajo nocturno, tardanzas | X | No | No | PE-LAB-002 `.jor` (solo el archivo) | Reglas de cálculo D. S. 007-2002-TR |
| P4 | Aportes ONP, AFP y EsSalud | C | Sí | Parcial | PE-LAB-003 (tasas por devengue, RMA) | **Sin casos de prueba**; EsSalud 9 % con fuente E; tasas de diciembre sin confirmar; SCTR, Vida Ley y EsSalud agrario pendientes |
| P5 | PLAME: archivos de importación | C | Sí | Sí | PE-LAB-002 (`.rem`, `.jor`, `.snl`, `.4ta`, `.toc` campo a campo; resto en TSV); casos 1–3 | Destilar estructuras 7, 12, 19, 21, 22, 25, 27, 28 |
| P6 | AFPnet: archivo de declaración | C | Sí | Sí | PE-LAB-002 "AFPnet" (141 posiciones), casos 4–5 | Código del CPP [NV] |
| P7 | Retención de renta de 5.ª categoría | M | No | No | Informe (nivel E); PE-ACC-001 (Libro de Retenciones); PE-LAB-002 `.or5` | Procedimiento del art. 40 RLIR (proyección, divisores por mes), 7 UIT, escala 8–30 %, deducción de 3 UIT, casos |
| P8 | Gratificaciones de julio y diciembre (Ley 27735) y bonificación extraordinaria (Ley 30334) | X | No | No | Informe "Mapa de evidencia" las lista como pendientes | Fórmula, computable, truncas, 9 % / 6,75 % |
| P9 | CTS | M | Parcial | No | Informe (depósito 15-may y 15-nov, 1/6 de gratificación; A) | Remuneración computable, meses y días, tipo de cambio si es en dólares, regímenes MYPE, casos |
| P10 | Vacaciones (D. Leg. 713 y D. Leg. 1405) | X | No | No | — | Récord, truncas, fraccionamiento, indemnización vacacional |
| P11 | Liquidación de beneficios sociales y cese | X | No | No | — | Conceptos truncos, indemnización por despido, plazo de pago, códigos de baja en T-Registro |
| P12 | Regímenes laborales (general, micro, pequeña, agrario, CAS) | M | Parcial | No | Informe (REMYPE, CAS; A/E); PE-LAB-002 (conceptos 126/127); ficha PE-LAB-004 sin escribir | Matriz de beneficios por régimen |
| P13 | Suspensiones, subsidios, SCTR, Vida Ley, EPS | M | Parcial | No | PE-LAB-002 (Tabla 21); PE-LAB-003 "Pendiente" | Reglas de subsidio y tasas |
| P14 | Boleta de pago (física o electrónica) | X | No | No | — | Contenido mínimo y plazo de entrega |
| P15 | Participación en utilidades (D. Leg. 892) | X | No | No | Informe "Mapa de evidencia" (pendiente) | Porcentaje por actividad, reparto por días y remuneraciones |

### 9. Regímenes tributarios

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| R1 | NRUS, RER, RMT y RG: topes, tasas, comprobantes permitidos, cambio de régimen | M | Parcial | No | Informe "El régimen tributario…" y plan §2.13 (todo nivel E; Emprender dio 403) | Ficha PE-TAX-010 (P0) con norma: D. Leg. 937, LIR cap. XV, D. Leg. 1269 |
| R2 | Libros del RER y NRUS | M | Parcial | Parcial | PE-ACC-001 "Otros" ([NV]) | Confirmar en norma |

### 10. Datos maestros y de referencia

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| D1 | Catálogos SUNAT CPE y GRE versionados | M | Parcial | Parcial | Plan §2.4 y principios 4 y 9; `sources/repos/thegreenter_sunat-catalog` (C) | Excel oficial de validaciones descargado a mano; `reference-data/` no existe |
| D2 | Tablas paramétricas de la Planilla Electrónica | C | Sí | Sí | PE-LAB-002 "Tablas paramétricas" (37 hojas en TSV) | Versionarlas en `reference-data/plame/` |
| D3 | Ubigeo INEI | M | Sí | Parcial | Plan §2.11 (Odoo `l10n_pe`, 1 875 distritos, C); informe (catálogo 13) | Cargar versión oficial INEI |
| D4 | RUC: dígito verificador, padrón reducido, estado y condición | M | Parcial | No | Plan §2.6 (padrón diario de ~396 MB) | Algoritmo de validación del RUC, estrategia de réplica y bloqueo por "no habido" |
| D5 | DNI y otros documentos de identidad | M | Parcial | No | Plan §2.6 (convenio RENIEC; scraping como riesgo) | Validación local (catálogo 06), decisión de proveedor |
| D6 | Padrones de agentes de retención, percepción y buenos contribuyentes | M | Parcial | Parcial | Plan §2.6 y principio 3; zips en `sources/oficial/` | Ruta del padrón de percepción (404) y formato |
| D7 | Parámetros con vigencia (UIT, RMV, tasas) | M | Sí | Parcial | Plan §2.2 y principios 1 y 8 (A) | Esquema y datos cargados |
| D8 | Cronograma de vencimientos SUNAT y feriados | X | No | No | PE-INV-002 (menciona calendario de feriados) | Cronograma anual por último dígito del RUC y buenos contribuyentes |

### 11. Datos personales

| # | Proceso | Estado | Especificar | Implementar | Evidencia | Qué falta para implementar |
|---|---|---|---|---|---|---|
| L1 | Ley 29733 y D.S. 016-2024-JUS en el ERP | M | Parcial | No | Plan §2.9 (A/E; incidentes 48 h y ODP por verificar); PE-LAB-002 "Implicancias" | Ficha con obligaciones concretas para el ERP: inscripción del banco de datos, consentimiento, transferencia internacional (hosting fuera del Perú), retención, registro de accesos |

## Resumen numérico

84 procesos evaluados.

| Estado | Procesos | % |
|---|---|---|
| C: cubierto con ficha A | 11 | 13 % |
| C\*: cubierto en parte | 5 | 6 % |
| M: mencionado sin detalle | 53 | 63 % |
| X: ausente | 15 | 18 % |

| Suficiencia | Sí | Parcial | No | Índice (Sí = 1, Parcial = 0,5) |
|---|---|---|---|---|
| Para especificar | 19 | 38 | 27 | **45 %** |
| Para implementar | 8 | 17 | 59 | **20 %** |

Por dominio (índice de implementación aproximado):

| Dominio | Especificar | Implementar | Comentario |
|---|---|---|---|
| CPE y GRE | 32 % | 0 % | Lo que hay son deltas de 2027; el CPE de hoy no tiene ficha |
| Compras y SIRE | 60 % | 30 % | Se sabe quién está obligado, no cómo hablar con la API |
| Tributos | 38 % | 16 % | Islas sólidas (IGV MYPE, TXT de detracciones) sin el núcleo (IGV, crédito fiscal, PDT 621) |
| Tesorería | 42 % | 25 % | Tipo de cambio e ITF claros; bancos dependen de un cliente |
| Contabilidad | 39 % | 11 % | Sin dinámica contable, sin cierre, sin EEFF |
| Inventarios | 75 % | 42 % | Buenas reglas de obligación; falta el kardex legal en sí |
| Activos | 75 % | 50 % | El dominio mejor cubierto |
| Planillas | 40 % | 20 % | Los archivos de salida están; los cálculos que los alimentan, no |
| Regímenes | 50 % | 25 % | Todo nivel E |
| Datos maestros | 62 % | 38 % | Insumos crudos disponibles, sin `reference-data/` |
| Datos personales | 50 % | 0 % | Sin ficha |

## Observaciones del revisor

1. **Lo que existe es de buena calidad.** Las fichas leen norma, citan artículo, separan [NV], traen casos sintéticos y verifican cifras (revisé: 105 / 1,105 = 95,02 en PE-TAX-011; 4 800 × 25 % × 10/12 = 1 000 en PE-AF-001; 10 UIT = 55 000 en PE-INV-002; 9 % de 1 230 = 110,70 en PE-LAB-003). El método sirve.
2. **Pero la cobertura está sesgada a la periferia.** Hay ficha del TXT de detracciones y no del cálculo de la detracción; del cambio de catálogo 11 en 2027 y no del resumen diario de hoy; del archivo PLAME y no de la gratificación que va dentro. Un equipo podría generar archivos impecables con montos mal calculados.
3. **Falta la columna vertebral contable.** Ninguna ficha llena la sección "Impacto contable (cuentas PCGE)" que la propia plantilla exige (plan §5). Sin dinámica contable, cada desarrollador inventará asientos.
4. **Tres de las fichas P0 del plan siguen sin escribir:** PE-TAX-010 (regímenes y pagos a cuenta), PE-TAX-014 (bancarización) y PE-REF-001/002 (catálogos y padrón RUC). Las 3 fichas piloto del plan (detracciones, CPE factura, SIRE ventas) quedaron así: detracciones parcial, **CPE factura no existe** (PE-CPE-001 es otra cosa) y SIRE ventas solo en su parte de obligación.
5. **Insumos crudos sin destilar.** `sources/` ya tiene la RS 234-2006, el anexo de la RS 112-2021, las estructuras de T-Registro en TSV, el Reglamento LIR por capítulos y el repositorio de Greenter. Varias brechas son de transcripción, no de investigación.
6. **Ningún contenido está validado por un contador.** Para planillas y conciliación tributaria esto es bloqueante antes de producción.

## Veredicto

**Parcial.** Con la base actual, un equipo puede **especificar alrededor del 45 %** de un ERP peruano mínimo y **implementar sin investigación adicional alrededor del 20 %**, concentrado en piezas sueltas: matriz de libros por tramo, obligación SIRE, IGV MYPE, TXT de detracciones, depreciación tributaria, mermas, PLAME y AFPnet. No alcanza para construir un ERP: faltan el CPE vigente, la API del SIRE, la determinación del IGV, la dinámica contable y los cálculos de beneficios laborales, que son el núcleo de cualquier pyme. Usando Greenter (nivel C) para el CPE, el índice de implementación subiría a cerca del 25 %, a cambio de depender de un tercero en un dominio crítico.

## Top 10 brechas para un MVP (por impacto)

1. **CPE vigente (factura, boleta, NC, ND, resumen diario, baja, anticipos, exportación, representación impresa).** Sin esto no se vende. Escribir la ficha base PE-CPE-002 sobre el UBL 2.1 actual, bajar a mano el Excel de validaciones (plan §5.2 n.º 3) y decidir si se adopta Greenter o OpenUBL. Filas V1–V10.
2. **Dinámica contable sobre el PCGE 2019.** Asientos automáticos de ventas, compras (con destino clase 9 / 79), planilla, SPOT, retenciones y diferencia de cambio, más el catálogo cargado en `reference-data/`. Filas A1, A2.
3. **SIRE RVIE y RCE por API.** Obligatorio para todos desde octubre de 2026 (PE-ACC-001). Destilar los manuales v32 y v29: flujo de propuesta, ajustes, aceptación, tickets y campos. Filas C2, C3.
4. **Determinación mensual del IGV y renta (PDT 621).** Crédito fiscal, prorrata, afectaciones del catálogo 07, aplicación de retenciones y percepciones sufridas, pago a cuenta por régimen (PE-TAX-010). Filas C5, T1, T6, T12, T13, R1.
5. **Cálculos de planilla.** Gratificaciones, CTS, vacaciones, horas extras, quinta categoría, liquidación de cese y boleta de pago, con fórmula y casos. Hoy solo existen los archivos de salida. Filas P3, P7–P11, P14.
6. **Detracciones, retenciones y percepciones: el cálculo.** Anexos vigentes de la RS 183-2004 (la tabla del instructivo está desactualizada), régimen de retenciones (comprobante 20, PDT 626) y percepciones en venta interna (comprobante 40). Vigilar la reforma anunciada. Filas T5, T7, T9, V9.
7. **Formatos PLE de los libros no SIRE y kardex 12.1 / 13.1.** Diario, Mayor, Caja y Bancos, Inventarios y Balances, Activos y kardex con sus tablas 5, 6, 10 y 12; el insumo crudo ya está en `sources/texto/`. Filas A4, I2, F2.
8. **Cierre, diferencia de cambio y tipo de cambio.** Ficha PE-TRE-001 (BCRP, art. 34 RLIR), ajuste de saldos en moneda extranjera (art. 61 LIR), cierre y apertura y EEFF básicos. Filas B1, A5–A7.
9. **GRE remitente.** Obligatoria para cualquier pyme que traslade bienes; solo se conoce el mecanismo de envío. Fila V13.
10. **Datos maestros y cumplimiento transversal.** Validación de RUC y padrón (no habidos), cronograma de vencimientos, ficha de Ley 29733 con obligaciones concretas del ERP y, sobre todo, **un contador aliado que valide las fichas P0** (plan §7, decisión 2). Filas D4, D8, L1.
