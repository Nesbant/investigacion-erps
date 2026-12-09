# Auditoría de las fichas de conocimiento (contraste con fuentes)

> **Histórico (2026-12-04).** Evaluó las 9 fichas que existían ese día; varias conclusiones ya no aplican. El estado actual está en `docs/registro-fichas.md` y `docs/matriz-modulos.md`.

- Fecha: 2026-12-04
- Alcance: las 9 fichas de `knowledge/`, el plan `plan-investigacion-erp-peru.md` y las fuentes locales de `sources/oficial/` y `sources/texto/`.
- Método: para cada ficha se eligieron entre 3 y 5 afirmaciones críticas para el software y se cotejaron con la fuente local que cita la ficha (grep o sed sobre los `.txt` y `.tsv`). Las fichas sin fuente local se revisaron con búsquedas web en dominios oficiales (máximo 2 por ficha). También se recalculó la aritmética de los casos de prueba. Las fichas no se modificaron.
- Leyenda: **C** = CONFIRMADA · **D** = DISCREPANCIA · **NV** = NO VERIFICABLE.

---

## 1. Resultado por ficha

### PE-ACC-001 — Libros obligatorios y SIRE

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Hasta 300 UIT: Ventas, Compras y Diario Simplificado; desde 300 hasta 1 700 UIT, según SUNAT; más de 1 700 UIT, contabilidad completa | C | `texto/lir-capix.txt` l. 174-180 (art. 65, D. Leg. 1269, vigente desde el 1-1-2017) |
| 2 | De 300 a 500 UIT: Diario, Mayor, Compras y Ventas. Más de 500 y hasta 1 700 UIT: lo anterior más Inventarios y Balances | C | `texto/rs-045-2017.txt` l. 65-74; `texto/rs-226-2013.txt` l. 100-110 |
| 3 | Inventario permanente en unidades físicas entre 500 y 1 500 UIT, y costos más inventario valorizado sobre 1 500 UIT. Base: ingresos brutos del ejercicio precedente con la UIT del ejercicio en curso | C | `texto/rlir-cap9.txt` l. 111-120; `texto/informe-sunat-135-2015.txt` l. 87-88 |
| 4 | SIRE: no principales desde enero de 2025 (inciso e), principales de más de 2 300 UIT desde octubre de 2026 (g.2), UIT al último día de 2024, SLE-PLE hasta setiembre de 2026 | C | `texto/rs-000293-2024.txt` l. 111-114; `texto/rs-000392-2025.txt` l. 92-96 y 115; `texto/rs-000125-2026.txt` l. 90-91 y 106-125 |
| 5 | Incisos f) y h): obligados entre el 1-1-2025 y el 31-5-2026, y obligados desde el 1-6-2026 | C | `texto/rs-000075-2026.txt` l. 188-208 |
| — | Libro de Ingresos para rentas de segunda categoría (más de 20 UIT); contratos de colaboración (15 días con silencio positivo; menos de 3 años con comunicación en 5 días) | C | `texto/lir-capix.txt`, bloque l. 225-262 |
| — | Libros del RER y del NRUS | NV | La ficha ya los marca [NV] |

**Casos de prueba:** son correctos con la regla. El problema es que usan una sola cifra de ingresos para dos bases distintas: el art. 65 y la RS 234 usan los ingresos brutos del año, y el art. 35 del Reglamento usa los del ejercicio precedente. El caso 1 dice "Ingresos brutos 2026" sin aclarar para qué año se calculan los libros (ver D-3).

### PE-CPE-001 — Cambios al SEE y CPE desde 2027

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Vigencia general el 1-1-2027; párrafos 4.3 y 4.4 y designaciones desde el 1-4-2027 | C (incompleta) | `texto/rs-000143-2026.txt` l. 28-31 y 139-142. También entran el 1-4-2027 la Cuarta Disposición Complementaria Derogatoria y el literal b) de la Octava, que la ficha no menciona |
| 2 | Plazo de envío: factura, DAE, recibo SP y notas, 3 días; liquidación de compra, día siguiente; baja, resumen y DOAE, 7 días | C | `texto/rs-000048-2026.txt` l. 1366-1372, 1386-1408 y 794 |
| 3 | Lotes de hasta 1 000 XML, sin duplicados, ID `RUC-LT-AAAAMMDD-n` | C | `texto/rs-000048-2026-anexo.txt` l. 1086-1106 |
| 4 | Catálogo 10: código 13 "Penalidades", siempre inafecta. Catálogo 11: códigos 06 a 09 de gratuitas | C | Anexo l. 1143 y 983; l. 1154-1157 |
| 5 | Notas electrónicas sobre documentos físicos emitidos hasta el 31-12-2026; porcentaje de participación del DOAE entre 0,01 y 99,99 | C | `texto/rs-000143-2026.txt` l. 145-156; anexo l. 265 y 376 |

**Casos de prueba:** el caso 5 es ambiguo. Para una factura del 2-1-2027, el plazo de 3 días corre desde el 3-1 y vence el 5-1. Al 6-1 ya está vencida: el OSE no puede comprobarla y lo que reciba no es factura electrónica (l. 1562-1567). Hay que redactar el caso con la fecha de vencimiento explícita, no como "bloqueo".

### PE-AF-001 — Depreciación tributaria

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Edificios al 5 %, solo en línea recta | C | `texto/rlir-cap6.txt` l. 1716-1718 |
| 2 | Tabla del art. 22 b): 25 / 20 / 20 / 25 / 10 / 10 % | C | l. 1744-1765 |
| 3 | Se acepta la depreciación contabilizada hasta el tope; no se rectifica un ejercicio cerrado; la tasa de minería, petróleo y construcción exige uso exclusivo | C | l. 1766-1778 |
| 4 | Inicio desde el mes de uso; 90 días para tasas mayores; suspensión de hasta 12 meses | C | l. 1831, 1846-1849 y 1891 |
| 5 | Menor cuantía: hasta 1/4 de UIT, salvo conjunto o equipo | C | l. 1963-1967. La UIT 2026 de S/ 5 500 coincide con el plan (l. 55), pero el D.S. 301-2025-EF no está en local: NV |

**Casos de prueba:** la aritmética es correcta. 4 800 × 25 % × 10/12 = 1 000. 1/4 de 5 500 = 1 375.

### PE-INV-002 — Mermas y desmedros

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Definiciones de merma y desmedro | C | `texto/rlir-cap6.txt` l. 214-219 |
| 2 | Para mermas, informe técnico de un profesional independiente y colegiado cuando SUNAT lo requiera | C | l. 220-223 |
| 3 | Desmedro ante notario o juez de paz, con comunicación previa de al menos 2 días hábiles | C | l. 224-228 |
| 4 | Vía del informe propio si el acumulado del ejercicio es de hasta 10 UIT, con seis contenidos mínimos | C | l. 229-243 |
| 5 | RS 237-2023: plazos de 10 y 5 días hábiles | NV | No está en local; la ficha lo marca [NV] |

**Casos de prueba:** la aritmética es correcta: 10 UIT = 55 000; 30 000 ≤ 55 000; 60 000 > 55 000. Matiz: la vía del informe es **opcional**. La norma dice que SUNAT "aceptará"; la vía notarial siempre es válida. El ERP debe ofrecerla, no imponerla.

### PE-LAB-002 — Archivos de PLAME y AFPnet

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | PLAME 4.7 desde el periodo octubre de 2026, rectificaciones desde noviembre de 2011, solo para adecuarse a la RMV de S/ 1 230 | C | `texto/rs-000213-2026.txt` l. 50-64; `texto/ds-015-2026-tr.txt` l. 33-40. Que "no cambia estructuras" es una inferencia razonable, pero la RS no lo dice expresamente |
| 2 | Archivo `.rem`: nombre `0601AAAAMM+RUC`, separador `\|`, montos 7,2, conceptos de la Tabla 22, reglas de SPP, REMYPE y CAS | C | `texto/plame-anexo3/16_E18_Trab_Rem_.tsv` |
| 3 | Conceptos en los que solo cuenta el monto pagado: "601…618, **801–811**" y códigos de totales no informables "0100 … 0808" | **D** | La fuente lista 801, 803, 805, 807, 809, 810 y 811 (sin 802/804/806/808), y excluye además 0603, 0604, 0607, 0610, 0612 y 0616, que no son "totales" |
| 4 | Límites de `.jor` (360 h y 59 min), `.snl` (0-31 días) y `.toc` | C | `13_E14…tsv`, `14_E15…tsv`, `24_E26…tsv` |
| 5 | AFPnet: 141 posiciones, campos y posiciones, códigos de AFP (HA, HO, NV, IN, PR, RI), ejemplo 600.20 → `000060020`, tipo de documento 10 = CPP | C | `texto/afpnet-Guia_de_usuario_…txt` l. 67-197 |

**Casos de prueba:** la aritmética es correcta. La línea de AFPnet suma 5+12+1+20+60+1+1+1+1+36+1+2 = 141. El código 0121 es "Remuneración o jornal básico" (Tabla 22, l. 25) y el 0608 es aportación obligatoria al SPP (l. 300). La fuente no indica si la línea del `.rem` termina en `|`: confirmarlo con el validador del PDT.

### PE-LAB-003 — Aportes AFP, ONP y EsSalud

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Prima de seguros del 1,37 % para las cuatro AFP, **sin fecha de fin** | **D** | El Peruano, 12-11-2026 ([nota](https://elperuano.pe/noticia/308840-disminuye-la-prima-de-seguro-previsional)): la prima baja a **1,12 % del 1-1-2027 al 31-12-2028**. La ficha no lo recoge |
| 2 | Comisión sobre flujo (1,47 / 1,55 / 1,60 / 1,69 %) y sobre saldo (1,25 / 0,78 / 1,25 / 0,68 %) | C (web, nivel B) | El resultado de búsqueda de la página de la SBS muestra las mismas cifras. La copia local `oficial/sbs/comision_prima.htm` (212 bytes) es solo la página anti-bot de Incapsula, sin datos |
| 3 | RMA del 4.º trimestre de 2026: S/ 12 732,70 (fuente E) | C parcial | El extracto de la SBS muestra 12 732,70 con devengue 2026-12. Falta confirmarlo a mano |
| 4 | Aporte mínimo de EsSalud: S/ 110,70 (9 % de 1 230) | C (aritmética y RMV) | `texto/ds-015-2026-tr.txt` l. 37-40. La tasa del 9 % y la del 13 % de la ONP: NV (sin norma local) |
| 5 | Ventana de cambio a comisión sobre saldo del 14-12-2026 al 14-5-2027 | NV | Solo nota de prensa; sin resolución SBS |

Además: el D.S. 015-2026-TR fija un **segundo tramo** que lleva la RMV a S/ 1 300 en el primer semestre de 2027 (l. 33-45). La ficha debe tratar S/ 110,70 como valor con vigencia, no como constante.

### PE-TAX-011 — IGV para MYPE de restaurantes y hoteles

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Ley 31556: IGV del 8 %, del mes siguiente a la publicación (12-8-2022) al 31-12-2024 | C | `texto/ley-31556-consolidado.txt` art. 3-4 |
| 2 | Requisitos: al menos 70 % de ingresos, MYPE según el art. 5 del TUO, sin vinculación; el objeto incluye catering y concesionarios | C | Mismo archivo, art. 1 y 2.1-2.4 |
| 3 | Tasa total: 10 % en 2025, 10,5 % en 2026 (8 + 2,5) y 15 % en 2027 (12 + 3) | C (web, SUNAT) | [orientacion.sunat.gob.pe](https://orientacion.sunat.gob.pe/reduccion-del-igv-para-restaurantes-hoteles-y-alojamiento-turisticos-1) y [emprender.sunat.gob.pe](https://emprender.sunat.gob.pe/principales-impuestos/imp-general-las-ventas-igv/reduccion-igv-para-restaurantes-hoteles). El texto de la Ley 32219 sigue sin leerse: el desglose del IPM viene de SUNAT, no de la ley |
| 4 | Regreso al 18 % desde 2028 | C parcial | Notas oficiales de prensa coinciden; la ley no se leyó |

**Casos de prueba:** la aritmética es correcta. 105 / 1,105 = 95,0226 → 95,02, y el IGV es 9,98; la suma da 105,00.

### PE-TAX-012 — Entidades exceptuadas de la percepción

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | El D.S. 205-2026-EF aprueba el "Listado de entidades que podrán ser exceptuadas de la percepción del IGV" (art. 11 de la Ley 29173) | C | [El Peruano, 30-9-2026](https://busquedas.elperuano.pe/dispositivo/NL/2559612-2) |
| 2 | Rige desde el 1-10-2026 | C | Mismo texto: "primer día calendario del mes siguiente" |
| 3 | El anexo está en la sede digital del MEF | C | Mismo texto |
| 4 | No dice si deroga el listado anterior | C | Mismo texto |
| 5 | Periodicidad trimestral del listado | NV | Solo fuente E; la ficha ya lo marca |

### PE-TRE-002 — Detracciones: archivo de pago masivo

| # | Afirmación | Estado | Evidencia |
|---|---|---|---|
| 1 | Archivo `.txt` de hasta 200 000 bytes; cabecera de 68 bytes y detalle de 107 por internet (66 en el BN) | C | `texto/detracciones-instructivo-pago-masivo-v3.txt` l. 240-265 |
| 2 | Cabecera y detalle: campo, longitud y posición | C | l. 280-422. Recalculado con el ejemplo de la l. 1290-1294: cada detalle mide 60 caracteres después de los 47 iniciales, y los importes 10 000 + 10 000 + 20 000 + 30 000 suman 70 000,00, igual a `000000007000000` en la cabecera |
| 3 | Nombre `D` + RUC + lote `AANNNN` que coincide con la cabecera | C | l. 1236-1248 y 1266-1267 |
| 4 | Tipos de operación 01-05 y de comprobante 01/03/09 (ND, ticket y póliza como 01) | C | l. 1118-1140 y 400-410 |
| 5 | Periodo entre 200409 y el mes actual; número de comprobante con los últimos 8 dígitos | C | l. 384-395 y 416-422 |
| — | Redondeo a entero según la RS 183-2004 | NV | La norma no está en local; la ficha lo marca |

---

## 2. Contradicciones entre fichas y con el plan

| # | Dónde | Contradicción |
|---|---|---|
| X-1 | Plan l. 123 vs. PE-LAB-002 | El plan dice que PLAME 4.7 es "obligatoria desde el 30-oct-2026". La RS 213-2026 dice que se usa **desde el periodo octubre de 2026** y que está **disponible** en el portal desde el 30-10-2026 (l. 57 y 66-69). La ficha es correcta; el plan, no |
| X-2 | Plan l. 125 vs. PE-LAB-003 | El plan habla de "tasas AFP de oct-2026"; la ficha, de devengue de agosto de 2026. Además, ni el plan ni la ficha recogen la prima del 1,12 % desde 2027 |
| X-3 | PE-LAB-002 (`.4ta`, campo 10) vs. plan l. 121 | El plan dice que el D.S. 061-2026-EF eliminó la retención de aportes a independientes. La ficha describe el campo de retención pensionaria (1 ONP, 2 SPP, 3 sin retención) sin advertir que ahora el valor esperado sería 3. NV: confirmar con la norma |
| X-4 | PE-LAB-002/003 vs. D.S. 015-2026-TR | Las dos fichas tratan la RMV de S/ 1 230 sin fecha de fin; el decreto ya anuncia S/ 1 300 en 2027. El plan (l. 224) sí lo vigila |
| X-5 | PE-ACC-001 (casos) vs. su propia regla | La regla distingue la base del art. 65 de la del art. 35 (ejercicio precedente), pero los casos usan una sola cifra |
| — | PE-AF-001, PE-INV-002 y el plan | Coinciden en UIT 2026 = S/ 5 500. PE-ACC-001 y el plan coinciden en la escala 300/500/1 700 y en el cronograma del SIRE. PE-TAX-011 y el plan coinciden en 10,5 % y 15 %. Sin contradicciones |

## 3. Aritmética de los casos de prueba

Se recalcularon todos los casos con números: AF-001 (1 000 y 1 375), INV-002 (55 000 y 60 000), TAX-011 (95,02 + 9,98), LAB-003 (110,70), LAB-002 (`000060020` y 141 posiciones) y el ejemplo de detracciones (70 000,00). **No hay errores aritméticos.** Los problemas están en la redacción: CPE-001 caso 5 (fecha de vencimiento), ACC-001 casos 1-5 (año base) e INV-002 caso 1 (la vía del informe es opcional, no obligatoria).

---

## 4. Discrepancias ordenadas por gravedad

1. **ALTA — PE-LAB-003, prima de seguros.** La ficha deja el 1,37 % sin fecha de fin, pero desde el **1-1-2027 la prima es de 1,12 %** (El Peruano, 12-11-2026, novena licitación del SISCO, vigente hasta el 31-12-2028). Si se programa con la ficha, la planilla de enero de 2027 descuenta mal a todos los afiliados de AFP. Corregir antes de programar.
2. **MEDIA — PE-LAB-003, nivel de evidencia.** El encabezado dice "A/E", pero la única copia local de la SBS es una página anti-bot sin datos. Comisiones, RMA, ONP 13 % y EsSalud 9 % no tienen fuente primaria en el repositorio. Hay que bajar la tabla de la SBS a mano y citar la norma de cada tasa.
3. **MEDIA — PE-LAB-002, listas de conceptos del `.rem`.** "801–811" debe ser 801, 803, 805, 807, 809, 810 y 811. Los códigos no informables son exactamente 0100, 0200, 0300, 0400, 0500, 0600, 0603, 0604, 0607, 0610, 0612, 0616, 0800, 0802, 0804, 0806 y 0808. Si se programa por rango, el validador acepta o rechaza códigos equivocados.
4. **MEDIA — PE-ACC-001, base de los casos de prueba.** Hay que separar en cada caso los "ingresos brutos del ejercicio" (art. 65 y RS 234) de los "ingresos del ejercicio precedente con la UIT del ejercicio en curso" (art. 35). Si no, el motor de obligaciones puede usar una sola variable.
5. **BAJA — PE-CPE-001, vigencias del 1-4-2027.** Faltan la Cuarta Disposición Complementaria Derogatoria y el literal b) de la Octava. También conviene corregir el caso 5: el plazo de la factura del 2-1 vence el 5-1.
6. **BAJA — PE-INV-002.** La vía del informe (hasta 10 UIT) es optativa; el ERP no debe impedir la vía notarial.
7. **BAJA — PE-LAB-002/003, RMV.** S/ 1 230 tiene un segundo tramo anunciado (S/ 1 300 en 2027): registrarlo como dato con vigencia.
8. **BAJA — Plan, PLAME 4.7.** "Obligatoria desde el 30-oct" debe decir "periodo octubre de 2026; disponible desde el 30-oct".
9. **BAJA — PE-TAX-011.** El desglose del IPM ya está confirmado por SUNAT (web), pero la Ley 32219 sigue sin leerse. Mantener el [NV] sobre el texto legal.
10. **INFORMATIVA — PE-TRE-002.** El layout coincide al byte con el instructivo, pero el instructivo es de 2015 (la ficha ya lo advierte). Las series (tabla 5.7) y los códigos de bienes (tabla 5.4) no sirven como validación vigente.

---

## 5. Veredicto

**Las fichas son confiables como base para programar, con una excepción.** De unas 40 afirmaciones críticas revisadas, alrededor del 80 % quedó CONFIRMADA línea a línea con la norma local, y ningún caso de prueba tiene errores aritméticos. Los layouts de archivo (AFPnet, detracciones, estructuras de PLAME, lotes de CPE) coinciden al byte con las fuentes.

- **Se pueden programar ya:** PE-ACC-001 (aclarando el año base de los casos), PE-CPE-001, PE-AF-001, PE-INV-002, PE-TRE-002 (solo el layout) y PE-TAX-012 (solo como estructura; falta el anexo del MEF).
- **Programar con corrección previa:** PE-LAB-002 (listas de conceptos del `.rem`) y PE-TAX-011 (leer la Ley 32219 antes del go-live).
- **No programar todavía:** PE-LAB-003. Le falta la prima del 1,12 % de 2027 y no tiene fuente primaria local para las tasas. Debe pasar por el especialista y por una descarga manual de la SBS.

En general, las marcas [NV] de las fichas son honestas: lo que dicen no verificado, efectivamente no lo está. Además, la aplicación de **tablas con vigencia** del plan (§ principio 1) queda justificada: el cambio de la prima en 2027 rompería cualquier tasa fija en el código.
