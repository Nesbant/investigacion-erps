# Auditoría 2: fichas de contabilidad y conexión con SUNAT

- Fecha: 2026-12-08
- Alcance: las 8 fichas que la auditoría del 2026-12-04 (`auditoria-fichas.md`) no revisó: PE-ACC-002, 003, 004 y 005; PE-CPE-002, 003 y 004; PE-REF-001 (solo el dígito verificador del RUC).
- Método:
  1. Contraste de cada afirmación crítica con la fuente local que cita la ficha (`sources/texto/`, `sources/repos/`).
  2. Recálculo de la aritmética de los casos de prueba (los nombres de archivo, el dígito verificador y el CAR se comprobaron con un script).
  3. Comparación con implementaciones existentes: Odoo `l10n_pe` (rama 19.0, commit del 4-12-2026), Greenter (3-12-2026), OpenUBL xhandler-rust (26-11-2026) y Java (27-11-2026).
  4. Búsqueda web de normas posteriores al 4-12-2026.
- Las fichas no se modificaron.
- Leyenda: **C** = confirmada · **D** = discrepancia · **NV** = no verificable · **N** = novedad que la ficha no recoge.

---

## 1. Resultado por ficha

### PE-ACC-002: PCGE y asientos tipo

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Todas las cuentas 2026 de los asientos A1-A8 existen con ese código y nombre (1212, 40111, 70121, 69121, 20111, 6011, 6111, 6343, 4212, 6211, 40173, 4032, 417, 4111, 6271, 4031, 68316, 39516, 791, 1041, 1042, 122, 422, 1673, 658/6581, 6761, 7581, 6291/4151, 6214/4114, 6215/4115, 40113, 40114) | C | `texto/pcge-2026-catalogo.txt` (p. ej. 417 en l. 1776; 1673 en l. 1007; 6581 en l. 2183) |
| 2 | Elemento 9 en 2026: 91 operación, 92 inversión, 93 financiamiento | C | `pcge-2026-catalogo.txt` l. 874 y 2679-2681 |
| 3 | El catálogo 2026 no trae tabla de equivalencias con el 2019 | C | No aparece "equivalencia" en el texto. La web tampoco la muestra: las guías privadas recomiendan que cada empresa arme la suya |
| 4 | **Asiento A3: totales 11 800,00 / 11 800,00** | **D** | Las líneas suman **16 800,00** al debe (5 000 + 900 + 5 000 + 708 + 5 192) y 16 800,00 al haber (5 900 + 5 000 + 708 + 5 192). El asiento cuadra, pero el total impreso está mal |
| 5 | **"AFP: 407 en 2019 → 417 en 2026"** (A4, transición punto 8, caso de prueba 5) | **D** | El plan de Odoo, basado en el PCGE 2019 (su README cita `PCGE_2019.pdf`), ya tiene la **417 "Administradoras de fondos de pensiones"** y **no tiene 407**. El cambio de código no existe; el caso 5 parte de una premisa falsa. Nivel B: el PDF oficial de 2019 sigue sin descargarse |
| 6 | Diferencia de cambio en 2019: 676 / 776 | C (nivel B) | Odoo 2019: `chart676` "Diferencia de cambio", `chart776`; además los usa por defecto (`template_pe.py`, `expense_currency_exchange_account_id`) |
| 7 | **658 en 2026 = diferencia de cambio** | C, pero ver N-1 | En 2019 la **658 era "Gestión medioambiental"** (Odoo). El mismo código cambia de significado |
| — | NV de la ficha que se resuelven (nivel B, con el plan de Odoo 2019) | — | Elemento 0: **sí existía** en 2019 (0111-0229, 16 cuentas `off_balance`). 1673: **sí existía**. 1042 "cuentas corrientes para fines específicos": **sí existía** (resuelve la pregunta "¿1042 o 107?") |

**Aritmética de los demás casos:** A1 (17 800), A2 (17 440), A4 (10 900; 10 000 − 200 − 650 − 568,50 = 8 581,50), A5 (200), A7 (21 240) and A8 (13 800; IGV 360 + 1 440 = 1 800) are correct.

### PE-ACC-003: Cierre y declaración anual

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Participación: 10 % (pesqueras, telecomunicaciones, industriales), 8 % (mineras, comercio, restaurantes), 5 % (otras) | C | `texto/dleg-892.txt` l. 88-94 |
| 2 | Base: renta imponible después de compensar pérdidas (art. 4); pago dentro de los 30 días naturales del vencimiento de la DJ (art. 6) | C | l. 66-71 y 88-93 |
| 3 | Conteo de trabajadores: suma mensual ÷ 12; mayor número si varía en el mes | C | l. 141-147 (D.S. 009-98-TR art. 2) |
| 4 | Cronograma DJ 2025: RUC terminado en 5 → 6-abr-2026 (general) y 3-jun-2026 (Ley 31940) | C | `texto/sunat-cronograma-renta-2025.txt` l. 30-31 y 56-57 |
| 5 | Exclusión de empresas de hasta 20 trabajadores | NV (se mantiene) | Solo la guía del MTPE lo dice expresamente. El reglamento (art. 2) presupone el umbral sin fijarlo. Sigue faltando la norma con rango de ley |
| 6 | Cronograma de la DJ del ejercicio 2026 | NV (se mantiene) | Al 8-12-2026 no aparece publicado. La del 2025 salió el 30-12-2025 (RS 000386-2025): hay que revisar a fin de mes |
| N | El art. 5 del D. Leg. 892 incluye en el reparto, en igualdad de condiciones, a los trabajadores con **descanso médico por accidente de trabajo o enfermedad ocupacional** (Ley 29783, 5.ª DCM) | **N** | `dleg-892.txt` l. 80-87. La ficha no lo recoge: afecta el cómputo de días laborados |

**Aritmética:** caso 1 (966 000 × 29,5 % = 284 970; diferido 8 850; utilidad 639 880; asientos 577 820), caso 3 (53 200 + 30 800 = 84 000) and caso 4 (1 500 × 18 = 27 000) are correct.

### PE-ACC-004: API del SIRE

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Token: `POST api-seguridad.sunat.gob.pe/v1/clientessol/{client_id}/oauth2/token/`, `grant_type=password`, `username` = "{RUC} {USUARIO}" | C | `texto/sire-manual-api-ventas-v32.txt` l. 511, 824-837 |
| 2 | No consumir desde un cliente web (CORS); los clientes TUS "deben ser desarrollados en el lenguaje JAVA" | C | l. 811-814. El manual lo dice como obligación, no como recomendación |
| 3 | Servicios 5.2-5.37 (aceptar, reemplazar, registrar preliminar, tickets, descargas, constancia 5.26, RVIE 5.27) | C | Índice, l. 100-146 |
| 4 | Estados de ticket 01-06; tipo de correlativo 01-04; extensión 0/1/2; casillas 100/101 | C | l. 4040-4075 |
| 5 | ZIP ≤ 6 GB; errores 1024 (nombre repetido), 1346 (tamaño) y 1348 (extensión) | C | l. 1012-1017 |
| 6 | La generación del registro sigue siendo manual en el portal | C | l. 1514 ("continuar con la Generación en el portal WEB de SUNAT") |
| 7 | CAR de 27 caracteres frente al campo 4 de 29 | C (conflicto real) | Tabla 7: "27 dígitos (an27)" (`rs-112-2021-anexo.txt` l. 1215); Anexo 2, campo 4: longitud 29 (l. 1366). La contradicción está en la propia norma |
| 8 | Nombres LE… de los casos 1-6, CAR del caso 10 | C | Recalculados: 33 caracteres (35 con correlativo NN); CAR `2099999999001F0010000000123` = 27 |
| N-2 | **RS 000047-2026** (vigente desde el 1-7-2026) | **N** | La ficha la deja como pregunta abierta, pero está en local (`texto/rs-000047-2026.txt`). Vincula el pago del IGV por servicios de no domiciliados y por liquidaciones de compra con el comprobante, para que esos datos **lleguen en la propuesta del RCE** (art. 2; vigencia l. 352-362) |
| N-3 | **RSNATI 000041-2026-SUNAT/700000** (28-8-2026) | **N** | Amplía hasta los períodos de **agosto de 2026 a enero de 2027** la facultad de no sancionar las infracciones del art. 175 num. 2 y 10 del Código Tributario en el SIRE (antes, la RSNATI 000032-2026). No está en el repo |
| N-4 | Existen dos series de manuales RVIE: "SIRE_Ventas v32" (2026-10) y "Manual del servicio API del RVIE v31_1" (2026-09) | **N** | Resultados de cpe.sunat.gob.pe. No se sabe si son el mismo documento con otro nombre; hay que confirmarlo antes de programar |

### PE-ACC-005: PLE

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Libro generado y autorizado con la primera constancia (art. 7.2); "sin información" (art. 8); firma de Inventarios y Balances con dos claves SOL | C | `texto/rs-286-2009.txt` (arts. 7.2 y 8) |
| 2 | Flujo de efectivo y cambios en el patrimonio obligatorios desde 2010 con ingresos > 1 500 UIT | C | Ídem, art. 13, 2.5 y 2.6 |
| 3 | PLE versión 5.2; UNSPSC/GTIN en 12.1 y 13.1 desde el 1-1-2021; establecimiento `9999` para un tercero | C | `rs-108-2020.txt` l. 125 y 140; `rs-108-2020-anexos.txt` l. 323 y 459 |
| 4 | Nombres de los casos 1-4 (33 caracteres; G = 1; anual con MM = 00) | C | Recalculados |
| 5 | Existencia del formato **5.3 (plan de cuentas)** | Se resuelve (nivel B) | La documentación oficial de Odoo 19 (`l10n_pe_reports`) genera PLE 5.1, **5.3 Plan de Cuentas**, 6.1, 1.1 y 1.2 |
| — | Tablas 5, 6, 10, 12 y 14 del Anexo 3; versión vigente del PLE; plazos de atraso | NV (se mantienen) | Siguen pendientes de descarga manual |

### PE-CPE-002, 003 y 004: Comprobantes, notas, baja, resumen y canales

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Endpoints SOAP: beta, homologación, producción, consulta de CDR, guía y retención; GRE por REST en `api-cpe.sunat.gob.pe` | C (nivel B) | `repos/thegreenter_greenter/.../SunatEndpoints.php` l. 21-46; `Api/ApiFactory.php` l. 85 |
| 2 | Ticket: 98 en proceso, 0 aceptado, 99 con errores | C (nivel B) | `ExtService.php` l. 118-123 |
| 3 | El OSE reenvía a SUNAT en 1 hora; disponibilidad del 99,96 % | C | `texto/cpe-vigente-rs-117-2017.txt` l. 441 y 445 |
| 4 | Factura: 3 días calendario; resumen y baja: 7 días | C | `cpe-vigente-rs-000003-2023.txt` l. 17-32; `rs-117-2017` l. 1441 y 1461 |
| 5 | Textos de los códigos 2396 (S/ 700), 3229/3303 (redondeo), 3270/3271, 3319 (cuotas), 3286, 1032, 2398, 3315, 3261, 2116/2399/2400, 3259/3260, 3038/3039 | C (nivel B) | `repos/thegreenter_sunat-catalog/resources/cpe/return-codes.php` |
| 6 | 4232 es observación, no rechazo | C | 4232 "La sumatoria de los IGV de línea no corresponden al total" (rango 4000+). La ficha ya lo aclara (sección Redondeos, "La 4232 es una observación (≥ 4000): no rechaza"). En la primera versión de este informe se marcó por error como discrepancia |
| 7 | Valor del tope del redondeo (3229/3303) y márgenes de ± 1,00 | NV (se mantiene) | El catálogo solo trae el mensaje, no el valor. Hace falta el Excel de validaciones (403 a la descarga automática) |
| N-5 | **Regla de redondeo** | **N** | Los casos de la ficha redondean "media hacia arriba". OpenUBL redondea con `rust_decimal::round_dp`, que aplica **redondeo bancario** (mitad al par) y solo al escribir el XML (`renderer/mod.rs` l. 39). Con un importe como 10,125, uno da 10,13 y el otro 10,12. Ver la sección 3 |

### PE-REF-001: Dígito verificador del RUC

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Módulo 11 con pesos 5-4-3-2-7-6-5-4-3-2; RUC sintético 20999999990 → DV 0 | C | Recalculado con script |
| — | Resto de la ficha (catálogos, padrones, ubigeo) | No revisado | Queda para otra pasada |

---

## 2. Cómo lo resolvieron otros

| Tema | Quién | Cómo lo hace | Qué conviene tomar | Qué no |
|---|---|---|---|---|
| Plan de cuentas | Odoo `l10n_pe` (Community) | Plantilla CSV con **1 228 cuentas del PCGE 2019** a 7 dígitos, cuentas de orden como `off_balance`. Mapea por defecto: por cobrar 1213, por pagar 4212, diferencia de cambio 676/776, bancos 1041, caja 1031 | Plan como **dato versionado**, no código. Cuentas por defecto configurables por empresa | **No trae el elemento 9**: el destino lo resuelve con contabilidad analítica, no con 9x/791. Si el cliente exige el elemento 9, Odoo base no lo cubre |
| Libros PLE | Odoo `l10n_pe_reports` (Enterprise) y `l10n_pe_ple_reports` (tercero, de pago) | Generan 5.1, 5.3, 6.1, 1.1 y 1.2 en TXT; el tipo de plan de cuentas (tabla 17) se configura a mano | Confirma que 5.3 existe y que hace falta el código de plan por empresa | Módulos de pago o cerrados: no sirven como referencia de código |
| SIRE | Greenter, OpenUBL, Lycet | **No lo implementan.** Ninguno trae cliente SIRE | — | — |
| SIRE | `EduardoAEGES/sire_prueba` (Python), `SwodLore/API-SIRE` (Go), `Rengatitos/Compra-Venta-SIRE` (FastAPI) | Clientes pequeños: token + descarga de la propuesta; rutas como constantes para actualizarlas cuando cambie el manual | Rutas como constantes versionadas por manual | Compra-Venta-SIRE hace **scraping de SOL**: no copiar. Ninguno se revisó por dentro; madurez desconocida |
| Cálculo del CPE | OpenUBL xhandler-rust | Enriquecedor en 3 fases: (1) completar valores por defecto, (2) calcular líneas, (3) sumar totales. Las tasas (IGV, ICBPER, IVAP) se inyectan en un objeto `Defaults` con la fecha de emisión. Cálculo con precisión decimal completa; redondea a 2 decimales **solo al generar el XML** | El esquema de 3 fases y las tasas inyectadas por fecha (coincide con el principio 1 de la ruta) | Los valores por defecto están **fijos en el código** y desactualizados (ICBPER 0,20; hoy 0,50) |
| Envío a SUNAT | Greenter | Endpoints como constantes por ambiente; `sendBill` síncrono; `sendSummary` + `getStatus` con 98/0/99 | Separar ambientes (beta, homologación, producción) como configuración | — |

---

## 3. Lo que hay que decidir antes de programar

1. **Regla de redondeo.** Elegir una y documentarla: media hacia arriba (casos de las fichas) o bancario (OpenUBL). Calcular con toda la precisión y redondear una sola vez por importe del XML. Probarla en beta con importes terminados en 5 en la tercera decimal.
2. **Códigos de error por servicio.** El código 1024 significa "archivo ya enviado" en el SIRE y "CustomerAssignedAccountID no cumple el estándar" en los CPE. La tabla de errores del ERP debe llevar el servicio como parte de la clave.
3. **Equivalencias 2019 → 2026 por significado, no por código.** La 658 pasa de "gestión medioambiental" a "diferencia de cambio". Un mapeo automático por código registraría mal los saldos.
4. **Clientes TUS en Java** para las cargas del SIRE, como exige el manual. O probar antes si un cliente TUS de otro lenguaje funciona y dejar constancia.
5. **Activación por fecha** de la RS 047-2026 (RCE desde el período julio de 2026) y aviso al usuario de la ventana sin sanción hasta enero de 2027 (RSNATI 041-2026).

---

## 4. Discrepancias y novedades, ordenadas por gravedad

1. **MEDIA: PE-ACC-002, falsa migración 407 → 417.** La AFP ya era la 417 en 2019. Corregir A4, el punto 8 de la transición y el caso de prueba 5.
2. **MEDIA: PE-ACC-002, la 658 cambia de significado** (N-1). Agregarlo a la transición y a la tabla de equivalencias.
3. **MEDIA: PE-ACC-004, la RS 000047-2026 está vigente y no está integrada** (N-2). Pasarla de "pregunta abierta" a regla con vigencia.
4. **MEDIA: PE-CPE-002, regla de redondeo no definida** (N-5).
5. **BAJA: PE-ACC-002, total del asiento A3** (16 800, no 11 800).
6. **BAJA: PE-ACC-003, art. 5 del D. Leg. 892** (accidente de trabajo cuenta para el reparto).
7. **BAJA: PE-ACC-004, RSNATI 000041-2026** (régimen sin sanción hasta enero de 2027).
8. **INFORMATIVA: PE-ACC-004, dos series de manuales RVIE** (v32 y v31_1): confirmar cuál rige.
9. **INFORMATIVA: NV resueltos con el plan de Odoo 2019** (elemento 0, 1673, 1042, 676/776). Son nivel B hasta conseguir el PDF oficial de 2019.

---

## 5. Veredicto

- **Confiables para programar:** PE-ACC-004 (todo lo técnico confirmado contra el manual), PE-ACC-005 (nombres y estructuras), PE-CPE-003 y PE-CPE-004 (plazos, estados, endpoints).
- **Programar con corrección previa:** PE-ACC-002 (puntos 1, 2 y 5), PE-ACC-003 (punto 6) y PE-CPE-002 (definir la regla de redondeo).
- **No programar sin el especialista:** la tabla de equivalencias 2019 → 2026 y los topes de redondeo del Excel de SUNAT.

En la muestra revisada no aparecieron afirmaciones inventadas: los [NV] de las fichas son honestos. Los errores están en tres lugares:

- una suposición sobre el PCGE 2019, hecha sin la fuente;
- un total mal copiado;
- normas de 2026 que llegaron después de redactar las fichas.

---

## Correcciones aplicadas (2026-12-08)

- PE-ACC-002: puntos 1, 2 y 5 de la sección 4; NV del elemento 0, la 1673 y la 1042 resueltos con nivel B; caso de prueba 5 reemplazado; plan de Odoo agregado como fuente.
- PE-ACC-003: punto 6 (art. 5, Ley 29783) y fecha del cronograma 2026.
- PE-ACC-004: puntos 3, 7 y 8 (RS 000047-2026, RSNATI 000041-2026, dos series de manuales).
- PE-CPE-002: punto 4 (modo de redondeo, como decisión pendiente).
- Todas con `fecha_verificacion: 2026-12-08`. El nivel de evidencia de los códigos 2019 sigue siendo B hasta tener el PDF oficial del PCGE 2019.

## Contraste con las descargas manuales (2026-12-08, tarde)

Fuentes nuevas: PCGE 2019 oficial, Excel de validaciones CPE versión 25-11-2026, manual API del RVIE v31_1, control de cambios del aplicativo SIRE y RSNATI 000041-2026 (ver `sources/MANIFEST.md`).

| # | Afirmación de este informe | Resultado con la fuente oficial |
|---|---|---|
| 1 | La AFP ya era la 417 en 2019 y no había 407 | **C, ahora nivel A.** El catálogo 2019 no tiene 407 en la cuenta 40. La 407 aparece solo en la columna **PCGE 2010** del Anexo III (cuadro comparativo 2010-2019) |
| 2 | Elemento 0, 1673, 1042, 676/776, 658 = gestión medioambiental | **C, ahora nivel A** |
| 3 | Depreciación 2019 "6814 / 3953" (dato que la ficha traía como práctica) | **D, nueva.** Los códigos oficiales son 68415 / 39527. La 6814 era del PCGE 2010 y la 3953 es la depreciación de la revaluación. Corregido en PE-ACC-002 |
| 4 | La 85 es nueva en 2026 | **D, nueva.** La 85 ya existía en 2019 con otro significado (resultado antes de impuesto); en 2026 la nueva es la 86. Corregido en PE-ACC-002 |
| 5 | Errata del PDF 2019 | **N.** Bajo la 7012 repite 70111/70112; debe leerse 70121/70122 |
| 6 | Tolerancia ± 1 y tope de `PayableRoundingAmount` | **C.** ± 1,00 en las validaciones de líneas y totales; \|redondeo\| ≤ 1,00 (3303). Resuelve los NV de PE-CPE-002 |
| 7 | Dos series de manuales del RVIE | **Resuelto.** La v31_1 es la versión anterior del mismo manual; rige la v32 |
| 8 | RSNATI 000041-2026 | **C**, y aporta el plazo de subsanación: 28-2-2027 |
| N | Cambios de validación del 1-1-2027 (tasa 15 %, ERR-3496, ERR-3286, ERR-3503, OBS-4019) | **N.** Agregados a PE-CPE-001. Tasas especiales aceptadas (10; 10,5; 15) y observación 4439 agregadas a PE-TAX-011 |
| N | Validaciones del RCE 818/819 y 390/391 sobre crédito fiscal | **N.** Agregadas a PE-ACC-004 |

## Búsqueda de pendientes en internet (2026-12-08, noche)

Informe completo: `research/informes/pendientes-sunat-y-pcge-2026/informe.md`.

| Pendiente | Resultado | Ficha |
|---|---|---|
| Anexo RSNATI 039-2023 | Descargado y leído. Solo art. 175 num. 2 y 10; 9 ampliatorias hasta la 041-2026 | PE-ACC-004 |
| Tablas Anexo 3 PLE | XLS oficial descargado (2015). **Dos errores corregidos:** la tabla 6 usa códigos UN/ECE (KGM, NIU…), no numéricos; el código 07 de la tabla 12 es "bonificación", no "promoción" | PE-ACC-005 |
| Guías UBL 2.1 | v1.0 mayo 2017, sin reediciones; resumen diario y baja siguen en UBL 2.0. cpe.sunat.gob.pe da 403: descarga manual | PE-CPE-002, PE-CPE-003 |
| Equivalencias PCGE 2019 → 2026 | No existe tabla completa, ni oficial ni de terceros. Se agregan cambios verificados (778, 394, 151, 348, 462, 883) | PE-ACC-002 |

## Fuentes web consultadas (2026-12-08)

- [RSNATI 000041-2026 (SUNAT)](https://www.sunat.gob.pe/legislacion/superAdjunta/rsnati/2026/rsnati-000041-2026.pdf)
- [RSNATI 000032-2026 (SUNAT)](https://www.sunat.gob.pe/legislacion/superAdjunta/rsnati/2026/rsnati-000032-2026.pdf)
- [El Peruano: plazos para subsanar en el SIRE](https://elperuano.pe/noticia/303655-registros-electronicos-conoce-hasta-cuando-podras-subsanar-omisiones-y-efectuar-ajustes-en-el-sire)
- [Manual API SIRE Ventas v32](https://cpe.sunat.gob.pe/sites/default/files/2026-10/Manual%20de%20servicios%20Web%20Api%20-%20SIRE_Ventas%20v32.pdf)
- [Manual del servicio API del RVIE v31_1](https://cpe.sunat.gob.pe/sites/default/files/2026-09/Manual%20del%20servicio%20API%20del%20Registro%20de%20Ventas%20e%20Informaci%C3%B3n%20Electr%C3%B3nica.%20v31_1.pdf)
- [Control de cambios del SIRE](https://www.sunat.gob.pe/orientacion/librosRegistros-Electronicos/descarga2/migeLibros/controlCambios/controlCambios-sire.pdf)
- [Cronograma renta 2025 (SUNAT)](https://www.sunat.gob.pe/orientacion/cronogramas/2026/cRenta2025.html)
- [MEF: actualización del PCGE](https://www.gob.pe/institucion/mef/noticias/1440086-mef-actualiza-el-plan-contable-general-empresarial-para-alinearlo-con-las-normas-internacionales-vigentes)
- [Odoo 19: localización Perú](https://www.odoo.com/documentation/19.0/es/applications/finance/fiscal_localizations/peru.html)
- [l10n_pe_ple_reports (Odoo Apps)](https://apps.odoo.com/apps/modules/18.0/l10n_pe_ple_reports)
- [EduardoAEGES/sire_prueba](https://github.com/EduardoAEGES/sire_prueba) · [Rengatitos/Compra-Venta-SIRE](https://github.com/Rengatitos/Compra-Venta-SIRE)
