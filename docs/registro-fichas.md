# Registro de fichas

Lista única de fichas: las escritas y las planificadas. Si un documento cita un ID, ese ID está aquí. Actualizar este archivo al crear una ficha, al cambiar su estado o al reverificarla.

- **Estados:** `planificada` (solo ID y alcance) → `borrador` (escrita, sin validar) → `parcial` (escrita, faltan secciones de la plantilla) → `validada` (`validado_por` lleno por el contador o especialista).
- **Prioridad:** P0 = necesaria para el MVP; P1 = después del MVP o solo para algunos clientes.
- **NV / INF:** cantidad de marcas `[NV]` (no verificado) e `[INFERENCIA]` al 2026-12-08 (conteo de apariciones en el texto). Bajan a medida que se valida.
- **Caducidad:** una ficha con `fecha_verificacion` de más de 90 días o con una norma nueva en `regulations/changelog.md` se reverifica antes de programar con ella.

## Escritas (26)

| ID | Tema | Estado | Prioridad | Verificada | NV | INF | Falta de la plantilla |
|---|---|---|---|---|---|---|---|
| [PE-CPE-001](../knowledge/electronic-invoicing/PE-CPE-001-cambios-2027-rs048.md) | Cambios SEE/CPE 2027 (RS 048-2026) | borrador | P0 | 2026-12-08 | 0 | 0 | Entidades |
| [PE-CPE-002](../knowledge/electronic-invoicing/PE-CPE-002-factura-boleta-vigente.md) | Factura y boleta UBL 2.1 | borrador | P0 | 2026-12-08 | 11 | 5 | — |
| [PE-CPE-003](../knowledge/electronic-invoicing/PE-CPE-003-notas-baja-y-resumen.md) | Notas, baja y resumen diario | borrador | P0 | 2026-12-08 | 7 | 4 | — |
| [PE-CPE-004](../knowledge/electronic-invoicing/PE-CPE-004-canales-emision-ose-pse.md) | Canales SEE-Del, OSE, PSE | borrador | P0 | 2026-12-04 | 8 | 4 | — |
| [PE-TAX-001](../knowledge/taxation/PE-TAX-001-detracciones-calculo.md) | Detracciones: cálculo | borrador | P0 | 2026-12-04 | 9 | 4 | — |
| [PE-TAX-002](../knowledge/taxation/PE-TAX-002-retenciones-igv.md) | Retenciones del IGV | borrador | P0 | 2026-12-04 | 4 | 3 | — |
| [PE-TAX-003](../knowledge/taxation/PE-TAX-003-liquidacion-mensual-igv-renta.md) | IGV mensual y pago a cuenta (621) | borrador | P0 | 2026-12-04 | 11 | 5 | — |
| [PE-TAX-010](../knowledge/taxation/PE-TAX-010-regimenes-y-pagos-a-cuenta.md) | Regímenes tributarios | borrador | P0 | 2026-12-04 | 5 | 4 | — |
| [PE-TAX-011](../knowledge/taxation/PE-TAX-011-igv-mype-restaurantes-hoteles.md) | IGV MYPE restaurantes y hoteles | borrador | P0 | 2026-12-08 | 4 | 0 | Entidades |
| [PE-TAX-012](../knowledge/taxation/PE-TAX-012-percepciones-entidades-exceptuadas.md) | Percepciones: entidades exceptuadas | parcial | P1 | 2026-12-04 | 2 | 1 | Solo cubre el listado; el régimen va en PE-TAX-013 |
| [PE-ACC-001](../knowledge/accounting/PE-ACC-001-libros-obligatorios-y-sire.md) | Libros obligatorios por tramo | borrador | P0 | 2026-12-04 | 4 | 0 | Entidades |
| [PE-ACC-002](../knowledge/accounting/PE-ACC-002-pcge-estructura-y-dinamica.md) | PCGE y asientos tipo | borrador | P0 | 2026-12-08 | 2 | 8 | — |
| [PE-ACC-003](../knowledge/accounting/PE-ACC-003-cierre-y-declaracion-anual.md) | Cierre y DJ anual | borrador | P1 | 2026-12-08 | 7 | 6 | Entidades |
| [PE-ACC-004](../knowledge/accounting/PE-ACC-004-sire-api-rvie-rce.md) | SIRE por API | borrador | P0 | 2026-12-08 | 8 | 8 | — |
| [PE-ACC-005](../knowledge/accounting/PE-ACC-005-ple-formatos-y-tablas.md) | PLE: formatos y tablas | borrador | P0 | 2026-12-08 | 10 | 8 | — |
| [PE-TRE-001](../knowledge/treasury/PE-TRE-001-tipo-de-cambio-sbs-bcrp.md) | Tipo de cambio SBS | borrador | P0 | 2026-12-04 | 2 | 5 | Entidades |
| [PE-TRE-002](../knowledge/treasury/PE-TRE-002-detracciones-pago-masivo.md) | Pago masivo de detracciones | borrador | P0 | 2026-12-04 | 3 | 0 | Entidades |
| [PE-LAB-001](../knowledge/payroll/PE-LAB-001-rmv-y-conceptos-derivados.md) | RMV y conceptos derivados | borrador | P0 | 2026-12-04 | 3 | 5 | — |
| [PE-LAB-002](../knowledge/payroll/PE-LAB-002-plame-y-afpnet-archivos.md) | PLAME, T-Registro y AFPnet | borrador | P0 | 2026-12-04 | 1 | 1 | Entidades |
| [PE-LAB-003](../knowledge/payroll/PE-LAB-003-aportes-afp-onp-essalud.md) | Aportes AFP, ONP, EsSalud | borrador | P0 | 2026-12-04 | 4 | 1 | — (casos agregados el 2026-12-08) |
| [PE-LAB-004](../knowledge/payroll/PE-LAB-004-regimenes-laborales.md) | Regímenes laborales | borrador | P0 | 2026-12-04 | 5 | 11 | — |
| [PE-LAB-005](../knowledge/payroll/PE-LAB-005-gratificaciones-cts-vacaciones.md) | Gratificaciones, CTS, vacaciones | borrador | P0 | 2026-12-04 | 3 | 12 | — |
| [PE-LAB-006](../knowledge/payroll/PE-LAB-006-quinta-categoria-y-liquidacion.md) | Quinta categoría y liquidación | borrador | P0 | 2026-12-04 | 3 | 5 | — |
| [PE-INV-002](../knowledge/inventory/PE-INV-002-mermas-y-desmedros.md) | Mermas y desmedros | borrador | P1 | 2026-12-04 | 2 | 0 | Entidades |
| [PE-AF-001](../knowledge/fixed-assets/PE-AF-001-depreciacion-tributaria.md) | Depreciación tributaria | borrador | P1 | 2026-12-04 | 1 | 0 | Entidades |
| [PE-REF-001](../knowledge/reference-data/PE-REF-001-catalogos-y-padrones.md) | Catálogos, padrones, RUC | borrador | P0 | 2026-12-04 | 10 | 4 | — |

Ninguna está validada todavía. Total: 129 `[NV]` y 104 `[INFERENCIA]`.

## Planificadas (sin escribir)

| ID | Tema | Prioridad | Módulo |
|---|---|---|---|
| PE-TAX-014 | Bancarización y medio de pago en cuentas por pagar | P0 | Compras |
| PE-TRE-003 | Adaptador de pagos masivos por banco (incluye ITF) | P0 | Tesorería |
| PE-REF-002 | Réplica local del padrón reducido RUC | P0 | Datos de referencia |
| PE-GRE-001 | Guía de remisión electrónica remitente y transportista | P0 | GRE |
| PE-INV-001 | Kárdex 12.1/13.1 por almacén con tablas 5/6/10/12 | P1 | Inventarios |
| PE-TAX-013 | Percepción en venta interna e importación (D. Leg. 1714, D.S. 104-2026-EF) | P1 | Impuestos |
| PE-TAX-015 | ICBPER | P1 | Ventas / Impuestos |
| PE-TAX-016 | ISC (tres sistemas, base del IGV) | P1 | Ventas / Impuestos |
| PE-TRE-004 | Validación de CCI | P1 | Tesorería |
| PE-TRE-005 | Factura negociable y factoring (CAVALI) | P1 | Tesorería |
| PE-IMP-001 | Expediente de importación y costeo de la DAM | P1 | Inventarios |
| PE-REF-003 | Ubigeo INEI versionado | P1 | Datos de referencia |
| PE-LAB-007 | T-Registro y boleta de pago digital | P1 | Planilla |
| PE-DAT-001 | Ley 29733 aplicada al ERP (bancos de datos, seguridad) | P0 | Transversal |

`PE-GRE-001`, `PE-LAB-007` y `PE-DAT-001` son IDs nuevos (2026-12-08) para temas que la ruta listaba sin ID.
