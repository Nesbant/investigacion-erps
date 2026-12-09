# Qué toma cada quien

Estado al 2026-12-08. La base de conocimiento está completa para empezar: 26 fichas revisadas en forma y contenido, 15 repos de referencia y fuentes oficiales con hash. **Todavía no hay código.** Lo que sigue depende primero de decisiones y del contador, no del desarrollo.

## 1. Sagar: decisiones que desbloquean todo

Detalle en [decisiones/backlog-decisiones.md](decisiones/backlog-decisiones.md). Sin estas, nadie puede empezar a construir.

| Orden | ID | Decisión | Desbloquea |
|---|---|---|---|
| 1 | DEC-001 | Cliente piloto o segmento | Alcance, prioridades, si entran planilla, inventarios y GRE |
| 2 | DEC-004 | Contador aliado y horas | Toda la validación (sección 2) |
| 3 | DEC-002 | Plataforma (A, B o C de `ruta-erp-peru.md` §6) | Arquitectura y código |
| 4 | DEC-003 | Canal de CPE: directo, OSE o PSE | Módulo de ventas |
| 5 | DEC-005 | Alcance del MVP | `docs/alcance-mvp.md` y backlog |
| 6 | DEC-006 | Repositorio de código y qué no se versiona | Fase 4 |

## 2. Contador: validar fichas y resolver dudas

1. Revisar las 26 fichas, empezando por CPE, TAX y LAB, y pasarlas a `validada` en [registro-fichas.md](registro-fichas.md).
2. Tomar DEC-007 (redondeo), DEC-008 (equivalencias PCGE, borrador en `reference-data/pcge/`), DEC-009 (crédito fiscal), DEC-010 (tramos SIRE) y DEC-011 (35 inferencias de planilla).
3. Resolver las dudas que dejó la revisión de contenido del 2026-12-08:

| Ficha | Duda |
|---|---|
| PE-CPE-002, caso 6 | Anticipo: con la fórmula del ERR-3280, el importe a pagar sale 7 080 y no 9 440. Resolver antes de programar |
| PE-CPE-003, caso 4 | El código 3286 en NC sobre factura no aplica para OSE y desde 2027 pasa al ERR-3503: precisar el código por canal |
| PE-REF-001 | Documento G (salvoconducto) en la tabla 1 del SIRE: PE-ACC-005 dice que la RS 000138-2023 lo agregó; falta esa RS en local |
| PE-ACC-004 vs PE-ACC-002 | Diferencia de cambio: 676/776 o, con el PCGE 2026, 658/758 |
| PE-TAX-010, caso 1 | El coeficiente 0,01475 → 0,0148 exige redondeo mitad hacia arriba con decimales exactos (float da 0,0147). Fijar en DEC-007 |
| PE-TAX-011 | La Ley 32353 deroga el art. 5 del D.S. 013-2013-PRODUCE al publicarse su reglamento; anotar la norma sucesora. El `[NV]` de la tasa en notas de crédito tiene respaldo en las reglas 2993 y 3291 del Excel de validaciones: decidir si se levanta |
| PE-TAX-001 | Remite a PE-TRE-002 para la liberación de fondos de detracciones, pero TRE-002 no lo trata: falta ficha o hay que corregir la remisión |
| PE-LAB-006, Q1 | ¿La bonificación de la Ley 30334 se proyecta como gratificación o se retiene completa en el mes (RLIR art. 40 e)? |
| PE-LAB-006, L1 | CTS trunca: 462,78 redondeando al final o 462,77 sumando partes ya redondeadas (DEC-007) |
| PE-LAB-004 | Tasa de EsSalud agrario cuando se cruzan los literales c) y e) del art. 9 de la Ley 31110 |
| PE-LAB-003 | Tasas AFP, prima y RMA sin fuente local (la página de la SBS se bajó vacía) |
| PE-LAB-001 | El `[NV]` de la remuneración integral anual ya tiene texto local (compendio MTPE, l. 1640-1644): se puede levantar |

## 3. Investigación: lo que falta escribir o bajar

**Fichas nuevas**, en orden de prioridad (IDs en [registro-fichas.md](registro-fichas.md)):

1. PE-GRE-001: guía de remisión. Hay base en el repo `sources/repos/thegreenter_gre-api` y rutas no verificadas en PE-CPE-004.
2. PE-TAX-014 (bancarización) y PE-TRE-003 (pagos masivos por banco e ITF).
3. PE-REF-002 (padrón RUC) y PE-REF-003 (ubigeo).
4. PE-DAT-001: Ley 29733 aplicada al ERP.
5. PE-TAX-013: percepciones.
6. PE-INV-001 (kárdex) y PE-IMP-001 (importaciones).
7. PE-LAB-007: T-Registro y boleta digital.

**Descargas manuales** (SUNAT bloquea la descarga automática; enlaces en `sources/urls-manual.txt`): manual y Excel de validaciones GRE, tablas SBS de comisiones AFP, ubigeo INEI, reglamento del RMT, RS 000138-2023. Cada archivo bajado va a `sources/oficial/`, con texto en `sources/texto/` y fila en `sources/MANIFEST.md`.

## 4. Desarrollo: qué se puede adelantar sin código de producto

Hasta que estén DEC-001 y DEC-002, solo trabajo que sirve para cualquier plataforma:

1. **Estudiar los repos de referencia** (`sources/repos/README.md`): Greenter y OpenUBL para CPE; sunat-cli, contaperu y sunat-sire para SIRE; lote-detracciones para detracciones. Ojo con la lista de errores conocidos de repos externos.
2. **Fase 5 adelantada:** pasar los casos de prueba de las fichas a fixtures (entrada → resultado esperado) con datos sintéticos. Los casos ya están recalculados y cuadran.
3. **Fase 3:** preparar `reference-data/` con parámetros con vigencia (UIT, RMV, tasas IGV, detracción) y catálogos.
4. **Fase 6, cuando haya DEC-003:** emitir una factura y un resumen en el ambiente beta de SUNAT.

Orden de construcción y criterio de terminado por módulo: [matriz-modulos.md](matriz-modulos.md).

## Reglas al tomar algo

- Una ficha `[NV]` o `[INFERENCIA]` no se programa sin confirmarla.
- Ficha cambiada → actualizar `registro-fichas.md`. Decisión tomada → `DEC-NNN-titulo.md` en `docs/decisiones/`.
- Nunca datos personales reales: solo sintéticos.
