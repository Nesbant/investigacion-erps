---
id: PE-LAB-006
titulo: Retención de renta de quinta categoría, liquidación de beneficios sociales al cese y boleta de pago
dominio: planillas
modulos: [planillas, rrhh, contabilidad, tesoreria]
normas:
  - TUO de la LIR (D.S. 179-2004-EF), art. 18 (inafectaciones), 34, 46, 53 y 75
  - Reglamento de la LIR (D.S. 122-94-EF), art. 26-A, 40 y 41 (texto del D.S. 033-2017-EF)
  - TUO del D. Leg. 728 (D.S. 003-97-TR), art. 34 y 38
  - D.S. 001-97-TR, art. 3; D.S. 005-2002-TR, art. 5; D. Leg. 713, art. 22 y 23; D.S. 012-92-TR, art. 23
  - D.S. 001-98-TR, art. 18-21 (boleta de pago), vigente por la 2.ª Disposición Complementaria Final del D.S. 018-2007-TR
  - UIT 2026 S/ 5 500 (D.S. 301-2025-EF)
vigente_desde: 2026-01-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/texto/lir-capvi.txt (art. 46), lir-capvii.txt (art. 53), lir-capx.txt (art. 75), lir-capiv.txt (art. 18), lir-capv.txt (art. 34)
  - sources/texto/rlir-cap10.txt (art. 40 y 41), rlir-cap6.txt (art. 26-A)
  - sources/oficial/laboral/mtpe-compendio-regimen-privado.pdf → sources/texto/mtpe-compendio-regimen-privado.txt (D.S. 003-97-TR, D. Leg. 713, D.S. 012-92-TR, D.S. 001-98-TR, D.S. 018-2007-TR)
  - sources/oficial/laboral/ds-001-97-tr-tuo-cts.pdf, ds-005-2002-tr.pdf
  - sources/oficial/laboral/pcge-2019.pdf → sources/texto/pcge-2019.txt
  - sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv
---

## Definición funcional

Tres procesos que comparten datos:
1. **Retención mensual de quinta categoría**: el empleador proyecta la renta anual del trabajador, calcula el impuesto anual y retiene una fracción cada mes (LIR, art. 75; RLIR, art. 40).
2. **Liquidación de beneficios sociales al cese**: remuneración pendiente, CTS trunca, gratificación trunca, vacaciones, indemnización si corresponde y retención final de quinta.
3. **Boleta de pago**: el documento que acredita cada pago, incluida la liquidación.

Las reglas de cada beneficio están en [[PE-LAB-005]]; los recortes por régimen, en [[PE-LAB-004]]; las tasas de AFP, ONP y EsSalud, en [[PE-LAB-003]].

## 1. Retención de quinta categoría

### Ámbito

Rentas del trabajo personal en relación de dependencia (LIR, art. 34). Gravadas: remuneraciones, gratificaciones, bonificación extraordinaria de la Ley 30334, vacaciones, horas extras, utilidades. Inafectas: indemnizaciones laborales y CTS (LIR, art. 18, segundo párrafo, incisos a) y c)), y la indemnización por vacaciones no gozadas (D. Leg. 713, art. 23 c)).

### Parámetros 2026 (UIT S/ 5 500)

| Parámetro | Norma | Valor 2026 |
|---|---|---|
| Deducción fija | LIR, art. 46, primer párrafo | 7 UIT = **S/ 38 500** |
| Deducción adicional por gastos | LIR, art. 46, cuarto párrafo | Hasta 3 UIT = S/ 16 500 |
| Escala (art. 53, desde 2015) | Hasta 5 UIT: 8 % | Hasta S/ 27 500 |
| | Más de 5 hasta 20 UIT: 14 % | Hasta S/ 110 000 |
| | Más de 20 hasta 35 UIT: 17 % | Hasta S/ 192 500 |
| | Más de 35 hasta 45 UIT: 20 % | Hasta S/ 247 500 |
| | Más de 45 UIT: 30 % | Más de S/ 247 500 |

La escala es **progresiva acumulativa**: cada tramo paga su tasa solo sobre la parte de la base que cae en él (LIR, art. 53).

### Las 3 UIT de gastos **no** las descuenta el empleador

Desde el 1-1-2017, la retención solo resta las **7 UIT** (LIR, art. 75, primer párrafo, modificado por el D. Leg. 1258; RLIR, art. 40 b), modificado por el D.S. 033-2017-EF). Los gastos adicionales los deduce el trabajador en su declaración anual y recupera el exceso como devolución.

Qué gastos califican (LIR, art. 46; RLIR, art. 26-A):

| Gasto | Porcentaje deducible | Sustento |
|---|---|---|
| Arrendamiento o subarrendamiento de inmuebles en el país | 30 % de la renta convenida | Recibo por arrendamiento o comprobante electrónico |
| Honorarios de médicos y odontólogos (4.ª categoría) | 30 % | Recibo por honorarios electrónico |
| Otros servicios de 4.ª categoría (salvo directores, art. 33 b)) | 30 % | Recibo por honorarios electrónico |
| Aportes a EsSalud de trabajadores del hogar | 100 % | Formulario 1676 (RLIR, art. 26-A c)) |
| Hoteles y restaurantes (CIIU 55 y 56) | 15 % del importe con IGV | Comprobante electrónico de un emisor con esa actividad (RLIR, art. 26-A d)) |

Requisitos comunes (LIR, art. 46): comprobante electrónico; el emisor no puede estar no habido, de baja ni ser sujeto sin capacidad operativa; pago con medios de pago de la Ley 28194 sin importar el monto (salvo el EsSalud del hogar); se deduce en el ejercicio en que se paga; el total no supera 3 UIT.

El inciso b) (intereses de créditos hipotecarios para primera vivienda) figura como derogado por el D. Leg. 1381 desde el 1-1-2019 en el texto local de la LIR. **[NV: confirmar que no se reincorporó después]**

**Donaciones:** si el trabajador solo tiene rentas de quinta, se deducen recién en diciembre, en el ajuste final (RLIR, art. 40 b)).

### Procedimiento mensual (RLIR, art. 40)

a) **Proyección:** remuneración ordinaria del mes × meses que faltan para terminar el año (incluido el mes) + gratificaciones ordinarias del ejercicio + remuneraciones y otros conceptos ya puestos a disposición en meses anteriores (participaciones, reintegros, sumas extraordinarias).
b) Se resta la deducción de **7 UIT**.
c) Se aplica la escala del art. 53 → **impuesto anual**. Se restan los créditos y saldos a favor del art. 88 b) y c).
d) El impuesto anual se fracciona así:

| Mes | Se resta del impuesto anual | Divisor |
|---|---|---|
| Enero a marzo | Nada | 12 |
| Abril | Retenciones de enero a marzo | 9 |
| Mayo a julio | Retenciones de enero a **abril** | 8 |
| Agosto | Retenciones de enero a julio | 5 |
| Setiembre a noviembre | Retenciones de enero a **agosto** | 4 |
| Diciembre | Retenciones de enero a noviembre | Ajuste final |

Importante: en mayo, junio y julio se resta siempre lo retenido hasta abril, no hasta el mes anterior. Lo mismo en setiembre a noviembre con lo retenido hasta agosto. Restar "todo lo retenido antes" es un error común.

e) **Mes con ingresos extraordinarios** (utilidades, reintegros, gratificaciones o bonificaciones extraordinarias): primero se calcula la retención ordinaria con a) a d). Luego se suma el ingreso extraordinario al resultado de a) y b), se aplica la escala y se resta el impuesto de c). Esa diferencia se retiene **completa** ese mes, además de la ordinaria.
f) Si se paga por semana o quincena, la retención del mes se reparte entre las fechas de pago. Las remuneraciones en especie se incluyen a valor de mercado.

### Casos especiales (RLIR, art. 41)

- **Remuneración variable:** se aplica el art. 40. El empleador **puede optar** por usar como remuneración mensual el promedio del mes y los 2 anteriores (sin gratificaciones), y luego sumar las gratificaciones y participaciones del mes. La opción se toma en enero y se mantiene todo el año. Si un trabajador con remuneración variable entra después del 1 de enero, la retención empieza después de 3 meses completos (art. 41 a)).
- **Ingreso después del 1 de enero:** la base es la remuneración del mes de ingreso (art. 41 b)).
- **Varios empleadores en el año:** el nuevo empleador suma las remuneraciones y retenciones acreditadas según lo que disponga SUNAT (art. 41 c)). Si el trabajador tiene más de un empleador a la vez, retiene el que paga más (LIR, art. 75, segundo párrafo).
- **Cese:** ajuste final en el mes del cese, con todas las remuneraciones y gratificaciones del año, incluidas las gravadas por el cese, menos 7 UIT, escala del art. 53, menos créditos y retenciones (art. 41 d)).

### Códigos PLAME

| Concepto | Código |
|---|---|
| Retención de renta de quinta categoría | 0605 |
| Regularización de quinta de un ejercicio anterior | 0621 |
| Devolución de retención en exceso | 0928 |
| Impuesto de quinta asumido por el empleador | 0918 (es ingreso gravado) |
| Ingresos de 4.ª categoría considerados de 5.ª | 0923 |

Afectación a renta de 5.ª de cada ingreso: columna "RENTA 5TA CATEGORÍA RETENCIONES" de la Tabla 22 (`sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv`). Ejemplos: 0406 y 0312 gravados; 0904 (CTS), 0501 (indemnización por despido) y 0504 (indemnización vacacional) no gravados.

## 2. Liquidación de beneficios sociales al cese

### Plazo

**48 horas** desde el cese para la CTS trunca (D.S. 001-97-TR, art. 3) y para la gratificación trunca "conjuntamente con todos los beneficios sociales" (D.S. 005-2002-TR, art. 5.4).

### Componentes

| Componente | Regla | Norma | PLAME |
|---|---|---|---|
| Remuneración de los días trabajados del mes | Remuneración / 30 × días | — | 0121 |
| CTS trunca | Desde el último depósito; remuneración vigente a la fecha del cese; dozavos y treintavos | D.S. 001-97-TR, art. 3 y 21 | 0904 |
| Gratificación trunca | Meses calendario completos del semestre; remuneración del mes anterior al cese; requiere al menos 1 mes | D.S. 005-2002-TR, art. 5 | 0407 |
| Bonificación extraordinaria proporcional | 9 % o 6,75 % de la gratificación trunca | Ley 30334, art. 3; D.S. 012-2016-TR, art. 6 | 0313 |
| Vacaciones ganadas y no gozadas (aún en plazo) | Una remuneración vacacional | D. Leg. 713, art. 22 | 0118 |
| Vacaciones vencidas (fuera del plazo de goce) | Remuneración vacacional + indemnización | D. Leg. 713, art. 23 | 0118 + 0504 |
| Vacaciones truncas | Dozavos y treintavos; requiere 1 mes de servicios | D. Leg. 713, art. 22; D.S. 012-92-TR, art. 23 | 0114 |
| Indemnización por despido arbitrario | 1,5 remuneraciones ordinarias mensuales por año completo; fracciones en dozavos y treintavos; **tope 12 remuneraciones**; solo después del periodo de prueba | D.S. 003-97-TR, art. 34 y 38 | 0501 |
| Retención de quinta (ajuste final) | RLIR, art. 41 d) | — | 0605 |
| Aportes ONP/AFP y EsSalud | Sobre los conceptos afectos (remuneración y vacaciones) | [[PE-LAB-003]] | 0607/0608, 0804 |

El despido por causa relacionada con la conducta o capacidad del trabajador no da indemnización (D.S. 003-97-TR, art. 34). La renuncia y el término de contrato tampoco. La indemnización de los contratos sujetos a modalidad (0503) y la de los regímenes especiales ([[PE-LAB-004]]) siguen reglas propias. **[NV: art. 76 del D.S. 003-97-TR no revisado]**

## 3. Boleta de pago

- Contiene los mismos datos que la planilla (D.S. 001-98-TR, art. 18).
- Se entrega **a más tardar el tercer día hábil** siguiente al pago (art. 19). Con acuerdo del trabajador, puede entregarse por medios electrónicos (intranet, correo u otros), con constancia de emisión y de recepción. La carga de la prueba es del empleador.
- La firma o la confirmación electrónica no implica renuncia a reclamar montos que falten (art. 20).
- Se conservan la planilla, los duplicados y las constancias **5 años** después del pago (art. 21).
- Estas reglas siguen vigentes para todos los empleadores privados (D.S. 018-2007-TR, 2.ª Disposición Complementaria Final, inciso b)).
- Firma digital de la boleta electrónica (D. Leg. 1310 y normas del MTPE). **[NV]**
- La CTS tiene además su propia liquidación, dentro de los 5 días hábiles del depósito (D.S. 001-97-TR, art. 29; [[PE-LAB-005]]).

## Fórmulas y parámetros (con vigencia)

```
impuesto(base) = Σ tramo_i × tasa_i   (escala art. 53; topes en UIT del ejercicio)
proyeccion_m = rem_ordinaria_m × (13 − m) + grati_ordinarias_pendientes + ingresos_previos
impuesto_anual_m = round2(impuesto(proyeccion_m − 7 UIT))
ret_m = round2((impuesto_anual_m − Σ ret[ventana(m)]) / divisor(m))
ret_extra_m = round2(impuesto(proyeccion_m − 7 UIT + extra_m)) − impuesto_anual_m
ret_dic = impuesto_anual_real − Σ ret[ene..nov]
indemnizacion = min(1.5 × rem × (años + meses/12 + días/360), 12 × rem)
```

Parámetros con vigencia: UIT por ejercicio, escala del art. 53 (vigente desde 2015), deducción de 7 UIT, ventanas y divisores del art. 40 (texto del D.S. 033-2017-EF, vigente desde el 1-3-2017 **[NV: fecha exacta de vigencia]**), tope de 12 remuneraciones.

Redondeo: el impuesto anual de cada mes y cada retención a 2 decimales, mitad hacia arriba. La norma no lo fija. **[INFERENCIA]**

## Entidades y estados

- `quinta_mes(trabajador, ejercicio, mes, proyeccion, base, impuesto_anual, ventana_restada, divisor, ret_ordinaria, ret_extra, ret_total, opcion_promedio_art41a)`. Guardar la traza completa permite auditar cualquier mes.
- `quinta_otros_empleadores(trabajador, ejercicio, empleador_ruc, rentas, retenciones, sustento)` (art. 41 c)).
- `cese(trabajador, fecha_cese, motivo, periodo_prueba_superado, fecha_limite_pago = fecha_cese + 48 h)`. Estados: `registrado → liquidacion_calculada → aprobada → pagada → boleta_entregada`. Alerta si se pasa el plazo de 48 horas.
- `liquidacion_linea(cese, concepto, codigo_plame, base, meses, dias, monto, afecto_essalud, afecto_pension, afecto_quinta)`.

## Integraciones (mecanismo)

- **PLAME** ([[PE-LAB-002]]): retención en 0605 dentro del archivo `.rem` del periodo de pago. Los conceptos de la liquidación se declaran en el periodo del cese. El motivo de baja va al T-Registro (Tabla 17). **[NV: plazo de la baja]**
- **Certificado de rentas y retenciones** para el trabajador y para el nuevo empleador (art. 41 c)). Formato y plazo **[NV]**.
- **Tesorería:** pago de la liquidación por transferencia; la constancia acredita el pago (D.S. 001-98-TR, art. 18).

## Impacto contable (cuentas PCGE 2019 / 2026)

Cuentas verificadas en `sources/texto/pcge-2019.txt`. La equivalencia con el PCGE 2026 (obligatorio desde 2028) está pendiente **[NV]**.

**Planilla mensual con retención de quinta:**

| Hecho | Debe | Haber |
|---|---|---|
| Devengo de la remuneración | 6211 Sueldos y salarios | 4111 Sueldos y salarios por pagar |
| Retención de quinta | 4111 | 40173 Renta de quinta categoría |
| Retención ONP / AFP | 4111 | 4032 ONP / 417 Administradoras de fondos de pensiones |
| EsSalud del empleador | 6271 | 4031 ESSALUD |
| Pago de la retención a SUNAT | 40173 | 10 Efectivo |

**Liquidación al cese** (las provisiones mensuales de [[PE-LAB-005]] se aplican primero; el ERP registra solo la diferencia contra gasto):

| Hecho | Debe | Haber |
|---|---|---|
| Gratificación y bonificación truncas | 4114 (provisión) y 6214 / 622 por la diferencia | 4114 |
| CTS trunca | 4151 (provisión) y 6291 por la diferencia | 4151 |
| Vacaciones no gozadas y truncas | 4115 (provisión) y 6215 por la diferencia | 4115 |
| Indemnización por vacaciones vencidas | 623 Indemnizaciones al personal | 4115 o 419 **[INFERENCIA]** |
| Indemnización por despido arbitrario | 623 Indemnizaciones al personal | 419 Otras remuneraciones y participaciones por pagar **[INFERENCIA]** |
| Retenciones al cese (quinta, ONP/AFP) | 41xx | 40173, 4032 / 417 |
| Pago neto | 4111, 4114, 4115, 4151, 419 | 10 Efectivo |

La indemnización por despido no se provisiona mes a mes: es un gasto al despedir. Si hay un proceso judicial, aplica NIC 37 (provisión o pasivo contingente). **[INFERENCIA]**

## Casos de prueba (datos sintéticos)

Aritmética comprobada con un script en Python (Decimal, redondeo mitad hacia arriba). UIT 2026 = 5 500.

### Q1. Quinta con remuneración variable y un bono extraordinario (ejercicio 2026)

Datos: fijo S/ 5 000 + comisiones variables. Bono extraordinario de S/ 5 000 en mayo. Sin opción del art. 41 a): se usa la remuneración real de cada mes.
- Gratificación de julio = 5 000 + promedio de comisiones de enero a junio (6 500 / 6) = **6 083,33**; bonificación 9 % = **547,50**.
- Gratificación de diciembre = 5 000 + 6 800 / 6 = **6 133,33**; bonificación = **552,00**.
- Gratificaciones aún no pagadas: se proyectan como 5 000 × 1,09 = **5 450,00** cada una. **[INFERENCIA: el art. 40 a) no dice con qué monto proyectar una gratificación futura]**

| Mes | Rem. del mes | Proyección | Base (−38 500) | Imp. anual | Se resta | Div. | Ordinaria | Extra | Total |
|---|---|---|---|---|---|---|---|---|---|
| Ene | 5 800 | 80 500,00 | 42 000,00 | 4 230,00 | — | 12 | 352,50 | — | 352,50 |
| Feb | 6 500 | 88 200,00 | 49 700,00 | 5 308,00 | — | 12 | 442,33 | — | 442,33 |
| Mar | 5 000 | 73 200,00 | 34 700,00 | 3 208,00 | — | 12 | 267,33 | — | 267,33 |
| Abr | 7 000 | 91 200,00 | 52 700,00 | 5 728,00 | 1 062,16 | 9 | 518,43 | — | 518,43 |
| May | 6 000 | 83 200,00 | 44 700,00 | 4 608,00 | 1 580,59 | 8 | 378,43 | 700,00 | 1 078,43 |
| Jun | 6 200 | 89 600,00 | 51 100,00 | 5 504,00 | 1 580,59 | 8 | 490,43 | — | 490,43 |
| Jul | 5 600 | 87 180,83 | 48 680,83 | 5 165,32 | 1 580,59 | 8 | 448,09 | — | 448,09 |
| Ago | 6 800 | 93 180,83 | 54 680,83 | 6 005,32 | 3 597,54 | 5 | 481,56 | — | 481,56 |
| Set | 5 900 | 89 580,83 | 51 080,83 | 5 501,32 | 4 079,10 | 4 | 355,56 | — | 355,56 |
| Oct | 6 100 | 90 180,83 | 51 680,83 | 5 585,32 | 4 079,10 | 4 | 376,56 | — | 376,56 |
| Nov | 6 400 | 90 780,83 | 52 280,83 | 5 669,32 | 4 079,10 | 4 | 397,56 | — | 397,56 |
| Dic | 6 000 | 91 616,16 (real) | 53 116,16 | 5 786,26 | 5 208,78 | ajuste | — | — | **577,48** |

Comprobaciones:
- Enero: 5 800 × 12 + 5 450 + 5 450 = 80 500. Impuesto: 27 500 × 8 % = 2 200 + (42 000 − 27 500) × 14 % = 2 030 → 4 230,00; / 12 = 352,50.
- Mayo (extra): base + bono = 49 700 → impuesto 5 308,00; 5 308,00 − 4 608,00 = **700,00**.
- Junio: proyección = 6 200 × 7 + 5 450 + 5 450 + ingresos previos 41 500 (incluye el bono de mayo) = 89 600.
- Julio: la gratificación pagada entra con su monto real: 6 083,33 + 547,50 = 6 630,83.
- Agosto: se resta lo retenido de enero a julio = 3 597,54 → (6 005,32 − 3 597,54) / 5 = 481,556 → 481,56.
- Setiembre: (5 501,32 − 4 079,10) / 4 = 355,555 → **355,56** (prueba el redondeo mitad hacia arriba).
- Diciembre: ingresos reales del año = remuneraciones 73 300 + bono 5 000 + gratificaciones 6 083,33 + 547,50 + 6 133,33 + 552,00 = 91 616,16. Impuesto = 2 200 + 25 616,16 × 14 % = 5 786,26. Retención de diciembre = 5 786,26 − 5 208,78 = **577,48**.
- La suma de las 12 retenciones es igual al impuesto anual: **5 786,26**.

### Q2. Gastos adicionales

El trabajador de Q1 pagó S/ 18 000 de alquiler en 2026 con recibos electrónicos y transferencia. Deducible = 30 % = 5 400. El empleador **no** cambia la retención de diciembre (sigue en 577,48). En su declaración anual, el trabajador resta 5 400: base 47 716,16 → impuesto 2 200 + 20 216,16 × 14 % = 5 030,26; saldo a favor = 5 786,26 − 5 030,26 = **756,00**.

### L1. Liquidación por despido arbitrario

Datos: ingreso el 1-3-2024; cese el 4-12-2026 (último día laborado); despido arbitrario sin causa; remuneración S/ 4 200 sin asignación familiar; ONP; vacaciones del primer año gozadas; las del segundo año (ganadas el 1-3-2026) no gozadas y aún en plazo; CTS depositada hasta octubre de 2026; gratificación de julio de 2026 pagada (4 200 + 378). Retenciones de quinta de enero a noviembre de 2026: **1 544,10** (dato de entrada, calculado con el art. 40).

| Concepto | Cálculo | Monto | PLAME |
|---|---|---|---|
| Remuneración de diciembre (4 días) | 4 200 / 30 × 4 | 560,00 | 0121 |
| CTS trunca (1 mes y 4 días) | Computable 4 200 + 4 200 / 6 = 4 900,00; 4 900 / 12 = 408,33; 4 900 / 360 × 4 = 54,44 | 462,78 | 0904 |
| Gratificación trunca (julio–noviembre = 5 meses) | 4 200 × 5 / 6 | 3 500,00 | 0407 |
| Bonificación proporcional 9 % | 3 500 × 9 % | 315,00 | 0313 |
| Vacaciones ganadas no gozadas | 1 remuneración | 4 200,00 | 0118 |
| Vacaciones truncas (9 meses y 4 días, desde el 1-3-2026) | 4 200 / 12 × 9 = 3 150,00; 4 200 / 360 × 4 = 46,67 | 3 196,67 | 0114 |
| Indemnización (2 años, 9 meses y 4 días) | 6 300 × 2 = 12 600,00; 6 300 / 12 × 9 = 4 725,00; 6 300 / 360 × 4 = 70,00 (tope 12 × 4 200 = 50 400) | 17 395,00 | 0501 |
| **Total ingresos** | | **29 629,45** | |
| ONP 13 % | (560,00 + 4 200,00 + 3 196,67) × 13 % = 7 956,67 × 13 % | −1 034,37 | 0607 |
| Quinta (ajuste final) | Ver abajo | −379,87 | 0605 |
| **Neto a pagar** | | **28 215,21** | |
| EsSalud del empleador | 7 956,67 × 9 % | 716,10 | 0804 |

Ajuste final de quinta (RLIR, art. 41 d)):
- Ingresos gravados del año: remuneraciones de enero a noviembre 46 200,00 + gratificación de julio 4 200,00 + bonificación 378,00 + diciembre 560,00 + gratificación trunca 3 500,00 + bonificación 315,00 + vacaciones 4 200,00 + vacaciones truncas 3 196,67 = **62 549,67**.
- No entran: CTS e indemnización (LIR, art. 18).
- Base = 62 549,67 − 38 500 = 24 049,67 → impuesto 8 % = **1 923,97**.
- Retención al cese = 1 923,97 − 1 544,10 = **379,87**.

Plazo de pago: hasta el **6-12-2026** a la misma hora del cese (48 horas).

### L2. Renuncia

Mismo trabajador, pero renuncia: sin indemnización. El neto baja en 17 395,00 a **10 820,21**. La quinta no cambia porque la indemnización no está gravada.

## Preguntas abiertas para el especialista

1. ¿Con qué monto se proyecta en el art. 40 a) una gratificación aún no pagada de un trabajador con comisiones: el fijo, el promedio o el último mes? ¿Se incluye la bonificación del 9 %?
2. ¿Se redondea el impuesto anual antes de dividir? ¿Hay un criterio de SUNAT?
3. CTS trunca: ¿qué sexto de gratificación se suma en un cese de diciembre? (En L1 se usó la de julio.)
4. ¿El plazo de 48 horas cuenta desde el último día laborado o desde la comunicación del despido?
5. Confirmar que el inciso b) del art. 46 de la LIR (intereses hipotecarios) sigue derogado en 2026.
6. ¿Qué formato y plazo tiene hoy el certificado de rentas y retenciones de quinta?
