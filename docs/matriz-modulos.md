# Matriz de módulos

Qué hay que construir, con qué fichas, qué decisiones lo bloquean y cuándo se considera terminado. Estado al 2026-12-08. Las fichas están en [registro-fichas.md](registro-fichas.md) y las decisiones en [decisiones/backlog-decisiones.md](decisiones/backlog-decisiones.md).

## Estados

| Estado | Significado |
|---|---|
| **Listo para programar** | Las fichas traen estructuras, fórmulas y casos de prueba. Falta solo la validación del contador |
| **Listo para diseñar** | Se pueden escribir historias de usuario, pero faltan reglas o formatos exactos |
| **Incompleto** | Hay fichas, pero falta un tema que el MVP necesita |
| **Sin investigar** | No hay ficha |

## Criterio de terminado (todos los módulos)

1. Las fichas del módulo están `validada` (DEC-004).
2. Las decisiones que lo bloquean están tomadas y registradas.
3. Los casos de prueba de las fichas corren como pruebas automáticas, con datos sintéticos, y pasan.
4. Los parámetros (tasas, topes, plazos) se leen de tablas con vigencia, nunca están en el código.
5. Además, el criterio propio de cada módulo (columna "Terminado cuando").

## Módulos

| Módulo | MVP | Fichas | Estado | Bloqueado por | Fuentes o fichas pendientes | Terminado cuando |
|---|---|---|---|---|---|---|
| Ventas y CPE | Sí | CPE-001 a 004, TAX-011 | Listo para programar | DEC-003 canal, DEC-007 redondeo | GRE (PE-GRE-001); ICBPER (TAX-015) e ISC (TAX-016) si el piloto los usa | Factura, boleta, notas, baja y resumen aceptados en beta de SUNAT, incluidas las reglas del 1-1-2027 |
| Compras | Sí | TAX-003, TAX-001, ACC-004 | Listo para diseñar | DEC-009 crédito fiscal | Bancarización (TAX-014); RS que activa el D. Leg. 1669 | Registro de compras cuadra con la propuesta RCE del período de prueba |
| SIRE (RVIE / RCE) | Sí | ACC-001, ACC-004 | Listo para programar | DEC-010 tramos | — | Propuesta descargada, comparada y preliminar enviado por API en un período de prueba |
| Impuestos mensuales | Sí | TAX-001, 002, 003, 010, 011, 012 | Listo para programar | DEC-007 redondeo | Percepciones en venta interna (TAX-013) si el piloto es agente; TAX-012 incompleta | Formulario 621 calculado igual que el del contador en 3 meses reales |
| Tesorería | Sí | TRE-001, TRE-002 | Incompleto | DEC-001 piloto (qué bancos) | Pagos masivos por banco e ITF (TRE-003); CCI (TRE-004) | TC SBS diario cargado; archivo de detracciones aceptado por SOL; pago masivo del banco del piloto |
| Contabilidad | Sí | ACC-002, ACC-003 | Listo para diseñar | DEC-008 equivalencias | — | Asientos automáticos de ventas, compras, planilla y diferencia de cambio; balance de comprobación que cuadra |
| Libros PLE | Sí | ACC-001, ACC-005 | Listo para programar | — | Texto de la tabla 13 tras la RS 042-2018 | TXT del diario, mayor y kárdex validados por el PLE de escritorio |
| Datos de referencia | Sí | REF-001 | Incompleto | — | Padrón RUC (REF-002); ubigeo (REF-003) | Catálogos y padrones cargados con versión y fecha de corte |
| Planilla | Según DEC-001 | LAB-001 a 006 | Listo para programar | DEC-011 inferencias | T-Registro y boleta digital (LAB-007) | PLAME y AFPnet aceptados; boleta, CTS y gratificación iguales al cálculo del contador |
| Inventarios | Según DEC-001 | ACC-001, ACC-005, INV-002 | Incompleto | — | Kárdex (INV-001); importaciones (IMP-001) | Kárdex valorizado 13.1 que cuadra con la cuenta 20 |
| Activos fijos | No | AF-001 | Listo para diseñar | — | Entidades y doble libro en AF-001 | Registro de activos y depreciación tributaria y contable conciliadas |
| Guía de remisión (GRE) | Según DEC-001 | — | Sin investigar | DEC-003 | PE-GRE-001 | GRE remitente aceptada por la API REST de SUNAT |
| Datos personales | Sí (transversal) | — | Sin investigar | — | PE-DAT-001 | Bancos de datos inscritos y medidas de seguridad de la Ley 29733 aplicadas |
| Procesos genéricos: clientes, proveedores, CxC, CxP, pedidos, usuarios y permisos, multiempresa, reportes | Sí | — | Sin especificar | DEC-002 plataforma, DEC-005 alcance | Decidir si los trae la plataforma base o se especifican | Definido en `docs/alcance-mvp.md` (se escribe tras DEC-001, 002 y 005) |

## Orden sugerido de construcción

1. Núcleo transversal: parámetros con vigencia, catálogos, empresa y régimen (REF-001, TAX-010, TRE-001).
2. Ventas y CPE → SIRE ventas.
3. Compras → SIRE compras → impuestos mensuales (621).
4. Contabilidad y libros PLE.
5. Tesorería (detracciones, pagos masivos).
6. Planilla, inventarios, GRE y activos, según el piloto.

Este orden sigue la fase 8 de `ruta-erp-peru.md` §7.
