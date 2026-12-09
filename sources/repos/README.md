# Repos de referencia

Copias locales de proyectos open source para estudiar cómo resolvieron cada módulo. **No se ejecuta nada de aquí** sin revisarlo antes. Evaluación completa: `research/informes/implementaciones-open-source-erp-peru/informe.md`.

- **MIT / Apache:** se puede reutilizar código, conservando el aviso de licencia.
- **LGPL:** se pueden usar los datos y el diseño; para copiar código, revisar las condiciones.
- **Sin licencia:** solo lectura. No copiar ni una línea.

Actualizar: `git -C <carpeta> pull --ff-only`. Los clonados el 2026-12-08 son superficiales (`--depth 1`).

| Carpeta | Módulo | Licencia | Último commit | Qué mirar | Ojo con |
|---|---|---|---|---|---|
| thegreenter_greenter | CPE UBL 2.1 + SOAP | MIT | 2026-12-03 | `master` = v6 sin tag; `UPGRADE-6.0.md`, `packages/ws`, `cpe-validator` | APIs deprecadas en 5.5 |
| thegreenter_xml | CPE (plantillas XML) | MIT | 2026-11-27 | Plantillas de factura, notas, retención y percepción | — |
| thegreenter_ubl-validator | CPE (validación XSD) | MIT | 2026-09-02 | XSD de SUNAT | — |
| thegreenter_sunat-catalog | Catálogos y códigos de error | MIT | 2026-12-02 | Generador desde el Excel de reglas | Usa el Excel 26-08-2026; el repo tiene el v25-11-2026 |
| thegreenter_gre-api | GRE REST | MIT | 2026-11-29 | `openapi.yaml`, autenticación, envío y ticket | — |
| giansalex_lycet | CPE como microservicio REST | MIT | 2026-11-27 | Configuración por empresa y OSE | PDF con wkhtmltopdf |
| project-openubl_xhandler-java | CPE en JVM | Apache-2.0 | 2026-12-07 | 5.1.1 estable; fixtures de conformidad; `SunatClient` (GRE) | v6 en alpha |
| project-openubl_xhandler-rust | CPE (núcleo v6) | Apache-2.0 | 2026-12-07 | `testdata/conformance`, `xsender/rest.rs` | Alpha |
| odoo_l10n_pe | Localización contable | LGPL-3 | 2026-12-04 | Plan de cuentas 2019, impuestos, ubigeo, tipos de documento | Sin PCGE 2026, sin detracciones |
| crafter-research_sunat-cli | SIRE (carga TUS) | MIT | 2026-08-30 | `packages/cli/src/sunat-rest/tus.ts`, `packages/cli/tests/unit/tus.test.ts`, `packages/cli/LIMITATIONS.md` | Nunca probado contra SIRE real; ticket "best-effort" |
| contaperu_contaperu | SIRE (rutas y estados), PLE 5.1/5.3 | MIT | 2026-12-06 | `contaperu/datos/sunat/sire_api.json`, `contaperu/sunat/tickets.py`, generadores PLE | Cita manuales v28/v29, no v32 |
| yefrinoscar_sunat-sire | SIRE (descarga y tickets) | **Sin licencia** | 2026-08-25 | Espera de tickets: estados 04/06, reintento ante 429 | Solo lectura |
| cristianipa7_lote-detracciones | Pago masivo de detracciones | MIT | 2026-08-30 | Formato TXT byte a byte | Validar contra PE-TRE-002 |
| joelibaceta_static-padron-ruc | Padrón RUC | MIT | 2026-08-19 | Parseo en una pasada y partición en shards | — |
| yersey20037_consulta-ruc-dni | Padrón RUC | MIT | 2026-08-25 | Réplica en SQLite con recarga nocturna | — |

## Errores conocidos en repos externos (casos de prueba negativos)

Ya están como casos de prueba en las fichas: PE-TAX-002 (casos 12 y 13), PE-TAX-001 (caso 12), PE-ACC-004 (casos 14 a 17) y PE-ACC-005 (caso 12).

- Retención del IGV calculada sin IGV (martinezint): la base es el importe total con IGV ([[PE-TAX-002]]).
- Detracción sin pasar a soles ni redondear a entero (martinezint): ver [[PE-TAX-001]].
- Token SIRE con `client_credentials` y ruta `exportarpropuesta` (martinezint): el manual v32 pide `grant_type=password` y `exportapropuesta`.
- Activos fijos como formato 9.1 (martinezint): el 9.1 es el Registro de Consignaciones; activos es el 7.1 ([[PE-ACC-005]]).
