---
id: PE-LAB-001
titulo: Remuneración mínima vital (RMV) con vigencia y conceptos que dependen de ella
dominio: planillas
modulos: [planillas, rrhh, contabilidad]
normas:
  - D.S. 015-2026-TR (RMV S/ 1 230 desde el 1-10-2026; segundo tramo a S/ 1 300 pendiente de otro D.S.)
  - Ley 25129 (asignación familiar) y D.S. 035-90-TR
  - D.S. 007-2002-TR, TUO de la Ley de Jornada, art. 8 (mínimo nocturno)
  - Ley 31110, art. 3 (régimen agrario)
  - D.S. 013-2013-PRODUCE, TUO de la Ley MYPE, art. 52 y 53
  - TUO del D. Leg. 728 (D.S. 003-97-TR), art. 8 (remuneración integral anual)
vigente_desde: 2026-10-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/ds-015-2026-tr.pdf → sources/texto/ds-015-2026-tr.txt
  - sources/oficial/laboral/mtpe-compendio-regimen-privado.pdf → sources/texto/mtpe-compendio-regimen-privado.txt (Ley 25129, D.S. 007-2002-TR, D.S. 003-97-TR)
  - sources/oficial/laboral/mtpe-compendio-regimenes-especiales-2023.pdf → sources/texto/mtpe-compendio-regimenes-especiales-2023.txt (Ley 31110, D.S. 013-2013-PRODUCE)
  - sources/oficial/laboral/ley-32353-consolidado.pdf → sources/texto/ley-32353-consolidado.txt
  - sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv
---

## Definición funcional

La RMV es el piso de remuneración mensual de la actividad privada por jornada completa. Varios montos de la planilla se calculan como porcentaje o múltiplo de ella. El ERP debe guardarla como **tabla con vigencia** y derivar los demás montos en el momento del cálculo, nunca como constantes.

## Tabla RMV

| Desde | Hasta | Monto | Norma | Evidencia |
|---|---|---|---|---|
| 2025-01-01 | 2026-09-30 | S/ 1 130 | D.S. 006-2024-TR | El monto lo confirma el D.S. 015-2026-TR, art. 1.1 ("pasará a ascender de S/ 1,130.00"). El número del D.S. y la fecha de inicio son **[NV]** |
| 2026-10-01 | — | **S/ 1 230** | D.S. 015-2026-TR, art. 1.2 | A (texto local) |
| Por definir (1.er semestre de 2027) | — | S/ 1 300 | D.S. 015-2026-TR, art. 1.2: "se establece mediante Decreto Supremo a emitirse durante el primer semestre del año 2027" | **No programar**: falta el D.S. que fije la fecha |

UIT 2026: S/ 5 500 (D.S. 301-2025-EF; ver [[PE-LAB-006]]). Se usa para los topes que dependen de la UIT, no de la RMV.

## Conceptos que dependen de la RMV

| Concepto | Fórmula | Monto desde el 1-10-2026 | Norma | Código PLAME (Tabla 22) |
|---|---|---|---|---|
| Asignación familiar | 10 % del "ingreso mínimo legal" | S/ 123,00 (antes S/ 113,00) | Ley 25129, art. 1 y 2 | 0201 |
| Aporte mínimo a EsSalud (jornada completa) | 9 % × RMV | S/ 110,70 | Ley 26790, art. 6 (tasa 9 %; citado por el TUO MYPE, art. 63, sin leer el texto de la ley). El monto lo publicó El Peruano el 1-10-2026. El artículo que fija la base mínima es **[NV]**. Ver [[PE-LAB-003]] | 0804 |
| Remuneración mínima nocturna (22:00–06:00) | RMV × 1,35 | S/ 1 660,50 | D.S. 007-2002-TR, art. 8 | Sin código propio. Se declara en 0121/0122 **[INFERENCIA]** |
| Mínimo en la microempresa | RMV | S/ 1 230 | D.S. 013-2013-PRODUCE, art. 52 | 0121 |
| Excepción nocturna en MYPE | Sin sobretasa del 35 % si la jornada es habitualmente nocturna | — | D.S. 013-2013-PRODUCE, art. 53 (y art. 62 para la pequeña empresa) | — |
| Remuneración básica agraria (RB) | ≥ RMV | S/ 1 230 | Ley 31110, art. 3 c) | 0121 |
| Gratificación agraria prorrateada | 16,66 % × RB | S/ 204,92 | Ley 31110, art. 3 c) | Ver [[PE-LAB-004]] |
| CTS agraria prorrateada | 9,72 % × RB | S/ 119,56 | Ley 31110, art. 3 c) | Ver [[PE-LAB-004]] |
| Remuneración diaria agraria (RD) | (RB + grat. + CTS) / 30 | S/ 51,82 | Ley 31110, art. 3 d) | — |
| BETA agraria | 30 % × RMV, no remunerativa | S/ 369,00 | Ley 31110, art. 3 e) | 0314 (solo afecta a renta de 5.ª) |
| Sobretasa nocturna agraria | 35 % de la RMV | S/ 430,50 | Ley 31110, art. 3 n) | — |
| Vacaciones truncas agrarias | 8,33 % × RB | S/ 102,46 sobre una RB igual a la RMV | Ley 31110, art. 3 g) | 0114 |

Notas:
- La prensa oficial (El Peruano, 1-10-2026) informa una "remuneración diaria agraria" de S/ 41. Esa cifra es RMV / 30 y no incluye la gratificación ni la CTS prorrateadas que exige la Ley 31110, art. 3 d). Si el trabajador elige cobrar CTS y gratificaciones en sus fechas, la RD es RB / 30 = S/ 41. **[INFERENCIA]** Confirmar con el especialista cuál usar como mínimo.
- La Ley 25129 dice "ingreso mínimo legal". La práctica administrativa (MTPE, SUNAFIL) lo lee como RMV. **[INFERENCIA]**
- La asignación familiar se paga mientras haya hijos menores de 18 años, o hasta 6 años más si el hijo cursa estudios superiores (Ley 25129, art. 2). Si un convenio colectivo da un monto mayor, se paga el mayor (art. 3).

## Mínimos y topes que no dependen de la RMV (para no mezclarlos)

| Concepto | Base | Norma |
|---|---|---|
| Remuneración integral anual (RIA) | Remuneración mensual ≥ 2 UIT (S/ 11 000 en 2026) | D.S. 003-97-TR, art. 8 **[NV: el artículo vigente no se releyó en esta sesión]** |
| Deducción de 7 UIT en quinta categoría | UIT del ejercicio | LIR, art. 46. Ver [[PE-LAB-006]] |
| Prima de seguros AFP | RMA trimestral | Ver [[PE-LAB-003]] |

## Qué recalcular cuando cambia la RMV

1. **Desde el periodo de devengue** de la nueva RMV (octubre de 2026 en adelante), no desde la fecha de pago.
2. Remuneración básica de quien gana menos que la nueva RMV, o que la RMV × 1,35 si trabaja de noche (D.S. 007-2002-TR, art. 8). El ERP debe alertar y no subir sueldos en silencio.
3. Asignación familiar (0201) de todos los que la tienen.
4. Base mínima de EsSalud (0804) de los trabajadores a jornada completa.
5. RB, RD, BETA y sobretasa nocturna de los trabajadores agrarios.
6. **Beneficios que se calculan después con la remuneración vigente a una fecha de corte** (ver [[PE-LAB-005]]):
   - Gratificación de diciembre: remuneración vigente al 30 de noviembre (D.S. 005-2002-TR, art. 3.2). En 2026 incluye la asignación familiar de S/ 123.
   - CTS de noviembre: remuneración de octubre (D.S. 001-97-TR, art. 10 y 21). En 2026 usa S/ 123.
   - Vacaciones: remuneración de cuando se pagan (D. Leg. 713, art. 15 y 23).
7. Versión del PDT PLAME: SUNAT publica una versión nueva con cada RMV (PLAME 4.7 para la RMV de S/ 1 230; ver [[PE-LAB-002]]).
8. Subvención de las modalidades formativas: el mínimo está ligado a la RMV (Ley 28518) **[NV: artículo no verificado]**.

## Entidades y estados

- `parametro_legal(codigo, valor, unidad, vigente_desde, vigente_hasta, norma, articulo, estado)`, con estado `publicado | anunciado_sin_fecha | derogado`. El segundo tramo de S/ 1 300 se registra como `anunciado_sin_fecha`, sin `vigente_desde`.
- `concepto_derivado(codigo, formula, parametro_base, codigo_plame, regimenes)`. Ejemplo: `AF = 0.10 × RMV`, PLAME 0201, régimen general, MYPE y agrario (Ley 31110, art. 3 m), en proporción a los días trabajados).
- Al publicar una RMV nueva, el ERP lista los trabajadores afectados y los periodos ya cerrados con devengue posterior a la vigencia, que habría que reliquidar.

## Integraciones (mecanismo)

- PLAME: el archivo `.rem` lleva el concepto 0201 con el monto devengado y pagado. Las estructuras no cambiaron con la versión 4.7 ([[PE-LAB-002]]).
- Fuente de vigilancia: El Peruano, sección Trabajo (D.S. de RMV) y orientación de SUNAT (versión PLAME).

## Impacto contable (cuentas PCGE 2019 / 2026)

Cuentas verificadas en el texto local del PCGE 2019 (`sources/texto/pcge-2019.txt`). El PCGE 2026 mantiene la estructura y es obligatorio desde el 1-1-2028; las equivalencias se confirman al cargar su catálogo **[NV]**.

| Hecho | Debe | Haber |
|---|---|---|
| Asignación familiar del mes | 6211 Sueldos y salarios **[INFERENCIA: forma parte de la remuneración]** | 4111 Sueldos y salarios por pagar |
| EsSalud sobre la base mínima | 6271 Régimen de prestaciones de salud | 4031 ESSALUD |
| BETA agraria (no remunerativa) | 622 Otras remuneraciones **[INFERENCIA]** | 4111 / 419 |

El cambio de la RMV no genera asientos propios. Cambia los montos de las provisiones mensuales de gratificación, CTS y vacaciones ([[PE-LAB-005]]).

## Casos de prueba (datos sintéticos)

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | Devengue de setiembre de 2026, trabajador con un hijo | Asignación familiar 0201 = 1 130 × 10 % = **113,00** |
| 2 | Devengue de octubre de 2026, mismo trabajador | 0201 = 1 230 × 10 % = **123,00** |
| 3 | Octubre de 2026, básico S/ 1 230 + asignación familiar S/ 123 | Base EsSalud 1 353,00; EsSalud = **121,77** (mayor que el mínimo de 110,70) |
| 4 | Octubre de 2026, trabajador nocturno con básico S/ 1 600 | Alerta: mínimo nocturno **1 660,50**; faltan 60,50 |
| 5 | Agrario, RB = RMV, con prorrateo | Grat. 204,92; CTS 119,56; RD = (1 230 + 204,92 + 119,56) / 30 = 1 554,48 / 30 = **51,82**; BETA **369,00** |
| 6 | Se registra el segundo tramo de S/ 1 300 sin fecha | El cálculo de cualquier periodo sigue usando 1 230; el parámetro queda en `anunciado_sin_fecha` |
| 7 | Gratificación de diciembre de 2026 de un trabajador con asignación familiar | La remuneración computable al 30-11-2026 incluye **123,00** de asignación familiar, no 113,00 |

## Preguntas abiertas para el especialista

1. ¿Qué RD agraria mínima controla SUNAFIL: S/ 41 (RB / 30) o S/ 51,82 (con prorrateo)?
2. ¿Qué artículo vigente fija la base mínima de EsSalud igual a la RMV y cómo se aplica a tiempo parcial y a ingresos o ceses a mitad de mes?
3. ¿Se proratea la asignación familiar en el mes de ingreso o de cese en el régimen general? (Ley 31110, art. 3 m) lo dice solo para el agrario.)
4. Confirmar el número y la fecha del D.S. de la RMV de S/ 1 130.
