---
id: PE-LAB-005
titulo: Gratificaciones, CTS, vacaciones, horas extras y asignación familiar (régimen general)
dominio: planillas
modulos: [planillas, rrhh, contabilidad, tesoreria]
normas:
  - Ley 27735 y su reglamento D.S. 005-2002-TR (modificado por D.S. 017-2002-TR)
  - Ley 30334, art. 1 y 3; D.S. 012-2016-TR, art. 3-7
  - TUO del D. Leg. 650, Ley de CTS (D.S. 001-97-TR)
  - D. Leg. 713 (art. 10, 17 y 19 modificados por el D. Leg. 1405) y su reglamento D.S. 012-92-TR
  - D.S. 007-2002-TR, TUO de la Ley de Jornada, art. 8 y 10
  - Ley 25129 (asignación familiar)
vigente_desde: 2026-10-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/laboral/ds-005-2002-tr.pdf → sources/texto/ds-005-2002-tr.txt
  - sources/oficial/laboral/ds-017-2002-tr.pdf → sources/texto/ds-017-2002-tr.txt
  - sources/oficial/laboral/ley-30334.pdf → sources/texto/ley-30334.txt
  - sources/oficial/laboral/ds-001-97-tr-tuo-cts.pdf → sources/texto/ds-001-97-tr-tuo-cts.txt
  - sources/oficial/laboral/mtpe-compendio-regimen-privado.pdf → sources/texto/mtpe-compendio-regimen-privado.txt (D. Leg. 713, D.S. 012-92-TR, D.S. 007-2002-TR, Ley 25129)
  - sources/oficial/laboral/mtpe-boletin-151-gratificacion.pdf → sources/texto/mtpe-boletin-151-gratificacion.txt
  - sources/oficial/laboral/pcge-2019.pdf → sources/texto/pcge-2019.txt
  - sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv
---

## Definición funcional

Reglas de cálculo de los beneficios periódicos del régimen general de la actividad privada. Los recortes por régimen (MYPE, agrario) están en [[PE-LAB-004]]; los montos que dependen de la RMV, en [[PE-LAB-001]]; la retención de quinta y la liquidación al cese, en [[PE-LAB-006]].

## Códigos PLAME de cada beneficio (Tabla 22)

Afectación según `sources/texto/plame-tablas-parametricas/21_T22_Ing_Trib_y_Desc_.tsv` (tablas paramétricas al 30-11-2026).

| Beneficio | Código | Afecto a EsSalud | ONP / AFP | Renta 5.ª |
|---|---|---|---|---|
| Gratificación de julio y diciembre (Ley 30334) | **0406** | No | No | Sí |
| Gratificación proporcional o trunca (Ley 30334) | **0407** | No | No | Sí |
| Bonificación extraordinaria (Ley 30334) | **0312** | No | No | Sí |
| Bonificación extraordinaria proporcional | **0313** | No | No | Sí |
| CTS | **0904** | No | No | No |
| Remuneración vacacional | **0118** | Sí | Sí | Sí |
| Vacaciones truncas | **0114** | Sí | Sí | Sí |
| Compensación vacacional (venta de días, art. 19) | **0117** | Sí | Sí | Sí |
| Indemnización por vacaciones no gozadas | **0504** | No | No | No |
| Horas extras 25 % | **0105** | Sí | Sí | Sí |
| Horas extras 35 % | **0106** | Sí | Sí | Sí |
| Trabajo en feriado o día de descanso | **0107** | Sí | Sí | Sí |
| Asignación familiar | **0201** | Sí | Sí | Sí |

Notas:
- Las dos fuentes de SUNAT no coinciden en el texto. En las tablas paramétricas (TSV, 30-11-2026), 0406 no tiene descripción, y 0312, 0313 y 0407 se titulan "Ley 29351 y 30334". En la Tabla 22 en PDF (`sources/oficial/plame/tabla22-conceptos-22-09-2026.pdf`), 0406 y 0312 se describen como conceptos de la Ley 29351 para **2009–2014**, y solo los pesqueros tienen códigos propios de la Ley 30334 (0408, 0409). Usar 0406, 0407, 0312 y 0313 para las gratificaciones desde 2015 es la lectura más probable por la afectación, pero es **[INFERENCIA]**. Confirmar con SUNAT o con el especialista.
- 0405 "Gratificaciones proporcionales" (Ley 27735, art. 7) está afecta a EsSalud y a pensiones en la tabla: no usarlo para la trunca inafecta.
- El código 0401 (gratificación afecta a todo) no sirve para la gratificación legal del sector privado desde la Ley 30334. 0412 y 0413 son del CAS ([[PE-LAB-004]]).

## 1. Gratificaciones de julio y diciembre

**Derecho.** Nace si el trabajador está laborando en la quincena de julio o de diciembre. Cuentan como laborados: vacaciones, licencia con goce, días con subsidio de seguridad social, accidente de trabajo remunerado o subsidiado y lo que una ley declare laborado (D.S. 005-2002-TR, art. 2).

**Remuneración computable.**
- La remuneración regular, en dinero o en especie (art. 3.1). Para conceptos variables se aplica el art. 17 de la Ley de CTS. Los complementarios variables son regulares si se percibieron **al menos 3 meses en el semestre**; se suman y se dividen entre 6 (art. 3.1; MTPE, Boletín 151).
- No son computables los conceptos del art. 19 de la Ley de CTS (gratificaciones extraordinarias, utilidades, condiciones de trabajo, canasta, movilidad supeditada, etc.) (art. 3.1).
- Fecha de corte: remuneración **vigente al 30 de junio** (julio) y **al 30 de noviembre** (diciembre) (art. 3.2).

**Periodos y proporcionalidad.**
- Semestres enero–junio y julio–diciembre (art. 3.3, con fe de erratas).
- Semestre completo = una remuneración. Si no, **1/6 por mes calendario completo** (art. 3.3 y 3.4).
- Los días no laborados que no cuentan como laborados se descuentan a razón de **1/30 de la fracción** de un mes, es decir, remuneración / 6 / 30 por día (art. 3.4, texto del D.S. 017-2002-TR).

**Pago.** En la primera quincena de julio y de diciembre; el plazo no se puede pactar (art. 4).

**Gratificación trunca.** Al cese, si tiene al menos un mes íntegro de servicios. Proporcional a los meses calendario completos del semestre del cese. Remuneración computable: la vigente al **mes anterior** al cese. Se paga con los demás beneficios dentro de las 48 horas (art. 5).

**Inafectación y bonificación extraordinaria.**
- Las gratificaciones de julio y diciembre no están afectas a aportes, contribuciones ni descuentos, salvo los de ley o autorizados por el trabajador (Ley 30334, art. 1). Sí están afectas al impuesto a la renta (Tabla 22, columna de renta de 5.ª).
- El aporte a EsSalud que correspondería se paga al trabajador como **bonificación extraordinaria** no remunerativa ni pensionable (Ley 30334, art. 3): **9 %** de la gratificación; **6,75 %** si el trabajador tiene EPS (D.S. 012-2016-TR, art. 5, según El Peruano; artículo **[NV]** en texto oficial).
- La bonificación se paga con la gratificación y, al cese, con la gratificación proporcional (D.S. 012-2016-TR, art. 6). La inafectación alcanza a las gratificaciones proporcionales (art. 3) y a la parte proporcional de la RIA, que debe estar desagregada en la planilla (art. 4).

## 2. Compensación por tiempo de servicios (CTS)

**Ámbito.** Trabajadores del régimen común con jornada promedio de al menos 4 horas diarias (D.S. 001-97-TR, art. 4). Exclusiones en el art. 6 y en [[PE-LAB-004]].

**Devengue.** Desde el primer mes de vínculo; luego toda fracción se cuenta por treintavos (art. 2).

**Tiempo computable.** Días de trabajo efectivo. Se descuentan las inasistencias injustificadas a razón de 1/30 por día. Sí cuentan: enfermedad o accidente hasta 60 días al año (del 1 de noviembre al 31 de octubre), descanso pre y post natal, suspensión con goce, huelga no declarada ilegal y días con remuneración en un proceso de despido (art. 8).

**Remuneración computable.**
- Básica más todo lo que perciba regularmente en dinero o especie, de libre disposición, incluida la alimentación principal (art. 9).
- Se toma la remuneración de **abril** (depósito de mayo) y de **octubre** (depósito de noviembre) (art. 10 y 21).
- Variables complementarios: regulares si se percibieron al menos 3 de 6 meses; se suman y se dividen entre 6 (art. 16).
- Comisionistas y destajeros: promedio del semestre (art. 17).
- **Gratificaciones: 1/6 de lo percibido en el semestre** (art. 18). Para el depósito de noviembre, la gratificación de julio; para el de mayo, la de diciembre **[INFERENCIA por los semestres del art. 21]**. La bonificación extraordinaria no entra porque es no remunerativa (Ley 30334, art. 3) **[INFERENCIA]**.
- No computables: art. 19 (gratificaciones extraordinarias, utilidades, condiciones de trabajo, canasta, movilidad supeditada a la asistencia, asignación por educación razonable, asignaciones por cumpleaños o nacimiento, refrigerio que no es alimentación principal, etc.) y art. 20.

**Depósito.** Tantos dozavos de la remuneración computable como meses completos en el semestre; la fracción de mes, por treintavos (art. 21). Dentro de los **primeros 15 días naturales de mayo y de noviembre**; si el último día es inhábil, el siguiente día hábil (art. 22). Semestres: noviembre–abril y mayo–octubre.

**Liquidación al trabajador.** Dentro de los 5 días hábiles del depósito (art. 29).

**CTS trunca.** Si el cese ocurre antes de completar el semestre, el empleador la paga directamente dentro de las 48 horas, con la remuneración vigente a la fecha del cese (art. 3).

**Disponibilidad.** La Ley 32322 permite disponer del 100 % de la CTS hasta el 31-12-2026 (nivel E: EY, Infobae). Desde 2027 vuelve la intangibilidad parcial y el empleador debe comunicar el monto intangible al banco. La regla anterior era el excedente de 4 remuneraciones brutas (Ley 30334, art. 5). La regla de 2027 es **[NV]**.

## 3. Vacaciones

**Derecho.** 30 días calendario por año completo de servicios (D. Leg. 713, art. 10), con récord:
- jornada de 6 días: al menos 260 días efectivos;
- jornada de 5 días: al menos 210 días efectivos;
- jornada de 4 o 3 días, o paralizaciones autorizadas: no más de 10 faltas injustificadas.

**Días que cuentan para el récord** (art. 12): jornada mínima de 4 horas, trabajo en día de descanso, sobretiempo de 4 horas o más en un día, enfermedad o accidente hasta 60 días al año, pre y post natal, permiso sindical, faltas autorizadas, vacaciones del año anterior y huelga no declarada ilegal.

**Año de labor.** Desde la fecha de ingreso, o desde la fecha que fije el empleador si compensa la fracción (art. 11).

**Remuneración vacacional.** La que percibiría si siguiera trabajando; se toma la remuneración computable de la CTS (art. 15). Se paga **antes** del inicio del descanso (art. 16).

**Adelanto** (D. Leg. 1405). Por acuerdo escrito se pueden adelantar días a cuenta de vacaciones futuras. Al cese, el adelanto se compensa con las truncas; lo que no se pueda compensar no se le cobra al trabajador (art. 10, último párrafo).

**Fraccionamiento** (art. 17, D. Leg. 1405). A pedido escrito del trabajador:
- 15 días en bloques de 7 y 8 días seguidos;
- los otros 15, en periodos de 1 día como mínimo.
El orden de los bloques se fija por escrito.

**Acumulación.** Hasta 2 descansos seguidos, por escrito, si goza al menos 7 días cada año (art. 18).

**Reducción de 30 a 15 días** ("venta"). Por escrito, con una compensación de 15 días de remuneración. Solo se puede reducir la parte que se fracciona en periodos menores a 7 días (art. 19). PLAME 0117.

**Vacaciones no gozadas: triple remuneración** (art. 23). Si no se gozan dentro del año siguiente al que se ganaron, el trabajador recibe:
1. la remuneración por el trabajo (la planilla normal);
2. una remuneración por el descanso no gozado (0118);
3. una **indemnización** de una remuneración, no sujeta a aportes, contribuciones ni tributos (0504).
Se usa la remuneración vigente cuando se pagan. La indemnización no alcanza a gerentes o representantes que decidieron no gozar el descanso (D.S. 012-92-TR, art. 24).

**Vacaciones truncas.** Al cese con récord incompleto: dozavos por mes y treintavos por día computable (D. Leg. 713, art. 22), siempre que tenga al menos un mes de servicios (D.S. 012-92-TR, art. 23). Si cesa con un año ya ganado y no gozado (aún dentro del plazo), cobra la remuneración vacacional íntegra sin indemnización (art. 22).

## 4. Horas extras y feriados

- El sobretiempo es voluntario (D.S. 007-2002-TR, art. 9). Recargo mínimo de **25 %** por hora las 2 primeras horas y **35 %** desde la tercera, sobre el valor hora de la remuneración (art. 10).
- El número de horas para aplicar la sobretasa se cuenta por exceso sobre la **jornada diaria** (D.S. 012-2002-TR, art. 2, citado en el compendio del MTPE).
- Se puede compensar con descanso equivalente por acuerdo (art. 10, segundo párrafo **[NV: texto no transcrito]**).
- Valor hora = remuneración mensual / 30 / horas de la jornada diaria. **[INFERENCIA, práctica común; la norma no da la fórmula]**
- **Feriado trabajado sin descanso sustitutorio:** se paga la labor con una sobretasa del **100 %** (D. Leg. 713, art. 9). La remuneración del feriado ya está en el sueldo mensual (art. 8). PLAME 0107.
- Mínimo nocturno: RMV × 1,35 (D.S. 007-2002-TR, art. 8; [[PE-LAB-001]]).

## 5. Asignación familiar

10 % de la RMV (S/ 123 desde el 1-10-2026) para trabajadores con hijos menores de 18 años o que cursan estudios superiores, hasta 6 años después de la mayoría de edad (Ley 25129, art. 1 y 2). Es remuneración regular: entra en la base de gratificación, CTS y vacaciones (D.S. 001-97-TR, art. 9) **[INFERENCIA]**. PLAME 0201. Detalle de vigencias en [[PE-LAB-001]].

## Fórmulas y parámetros (con vigencia)

```
rem_computable_grati = rem_vigente(30-jun | 30-nov) + Σ variables_regulares(semestre) / 6
grati = rem_computable_grati × meses_completos / 6 − rem_computable_grati / 180 × dias_no_computables
bonif_30334 = grati × (0.09 | 0.0675 si EPS)
rem_computable_cts = rem(abril | octubre) + Σ variables_regulares / 6 + grati_semestre / 6
cts = rem_computable_cts / 12 × meses + rem_computable_cts / 360 × dias
vac_truncas = rem_vacacional / 12 × meses + rem_vacacional / 360 × dias   # base: pregunta abierta 2
he = valor_hora × (1.25 × min(h, 2) + 1.35 × max(h − 2, 0))
```

Parámetros con vigencia: tasas de bonificación (9 % / 6,75 %), días de vacaciones por régimen, mínimo de 3 de 6 meses para la regularidad, fechas de corte (30-jun, 30-nov, abril, octubre), plazos de pago (15-jul, 15-dic, 15-may, 15-nov) y RMV ([[PE-LAB-001]]).

Redondeo: a 2 decimales con mitad hacia arriba, al final de cada concepto. No hay norma de redondeo. **[INFERENCIA]**

## Entidades y estados

- `beneficio_periodo(trabajador, tipo, periodo, rem_computable, meses, dias, monto, codigo_plame, estado)`. Estados: `provisionado → calculado → aprobado → pagado/depositado → liquidacion_entregada` (CTS, art. 29).
- `record_vacacional(trabajador, año_desde, año_hasta, dias_efectivos, cumple_record, dias_ganados, dias_gozados, dias_vendidos, fecha_limite_goce)`. Alerta cuando se acerca `fecha_limite_goce` (fin del año siguiente): pasado ese día nace la indemnización.
- `fraccionamiento_vacacional(trabajador, record, bloques[], acuerdo_escrito)`, con validación del art. 17.
- `deposito_cts(trabajador, semestre, entidad, cuenta, monto, fecha_deposito, constancia)`.

## Integraciones (mecanismo)

- **PLAME** ([[PE-LAB-002]]): los códigos de la tabla de arriba van en el archivo `.rem`. La gratificación se declara en el periodo en que se paga (julio, diciembre).
- **Bancos:** depósito de CTS en la entidad que elija el trabajador (D.S. 001-97-TR, art. 23 y 32), con archivo de pago masivo por banco (ficha PE-TRE-003, pendiente).
- **Quinta categoría:** la gratificación y la bonificación son gravadas y entran como "gratificaciones ordinarias" en la proyección ([[PE-LAB-006]]).

## Impacto contable (cuentas PCGE 2019 / 2026)

Cuentas verificadas en `sources/texto/pcge-2019.txt`. La equivalencia con el PCGE 2026 (obligatorio desde 2028) está pendiente **[NV]**.

**Provisiones mensuales** (devengo mensual de beneficios semestrales o anuales):

| Provisión | Debe | Haber |
|---|---|---|
| Gratificación: 1/6 de la remuneración computable | 6214 Gratificaciones | 4114 Gratificaciones por pagar |
| Bonificación extraordinaria Ley 30334: 9 % de lo anterior | 622 Otras remuneraciones **[INFERENCIA]** | 4114 **[INFERENCIA]** |
| CTS: (remuneración + 1/6 de gratificación) / 12 | 6291 Compensación por tiempo de servicio | 4151 Compensación por tiempo de servicios |
| Vacaciones: remuneración / 12 | 6215 Vacaciones | 4115 Vacaciones por pagar |
| EsSalud sobre la provisión de vacaciones (afecta) | 6271 | 4031 ESSALUD **[INFERENCIA]** |

La gratificación y la CTS no generan EsSalud (Ley 30334, art. 1; Tabla 22, códigos 0406 y 0904).

**Pago o depósito:**

| Hecho | Debe | Haber |
|---|---|---|
| Pago de gratificación y bonificación | 4114 | 4017 (40173 renta de 5.ª, si se retiene) y 10 Efectivo |
| Depósito de CTS | 4151 | 10 Efectivo |
| Pago de vacaciones (gozadas o vendidas) | 4115 | 4032 ONP o 417 AFP, 40173 y 10 Efectivo |
| Indemnización por vacaciones no gozadas | 623 Indemnizaciones al personal | 4115 o 419 **[INFERENCIA]** |
| Horas extras | 6211 Sueldos y salarios | 4111 |
| Ajuste de provisión vs. monto real | Diferencia contra la misma cuenta 62 | 41 |

Si la empresa usa la clase 9 (costos por destino), las cuentas 62 se transfieren con la 79 a centros de costo. **[INFERENCIA]**

## Casos de prueba (datos sintéticos)

Todos con redondeo a 2 decimales, mitad hacia arriba. Aritmética comprobada con un script en Python (Decimal).

**G1. Gratificación de diciembre de 2026 con meses incompletos.** Ingreso el 15-8-2026; básico S/ 3 000 + asignación familiar S/ 123 (vigente al 30-11-2026).
- Meses calendario completos del semestre: setiembre, octubre, noviembre y diciembre = 4 (agosto no cuenta). Contar diciembre supone que el trabajador sigue laborando hasta el 31-12 **[INFERENCIA, práctica]**.
- Gratificación (0406) = 3 123 × 4 / 6 = **2 082,00**
- Bonificación (0312) = 2 082,00 × 9 % = **187,38**
- Total = **2 269,38**

**G2. Igual que G1, con 2 faltas injustificadas en octubre.**
- Descuento = 3 123 / 6 / 30 × 2 = 17,35 × 2 = **34,70** (D.S. 005-2002-TR, art. 3.4)
- Gratificación = 2 082,00 − 34,70 = **2 047,30**; bonificación = **184,26**

**G3. Semestre completo con horas extras regulares.** Básico S/ 2 500 + asignación familiar S/ 123; horas extras de julio a diciembre: 200, 0, 150, 0, 250, 0 (3 meses con pago).
- 3 de 6 meses → regulares. Promedio = 600 / 6 = 100,00
- Gratificación = 2 500 + 123 + 100 = **2 723,00**
- Bonificación 9 % = **245,07**. Si tiene EPS: 6,75 % = **183,80**

**C1. CTS de noviembre de 2026, semestre completo (mayo–octubre).** Básico S/ 3 000; asignación familiar S/ 113 hasta setiembre y S/ 123 desde octubre.
- Gratificación de julio de 2026 = 3 000 + 113 = 3 113,00 → 1/6 = **518,83**
- Remuneración computable (octubre) = 3 000 + 123 + 518,83 = **3 641,83**
- CTS (0904) = 3 641,83 / 12 × 6 = **1 820,92**

**C2. CTS de noviembre de 2026 con periodo incompleto.** Ingreso el 11-6-2026; básico S/ 3 000 + asignación familiar S/ 123 en octubre.
- Gratificación de julio: 0 meses completos en enero–junio → 0; sexto = 0
- Tiempo: 20 días de junio (11 al 30) + 4 meses (julio a octubre)
- 3 123 / 12 = 260,25; meses = 260,25 × 4 = 1 041,00; días = 260,25 / 30 × 20 = 173,50
- CTS = **1 214,50**

**V1. Vacaciones truncas.** Remuneración computable S/ 3 123; récord trunco de 7 meses y 12 días.
- 3 123 / 12 × 7 = 1 821,75; 3 123 / 360 × 12 = 104,10 → **1 925,85** (0114)

**V2. Vacaciones no gozadas (triple).** Récord ganado el 1-3-2025, no gozado al 28-2-2026; remuneración vigente al pagar S/ 3 123.
- Remuneración de marzo de 2026 por el trabajo (planilla normal)
- Remuneración vacacional (0118) = **3 123,00**
- Indemnización (0504, inafecta) = **3 123,00**

**V3. Venta de 15 días.** Remuneración S/ 3 000; acuerdo escrito de reducir a 15 días.
- Compensación (0117) = 3 000 / 30 × 15 = **1 500,00**; remuneración vacacional por los 15 días gozados (0118) = **1 500,00**
- Validación: la reducción debe salir de la parte de 15 días fraccionable en periodos menores a 7 días.

**V4. Fraccionamiento no válido.** Pedido de bloques 5 + 10 + 15. El ERP rechaza: los primeros 15 días deben ser 7 + 8 o 15 seguidos (art. 17).

**H1. Horas extras.** Remuneración S/ 3 000; jornada de 8 horas; un día con 3 horas extras.
- Valor hora = 3 000 / 30 / 8 = 12,50
- 2 horas al 25 %: 2 × 12,50 × 1,25 = **31,25** (0105)
- 1 hora al 35 %: 12,50 × 1,35 = **16,88** (0106)
- Total = **48,13**

**P1. Provisión mensual.** Remuneración S/ 3 000 sin asignación familiar.

| Provisión | Cálculo | Monto | Asiento |
|---|---|---|---|
| Gratificación | 3 000 / 6 | 500,00 | 6214 / 4114 |
| Bonificación | 500,00 × 9 % | 45,00 | 622 / 4114 |
| CTS | (3 000 + 500) / 12 | 291,67 | 6291 / 4151 |
| Vacaciones | 3 000 / 12 | 250,00 | 6215 / 4115 |
| EsSalud del sueldo | 3 000 × 9 % | 270,00 | 6271 / 4031 |
| EsSalud de la provisión de vacaciones | 250,00 × 9 % | 22,50 | 6271 / 4031 |

## Preguntas abiertas para el especialista

1. Gratificación de diciembre: ¿se incluye diciembre como mes completo si se paga el 15? ¿Con qué meses se promedian las horas extras de diciembre si aún no se pagan?
2. Vacaciones truncas: ¿la base incluye el sexto de la gratificación, como la CTS (art. 15 del D. Leg. 713 remite a la remuneración computable de la CTS)?
3. CTS trunca: ¿qué sexto de gratificación se usa cuando el semestre del cese aún no tiene gratificación pagada?
4. Bonificación extraordinaria: confirmar el artículo del D.S. 012-2016-TR que fija el 6,75 % y su cuenta contable (622 o 6214).
5. Ley 32322: ¿qué intangibilidad de la CTS rige desde el 1-1-2027 y qué debe comunicar el empleador al banco?
6. ¿La asignación familiar entra en el valor hora de las horas extras?
