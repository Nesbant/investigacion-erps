---
id: PE-LAB-004
titulo: Regímenes laborales (general, MYPE, agrario) y parametrización de beneficios por régimen y vigencia
dominio: planillas
modulos: [planillas, rrhh, contabilidad]
normas:
  - TUO del D. Leg. 728 (D.S. 003-97-TR), régimen general
  - D.S. 013-2013-PRODUCE, TUO de la Ley MYPE, art. 50-64 (vigente mientras no rija la Ley 32353)
  - Ley 32353, nueva Ley MYPE (publicada el 27-05-2025; rige desde el día siguiente a la publicación de su reglamento)
  - Ley 31110, régimen laboral agrario, art. 2, 3 y 9
  - Ley 30334, art. 1 y 3; D.S. 012-2016-TR, art. 7 (inafectación de gratificaciones en regímenes especiales)
  - D.S. 142-2026-EF (gratificación y CTS para CAS; sector público, fuera del alcance)
vigente_desde: 2026-10-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/laboral/mtpe-compendio-regimenes-especiales-2023.pdf → sources/texto/mtpe-compendio-regimenes-especiales-2023.txt
  - sources/oficial/laboral/ley-32353-consolidado.pdf → sources/texto/ley-32353-consolidado.txt
  - sources/oficial/laboral/mtpe-compendio-regimen-privado.pdf → sources/texto/mtpe-compendio-regimen-privado.txt
  - sources/oficial/laboral/ds-001-97-tr-tuo-cts.pdf → sources/texto/ds-001-97-tr-tuo-cts.txt
  - sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv
---

## Definición funcional

El régimen laboral decide qué beneficios recibe un trabajador y en qué cuantía. No es un dato fijo de la empresa: depende de la empresa (inscripción en el REMYPE, actividad agraria), del trabajador (fecha de contrato, área) y de la fecha. El ERP lo resuelve **por trabajador y por periodo** y elige con él el juego de reglas de beneficios.

## Ámbito y condiciones

### Régimen general (actividad privada)

Beneficios completos: gratificaciones (Ley 27735), CTS (D.S. 001-97-TR), 30 días de vacaciones (D. Leg. 713, art. 10), indemnización de 1,5 remuneraciones por año con tope de 12 (D.S. 003-97-TR, art. 38), EsSalud 9 %. Detalle de cálculo en [[PE-LAB-005]] y [[PE-LAB-006]].

Excepciones dentro del régimen general:
- Sin CTS quien trabaja menos de 4 horas diarias en promedio (D.S. 001-97-TR, art. 4) o quien recibe el 30 % o más de las tarifas que paga el público (art. 6).
- Construcción civil, pescadores, artistas y trabajadores del hogar tienen CTS propia (D.S. 001-97-TR, art. 6). Fuera del alcance de esta ficha.

### Régimen MYPE: micro y pequeña empresa

**Norma aplicable a la fecha:** el D.S. 013-2013-PRODUCE (TUO de la Ley MYPE). La **Ley 32353** lo deja sin efecto (Disposición Complementaria Derogatoria, literal b.2), pero solo rige **desde el día siguiente a la publicación de su reglamento** (Novena Disposición Complementaria Final). No encontré ese reglamento en El Peruano ni en gob.pe a la fecha. **[NV]** Las cuantías laborales de la Ley 32353 (art. 44, 49, 50, 57) coinciden con las del TUO, así que el cambio de norma no altera los montos.

| Beneficio | Microempresa | Pequeña empresa | Norma (TUO / Ley 32353) |
|---|---|---|---|
| Tope de ventas anuales | Hasta 150 UIT | Más de 150 hasta 1 700 UIT | Ley 32353, art. 8 |
| Remuneración mínima | RMV | RMV | TUO art. 52 / Ley 32353 art. 46 |
| Sobretasa nocturna del 35 % | No, si la jornada es habitualmente nocturna | Igual | TUO art. 53 y 62 / Ley 32353 art. 47.2 |
| Vacaciones | 15 días por año, con el récord del D. Leg. 713, art. 10 | 15 días | TUO art. 55 / Ley 32353 art. 49 |
| Gratificaciones | **No** | Media remuneración en julio y diciembre | TUO art. 50 / Ley 32353 art. 44.3 f) |
| CTS | **No** | 15 remuneraciones diarias por año, tope 90 | TUO art. 50 / Ley 32353 art. 44.3 e) |
| Indemnización por despido injustificado | 10 remuneraciones diarias por año, tope 90 | 20 remuneraciones diarias por año, tope 120 | TUO art. 56 / Ley 32353 art. 50 |
| Salud | SIS semicontributivo: el empleador paga la mitad del aporte y el Estado la otra mitad | EsSalud 9 % | TUO art. 63 y 64 / Ley 32353 art. 57 y 58 |
| SCTR y seguro de vida | No los exige la norma MYPE | Sí | TUO art. 50 / Ley 32353 art. 44.3 a) y b) |
| Utilidades (D. Leg. 892) | No | Sí | TUO art. 50 / Ley 32353 art. 44.3 d) |
| Pensiones | ONP o AFP, o Sistema de Pensiones Sociales | Igual | TUO art. 65 y ss. / Ley 32353 art. 59 |

Condiciones que el ERP debe controlar:
- **Inscripción en el REMYPE vigente**. Sin ella se aplica el régimen general (SUNAFIL, nota en gob.pe; TUO art. 57: si se incumplen las condiciones, la empresa queda excluida y debe el íntegro de los derechos).
- **Fecha de contrato**: los contratos anteriores a la vigencia del régimen siguen con sus condiciones (TUO art. 47 y 60; Ley 32353 art. 42.2 y 55.2). Un trabajador contratado antes de que la empresa se inscriba conserva los beneficios del régimen general **[INFERENCIA, coincide con El Peruano, 7-7-2026]**.
- **Recontratación**: el régimen especial no se aplica a quien cesa y es recontratado de inmediato por el mismo empleador, salvo que haya pasado un año (Ley 32353, art. 42.3).
- **Permanencia**: la microempresa que supera el tope de ventas 2 años seguidos conserva el régimen 1 año más; la pequeña, 3 años más (TUO art. 51). En la Ley 32353 (art. 45.2) son 3 años para ambas, con el promedio de ventas de 2 años.
- Despido para reemplazar a un trabajador del régimen general por otro del especial: indemnización especial de 2 remuneraciones mensuales por año (TUO art. 61; Ley 32353 art. 56).

### Régimen agrario (Ley 31110)

- **Alcance:** cultivos y crianzas; agroindustria fuera de Lima y Callao que use principalmente productos agropecuarios (salvo trigo, tabaco, oleaginosas, aceites y cerveza). **No** incluye al personal administrativo ni de soporte técnico (art. 2 e)). Las actividades agroindustriales comprendidas están en el anexo del D.S. 006-2023-MIDAGRI.
- **Remuneración:** RB ≥ RMV. Gratificaciones = 16,66 % de la RB y CTS = 9,72 % de la RB, prorrateadas en la remuneración diaria, **salvo que el trabajador elija cobrarlas en sus fechas** (art. 3 c) y d)).
- **BETA:** 30 % de la RMV, no remunerativa (art. 3 e)).
- **Vacaciones:** 30 días por año en proporción al contrato; truncas = 8,33 % de la RB, pagadas al terminar el vínculo o la temporada (art. 3 g)).
- **Despido arbitrario:** 45 RD por año, tope 360 RD (art. 3 h)).
- **Horas extras:** 25 % las 2 primeras horas y 35 % las siguientes, sobre la RB (art. 3 j)). **Nocturno:** sobretasa del 35 % de la RMV (art. 3 n)).
- **Asignación familiar:** proporcional a los días trabajados (art. 3 m)).
- **Utilidades:** 7,5 % en 2024-2026; 10 % desde 2027 (art. 3 k)).
- **EsSalud agrario** (art. 9), sobre la RB:

| Empleador (año fiscal previo) | 2021-2022 | 2023-2024 | 2025-2027 | 2028 en adelante |
|---|---|---|---|---|
| 100 o más trabajadores, o ventas > 1 700 UIT (art. 9 c)) | 7 % | 8 % | 9 % | 9 % |
| Menos de 100 trabajadores, o ventas < 1 700 UIT (art. 9 e)) | 6 % | 6 % | 6 % | 9 % |

En 2026: **9 %** para la empresa grande y **6 %** para la pequeña. La redacción de los literales c) y e) se cruza ("o"); un empleador con más de 100 trabajadores y ventas menores a 1 700 UIT cae en ambos. **[NV]** Definir la regla con el especialista.

### Fuera del alcance (se anota para no confundir)

- **CAS (D. Leg. 1057, sector público):** el D.S. 142-2026-EF regula su gratificación y CTS. Esas gratificaciones están afectas a EsSalud y **no** llevan la bonificación de la Ley 30334 (gob.pe, MEF; El Peruano, 22-7-2026). Tienen códigos PLAME propios: 0412 y 0413 (afectos solo a EsSalud y SCTR según la Tabla 22 local). No aplican al sector privado.

## Excepciones

- La inafectación de gratificaciones de la Ley 30334 alcanza a los **regímenes laborales especiales de origen legal** (D.S. 012-2016-TR, art. 7). Aplica a la media gratificación de la pequeña empresa **[INFERENCIA]**.
- En el agrario con gratificación prorrateada en la RD, no queda claro si la parte prorrateada es inafecta a aportes ni si lleva bonificación del 9 %. **[NV]**

## Fórmulas y parámetros (con vigencia)

Tabla de reglas por régimen. Cada fila tiene `vigente_desde`, `vigente_hasta` y `norma`:

| Regla | General | Micro | Pequeña | Agrario |
|---|---|---|---|---|
| `dias_vacaciones` | 30 | 15 | 15 | 30 proporcional |
| `factor_gratificacion` | 1,0 | 0 | 0,5 | 16,66 % RB (prorrateo) o 1,0 por opción |
| `factor_cts_anual` | 1 remuneración (2 depósitos de 1/2) | 0 | 15/30 = 0,5 remuneración, tope 90 días | 9,72 % RB (prorrateo) o régimen común por opción **[INFERENCIA]** |
| `tasa_salud_empleador` | EsSalud 9 % | SIS (monto fijo, mitad) | EsSalud 9 % | 6 % / 9 % según art. 9 |
| `indemnizacion_despido` | 1,5 rem./año, tope 12 rem. | 10 rem. diarias/año, tope 90 | 20 rem. diarias/año, tope 120 | 45 RD/año, tope 360 RD |
| `bonificacion_ley_30334` | Sí | No (no hay gratificación) | Sí **[INFERENCIA]** | **[NV]** |

## Entidades y estados

- `regimen_laboral(codigo, nombre, norma)`: GENERAL, MICRO, PEQUENA, AGRARIO.
- `empresa_regimen(empresa, regimen, remype_certificado, vigente_desde, vigente_hasta, estado)`: estados `vigente | en_permanencia (excedió ventas) | excluido (incumplimiento)`.
- `trabajador_regimen(trabajador, regimen, motivo, vigente_desde, vigente_hasta)`. Motivo: `contratado_antes_remype`, `area_administrativa_agraria`, `opcion_cts_grat_en_fecha` (agrario).
- `regla_beneficio(regimen, beneficio, parametro, valor, vigente_desde, vigente_hasta, norma, articulo)`.
- El cálculo de un beneficio busca el régimen **vigente en cada mes del periodo de cómputo**. Si cambia a mitad del semestre (por ejemplo, exclusión del REMYPE), cada tramo se calcula con su régimen **[INFERENCIA]**.

## Integraciones (mecanismo)

- **T-Registro / PLAME:** el régimen y la categoría de la empresa se reportan con las tablas paramétricas (tipo de trabajador, régimen de salud). Para la microempresa con SIS se usa el concepto **0811** (Seguro Integral de Salud) en lugar de 0804. Detalle de archivos en [[PE-LAB-002]].
- Conceptos PLAME propios de los regímenes:
  - 0314 BETA (Ley 31110): solo afecto a renta de 5.ª.
  - 0126 / 0127: ingresos del conductor de la microempresa con SIS o con seguro regular.
  - 0811: aporte al SIS.
- Validación del certificado REMYPE: hoy lo administra SUNAT (Ley 32353, Sétima Disposición Complementaria Final). No hay API pública verificada. **[NV]**

## Impacto contable (cuentas PCGE 2019 / 2026)

Cuentas del PCGE 2019 verificadas en `sources/texto/pcge-2019.txt`.

| Hecho | Debe | Haber |
|---|---|---|
| Aporte al SIS de la microempresa | 6271 Régimen de prestaciones de salud **[INFERENCIA]** | 4039 Otras instituciones **[INFERENCIA]** |
| EsSalud agrario (6 % o 9 %) | 6271 | 4031 ESSALUD |
| Gratificación y CTS agrarias prorrateadas en la RD | 6214 Gratificaciones y 6291 CTS, separadas del básico **[INFERENCIA]** | 4111 |
| BETA | 622 Otras remuneraciones **[INFERENCIA]** | 4111 |
| SCTR y seguro de vida (pequeña empresa) | 6273 y 6274 | 42 Cuentas por pagar comerciales (comprobante de la aseguradora) **[INFERENCIA]** |

Las provisiones mensuales de cada régimen siguen el esquema de [[PE-LAB-005]], con el factor del régimen (por ejemplo, la gratificación de la pequeña empresa se provisiona al 50 %).

## Casos de prueba (datos sintéticos)

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Pequeña empresa con REMYPE vigente; trabajador contratado el 1-3-2026; remuneración S/ 2 000; gratificación de diciembre de 2026 con semestre completo | 2 000 × 0,5 = **1 000,00**; bonificación del 9 % = **90,00** |
| 2 | Mismo trabajador, CTS de noviembre de 2026 (periodo mayo–octubre completo). Computable = 2 000 + 1/6 de la gratificación de julio (julio: 4 meses completos × 2 000 × 0,5 / 6 = 666,67) | 1/6 de 666,67 = 111,11; computable 2 111,11; CTS = 2 111,11 × 15/30 × 6/12 = **527,78** **[INFERENCIA sobre cómo se aplica 1/6 en la pequeña empresa]** |
| 3 | Microempresa; trabajador con 14 meses de servicio; vacaciones | Gana **15 días** al cumplir el primer año; sin gratificación ni CTS |
| 4 | Microempresa sin REMYPE vigente | Se aplican las reglas del **régimen general**; el ERP bloquea la regla MICRO |
| 5 | Trabajador contratado el 1-2-2025; la empresa se inscribe en el REMYPE el 1-6-2026 | Mantiene el régimen general |
| 6 | Agrario, empresa con 250 trabajadores, RB 1 230, periodo noviembre de 2026 | EsSalud agrario 9 % = **110,70**; BETA **369,00** |
| 7 | Agrario, empresa con 40 trabajadores y ventas de 800 UIT | EsSalud agrario 6 % = **73,80** |
| 8 | Agrario, despido arbitrario después de 3 años completos, RD 51,82 | 45 × 3 = 135 RD = **6 995,70** |
| 9 | Pequeña empresa, despido injustificado después de 7 años, remuneración S/ 3 000 | 20 × 7 = 140 remuneraciones diarias, tope 120 → 120 × 100 = **12 000,00** |

Comprobación del caso 2: 2 000 × 0,5 = 1 000 por semestre completo; julio de 2026 con marzo–junio = 4 meses → 1 000 × 4/6 = 666,67. Un sexto: 666,67 / 6 = 111,11. CTS anual = 15 remuneraciones diarias = 2 111,11 / 30 × 15 = 1 055,56; medio año = **527,78**.

## Preguntas abiertas para el especialista

1. ¿Se publicó el reglamento de la Ley 32353? Si es así, ¿desde qué fecha rige y qué cambia en el REMYPE?
2. EsSalud agrario: ¿qué tasa paga una empresa con más de 100 trabajadores pero ventas menores a 1 700 UIT?
3. Agrario con prorrateo: ¿la gratificación incluida en la RD es inafecta y lleva bonificación del 9 %?
4. CTS de la pequeña empresa: ¿el sexto de gratificación se suma antes de aplicar las 15 remuneraciones diarias?
5. ¿Hay un servicio de SUNAT para validar el certificado REMYPE por RUC?
