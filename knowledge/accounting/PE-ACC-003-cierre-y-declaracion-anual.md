---
id: PE-ACC-003
titulo: Cierre mensual y anual, estados financieros, DJ anual de renta (FV 710), participación de trabajadores e impuesto diferido
dominio: contabilidad
modulos: [contabilidad, activos, planillas, tesoreria, inventarios]
normas:
  - TUO LIR, arts. 37 (incisos i, l, q, v), 44 (b, c, d, f, j), 55 y 61
  - Reglamento LIR, arts. 22, 33 y 34
  - D. Leg. 892, arts. 2, 3, 4, 5, 6 y 10 (texto actualizado al 19-8-2018 por Editora Perú)
  - D.S. 009-98-TR (Reglamento del D. Leg. 892), arts. 2, 3, 4 y 6
  - RS 000386-2025/SUNAT (cronograma de la DJ anual del ejercicio 2025)
  - RS 234-2006/SUNAT, arts. 2, 3, 4, 5 y 8 (legalización y empaste)
  - Ley 29720, art. 5, y Res. SMV 011-2012-SMV/01 (ver advertencia sobre su vigencia)
vigente_desde: 2017-01-01      # tasa de 29,5 % (D. Leg. 1261)
vigente_hasta: null
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/texto/lir-capvi.txt (arts. 37 y 44), lir-capvii.txt (art. 55), lir-capix.txt (art. 61)
  - sources/texto/reglamento-lir-cap9.txt (arts. 33 y 34)
  - sources/oficial/contable/dleg-892.pdf → sources/texto/dleg-892.txt (D. Leg. 892 + D.S. 009-98-TR, El Peruano)
  - sources/oficial/contable/mtpe-guia-participacion-utilidades.pdf → sources/texto/mtpe-guia-participacion-utilidades.txt
  - sources/oficial/contable/sunat-cronograma-renta-2025.html → sources/texto/sunat-cronograma-renta-2025.txt
  - sources/oficial/contable/sunat-ayuda-fv710-completo-2025.pdf → sources/texto/sunat-ayuda-fv710-completo-2025.txt
  - sources/oficial/contable/smv-preguntas-frecuentes-smv-virtual.pdf → sources/texto/smv-preguntas-frecuentes-smv-virtual.txt
  - sources/oficial/rs-234-2006.htm → sources/texto/rs-234-2006.txt
  - sources/oficial/contable/pcge-2026.pdf → sources/texto/pcge-2026-catalogo.txt
---

## Definición funcional

El cierre es una secuencia de procesos con dependencias. El ERP debe ejecutarla en orden, bloquear el periodo al terminar y dejar trazabilidad de cada ajuste. El cierre anual agrega la conciliación contable-tributaria (adiciones y deducciones), la participación de los trabajadores, el impuesto a la renta corriente y diferido, y los estados financieros.

## Cierre mensual (orden propuesto)

Cada paso depende de los anteriores. El orden es **[INFERENCIA]** de diseño, armado con las normas citadas.

1. Corte de documentos: ventas (CPE) y compras recibidas del periodo; propuesta del SIRE ([[PE-ACC-001]]).
2. Inventarios: recepciones pendientes (cuenta 28), costo de ventas y kardex cerrado; mermas y desmedros ([[PE-INV-002]]).
3. Planilla del mes y provisiones laborales: gratificación, vacaciones y CTS ([[PE-LAB-002]], [[PE-LAB-003]]).
4. Depreciación y amortización, con doble libro ([[PE-AF-001]]).
5. Devengos: servicios recibidos sin comprobante (4211 "no emitidas") y ventas devengadas sin comprobante (1211). El catálogo 2026 lo prevé en la cuenta 12 y en su cap. IV-D.
6. Conciliación bancaria y de la cuenta de detracciones ([[PE-TRE-002]]).
7. **Diferencia de cambio** de las partidas monetarias al TC de cierre ([[PE-TRE-001]]; Reglamento LIR art. 34 d) para periodos menores a un año).
8. Destino: traslado elemento 6 → 9 / 791 ([[PE-ACC-002]]).
9. Liquidación del IGV (40111 / 1673) y pago a cuenta de renta: D 1671 / C 40171 o C 1041 al pagar. Percepciones y retenciones: [[PE-TAX-012]].
10. Revisión del balance de comprobación y **bloqueo del periodo**. Los libros electrónicos tienen plazos máximos de atraso (RS 234-2006 art. 8 y Anexo 2; el Anexo 2 no se releyó **[NV]**).

## Cierre anual (orden propuesto)

1. Cierres mensuales de enero a diciembre completos.
2. Inventario físico y su valorización (Reglamento LIR art. 35; [[PE-ACC-001]]); ajustes por faltantes y sobrantes.
3. Estimaciones contables: deterioro de cuentas por cobrar, de inventarios y de activos; provisiones (NIC 37).
4. Conciliación contable-tributaria: adiciones y deducciones (sección siguiente).
5. **Participación de los trabajadores** (D. Leg. 892), calculada sobre la renta neta tributaria.
6. **Impuesto a la renta corriente** (29,5 %) e **impuesto diferido** (NIC 12).
7. Asientos de cierre de resultados con el elemento 8: 80 → 89; la 89 al patrimonio (59). Dinámica de las cuentas 8x del catálogo 2026.
8. Estados financieros y notas; aprobación por la junta.
9. DJ anual (FV 710) y pago de regularización dentro del cronograma.
10. Pago de la participación: dentro de los 30 días naturales siguientes al vencimiento de la DJ (D. Leg. 892 art. 6).
11. Asiento de apertura del ejercicio siguiente.

## Estados financieros

| Tema | Regla | Fuente |
|---|---|---|
| Juego completo | Estado de situación financiera, estado de resultados, estado de resultado integral, flujos de efectivo, cambios en el patrimonio y notas | SMV, preguntas frecuentes sobre la Ley 29720, preg. 5 (documento de 2015) |
| Marco contable | NIIF plenas oficializadas por el CNC o NIIF para las PYMES; el PCGE 2026 se homologa con ambas | Res. 002-2026-EF/30, art. 1; catálogo 2026, Introducción |
| Versión vigente de la NIIF para las PYMES | Versión 2025, aprobada por la Res. 005-2025-EF/30; NIIF plenas por la Res. 006-2025-EF/30 | Considerandos de la Res. 002-2026-EF/30 |
| Quién usa NIIF plenas y quién la NIIF para las PYMES | Criterio de tamaño fijado por el CNC | **[NV]**: no se ubicó la resolución vigente del CNC con los umbrales |
| Envío a la SMV de empresas no supervisadas | Ley 29720 art. 5: ingresos o activos ≥ 3 000 UIT, estados auditados por sociedad de auditoría y formatos del portal de la SMV | SMV, preguntas frecuentes (preg. 1, 6, 12) |
| Vigencia del envío a la SMV | Según la información encontrada, el Tribunal Constitucional declaró inconstitucional el art. 5 de la Ley 29720 (Exp. 00009-2014-PI/TC, sentencia del 4-3-2016) | **[NV]**: solo resultado de búsqueda; la ficha del SIL de la SMV redirige a gob.pe y no se leyó |
| Empresas con valores inscritos en el RPMV y supervisadas | Presentan información financiera a la SMV con formatos y plazos propios | **[NV]**: no revisado |

Diseño: el ERP produce los estados desde el mapeo cuenta → rubro, versionado por plan ([[PE-ACC-002]]) y por marco (NIIF plenas o PYMES). Debe permitir el estado de resultados por naturaleza (elementos 6, 7 y 8) y por función o categoría (elemento 9 y, en 2026, NIIF 18).

## DJ anual de renta de tercera categoría (FV 710)

- Tasa del Régimen General: **29,5 %** sobre la renta neta (LIR art. 55, texto del D. Leg. 1261, vigente desde 1-1-2017). Hay tasas especiales: agrario, acuicultura y forestal (notas del art. 55).
- FV 710 Completo: sección informativa (identificación; información complementaria: alquileres, mermas y desmedros, desuso, pérdidas extraordinarias, gastos con no domiciliados, vehículos A2-A4 y B1.3-B1.4, gastos de representación, EBITDA, D. Leg. 1488, NIIF, etc.) y sección determinativa (I Estados financieros, II Impuesto a la renta, III Créditos, IV Deuda tributaria, V ITF). Fuente: SUNAT, ayuda del FV 710 Completo 2025.
- **Cronograma del ejercicio 2025** (RS 000386-2025/SUNAT):
  - General (ingresos netos 2024 > 1 700 UIT, inicio de actividades en 2025, grupos económicos de la Ley 31112, fuera de la Ley 31940): del 26-mar-2026 al 10-abr-2026 según el último dígito del RUC; buenos contribuyentes, 13-abr-2026.
  - Personas naturales y MYPE de la Ley 31940 (ingresos 2024 ≤ 1 700 UIT): del 27-may-2026 al 9-jun-2026; buenos contribuyentes, 10-jun-2026.
- Cronograma del ejercicio 2026 (se declara en 2027): no publicado al 8-12-2026 (el del 2025 salió el 30-12-2025). **[NV]** Debe guardarse como parámetro por ejercicio.
- Las diferencias temporales y permanentes obligan a ajustar el resultado contable en la DJ. La forma de contabilizar no hace perder una deducción, salvo que la ley la condicione al registro contable (Reglamento LIR art. 33).

### Adiciones y deducciones típicas

| Concepto | Tipo | Regla | Norma |
|---|---|---|---|
| Depreciación contable mayor que la tasa máxima tributaria | Adición temporal (se deduce cuando el activo termina de depreciarse contablemente o se da de baja **[INFERENCIA]**) | Se acepta la contabilizada hasta el tope | Reglamento LIR art. 22; [[PE-AF-001]] |
| Gastos sin comprobante válido, o con comprobante de no habido (salvo que regularice al 31-12), de RUC dado de baja o de sujeto sin capacidad operativa | Adición permanente | No deducibles | LIR art. 44 j) |
| Multas, recargos, intereses moratorios del Código Tributario y sanciones del sector público | Adición permanente | No deducibles | LIR art. 44 c) |
| Impuesto a la renta | Adición permanente | No deducible | LIR art. 44 b) |
| Donaciones y liberalidades (salvo el art. 37 x) | Adición permanente | No deducibles | LIR art. 44 d) |
| Provisiones no admitidas: cobranza dudosa sin cumplir requisitos, deudas entre vinculadas, deudas garantizadas o renovadas; provisiones genéricas | Adición: temporal si luego se admite el castigo, permanente si nunca se admite **[INFERENCIA]** | Solo las admitidas por la ley | LIR art. 44 f); art. 37 i) |
| Remuneraciones, gratificaciones y rentas de cuarta o quinta no pagadas hasta el vencimiento de la DJ | Adición temporal; se deduce en el ejercicio de pago | Deducibles si se pagan dentro del plazo de la DJ | LIR art. 37 l) y v) |
| Gastos de representación sobre el 0,5 % de los ingresos brutos (máx. 40 UIT) | Adición permanente | Tope | LIR art. 37 q) |
| Depreciación tributaria mayor que la contable (p. ej. regímenes acelerados) | Deducción temporal | — | [[PE-AF-001]] |

Diseño: tabla `ajuste_tributario(ejercicio, concepto, tipo [temporal|permanente], signo [adicion|deduccion], monto, origen [automatico|manual], cuenta_origen, norma)`. Las automáticas salen del doble libro de activos, de las facturas marcadas como no deducibles (no habido, sin capacidad operativa, sin bancarización) y de las cuentas de multas (6592 Sanciones administrativas en 2026; 409 para la deuda).

## Participación de los trabajadores (D. Leg. 892)

| Regla | Detalle | Norma |
|---|---|---|
| Quién | Trabajadores del régimen privado de empresas con rentas de tercera categoría | D. Leg. 892 art. 1 |
| Porcentaje sobre la renta anual antes de impuestos | Pesqueras 10 % · Telecomunicaciones 10 % · Industriales 10 % · Mineras 8 % · Comercio al por mayor y menor, y restaurantes 8 % · Otras actividades 5 % | art. 2 |
| Actividad aplicable | CIIU Rev. 3; si hay varias, la de mayores ingresos brutos del ejercicio | D.S. 009-98-TR art. 3 |
| Base | Renta imponible del ejercicio después de compensar pérdidas de ejercicios anteriores | art. 4 |
| Reparto | 50 % por días efectivamente laborados (incluye descanso pre y postnatal y ausencias que la ley considera asistencias); 50 % por remuneraciones | art. 2 (modif. Ley 30792); D.S. 009-98-TR arts. 4 y 6 |
| Tope por trabajador | 18 remuneraciones mensuales "vigentes al cierre del ejercicio" (ley). Para el remanente, el reglamento toma como base el **promedio mensual** de las remuneraciones del ejercicio. El remanente va a FONDOEMPLEO y, si la región supera 2 200 UIT de remanente en el ejercicio, al gobierno regional (excepto Lima y Callao) | D. Leg. 892 arts. 2 y 3 (modif. Ley 28756); D.S. 009-98-TR arts. 7 y 8 (modif. D.S. 017-2011-TR) |
| Jornada parcial | Participa en proporción a la jornada | art. 5 |
| Descanso médico por accidente de trabajo o enfermedad ocupacional | Participa en igualdad de condiciones (los días de descanso acreditado no reducen su parte) | art. 5, párrafo incorporado por la Ley 29783 (5.ª DCM) |
| Exclusión por tamaño | No participan los trabajadores de cooperativas, autogestionarias, sociedades civiles y **empresas que no excedan de 20 trabajadores** | Guía del MTPE (nota 2). La norma de rango legal que contiene la exclusión no se ubicó en el texto actualizado **[NV]** |
| Conteo de trabajadores | Suma de trabajadores de cada mes (si varía en el mes, el mayor número) ÷ 12; la fracción ≥ 0,5 sube a la unidad. Cuenta a los contratados directamente: indeterminados, modales y a tiempo parcial | D.S. 009-98-TR art. 2 |
| Plazo de pago | 30 días naturales desde el vencimiento de la DJ anual; después genera interés moratorio previo requerimiento escrito | art. 6 |
| Tratamiento tributario | Gasto deducible para la renta de tercera categoría | art. 10 |
| Cuentas | Gasto **6294 Participación en las utilidades**; pasivo **413** (catálogo 2026). "La participación de los trabajadores se reconoce en la cuenta 62" (catálogo 2026, elemento 8) | PCGE 2026 |

Vigencia: el texto descargado está actualizado al 19-8-2018. Reformas posteriores (sector agrario, Ley 31110; eléctricas y otras) no se revisaron. **[NV]**

**Tensión de plazos:** la participación es renta de quinta categoría para el trabajador. La LIR (art. 37 v) la hace deducible en el ejercicio solo si se paga dentro del plazo de la DJ. El D. Leg. 892 permite pagarla hasta 30 días después. Si se paga en ese margen, la deducción pasaría al ejercicio de pago. **[INFERENCIA]** Confirmar con el especialista; el ERP debe alertar.

## Impuesto diferido (NIC 12)

- Diferencia temporal deducible (p. ej. depreciación contable en exceso) → activo diferido: D **3712** / C **882** (catálogo 2026).
- Diferencia temporal imponible → pasivo diferido: D 882 / C **4912**.
- Las diferencias permanentes (multas, gastos sin sustento) no generan diferido.
- Impuesto corriente: D **881** / C **40171** (catálogo 2026). "Solamente la cuenta 88 recoge directamente los efectos del impuesto a las ganancias" (catálogo 2026, elemento 8).
- Tasa: la que se espera aplicar al revertir; hoy 29,5 %. Las MYPE del RMT tienen tasa escalonada **[NV en esta ficha]**.

## Legalización de libros físicos

- Libros y registros llevados en papel (manuales u hojas sueltas): se legalizan **antes de usarse** ante notario o, a falta de este, juez de paz letrado o juez de paz de la provincia del domicilio fiscal. En Lima y Callao, cualquier notario de ambas provincias (RS 234-2006 arts. 2 y 3).
- El notario pone una constancia en la primera hoja y sella todas las hojas foliadas (art. 2.2). Folios y números de legalización solo numéricos (art. 2.4).
- Segundo libro y siguientes: acreditar que se terminó el anterior o presentar el último folio legalizado (art. 4).
- Hojas sueltas o continuas: empaste por ejercicio dentro de los **4 primeros meses** del ejercicio siguiente. Si hay menos de 20 hojas, puede abarcar varios ejercicios (art. 5).
- Libro de planillas: se rige por el D.S. 001-98-TR (art. 3).
- Los libros electrónicos (PLE y SIRE) no se legalizan. **[INFERENCIA]** Por su regulación propia; no se releyó.
- Diseño: impresión foliada con numeración continua que no se reinicia, y registro del número de legalización, notario y fecha por libro.

## Casos de prueba (datos sintéticos)

**Caso 1. Cierre anual 2026, empresa comercial con 35 trabajadores (participación 8 %)**

| Concepto | S/ |
|---|---:|
| Utilidad contable antes de participación e IR | 1 000 000,00 |
| (+) Depreciación en exceso (temporal) | 20 000,00 |
| (+) Multas SUNAT (permanente) | 5 000,00 |
| (+) Gastos sin comprobante válido (permanente) | 15 000,00 |
| (+) Provisión genérica de cobranza dudosa (temporal **[INFERENCIA]**) | 10 000,00 |
| Renta neta antes de participación | 1 050 000,00 |
| Participación 8 % × 1 050 000 | 84 000,00 |
| Renta neta imponible (1 050 000 − 84 000) | 966 000,00 |
| IR corriente 29,5 % | 284 970,00 |
| Diferido activo: (20 000 + 10 000) × 29,5 % | 8 850,00 |
| Gasto por IR (284 970 − 8 850) | 276 120,00 |
| Utilidad neta (1 000 000 − 84 000 − 276 120) | 639 880,00 |

Comprobaciones: 966 000 × 0,295 = 284 970,00. 30 000 × 0,295 = 8 850,00.

Asientos (PCGE 2026):

| Asiento | Cuenta | Debe | Haber |
|---|---|---:|---:|
| Participación | 6294 Participación en las utilidades | 84 000,00 | |
| | 413 Participaciones por pagar | | 84 000,00 |
| IR corriente | 881 Impuesto a las ganancias – corriente | 284 970,00 | |
| | 40171 Renta de tercera categoría | | 284 970,00 |
| IR diferido | 3712 IR diferido – resultados | 8 850,00 | |
| | 882 Impuesto a las ganancias – diferido | | 8 850,00 |
| Aplicación de pagos a cuenta (200 000) | 40171 | 200 000,00 | |
| | 1671 Pagos a cuenta del impuesto a las ganancias | | 200 000,00 |
| **Totales** | | **577 820,00** | **577 820,00** |

Saldo de regularización por pagar en la 40171: 284 970 − 200 000 = 84 970,00.

**Caso 2. Umbral de 20 trabajadores** (D.S. 009-98-TR art. 2)
- Suma anual de trabajadores por mes = 246 → 246 / 12 = 20,5 → se redondea a 21 → excede 20 → reparte.
- Suma = 245 → 20,42 → 20 → no excede → no reparte.

**Caso 3. Reparto (solo para probar la fórmula)**: participación de 84 000; 50 % = 42 000 por días y 42 000 por remuneraciones.
- A: 360 días, remuneración anual 60 000 (5 000 al mes). B: 240 días, 30 000 (2 500 al mes). Totales: 600 días y 90 000.
- A = 42 000 × 360/600 + 42 000 × 60 000/90 000 = 25 200 + 28 000 = **53 200**.
- B = 42 000 × 240/600 + 42 000 × 30 000/90 000 = 16 800 + 14 000 = **30 800**.
- Suma 84 000. Topes de 18 remuneraciones: A 90 000 y B 45 000; ninguno se supera, no hay remanente.

**Caso 4. Tope**: trabajador con remuneración promedio de 1 500 al mes (ley y reglamento coinciden si no varió en el año) y participación calculada de 30 000 → tope 27 000 → remanente 3 000 a FONDOEMPLEO o a la región.

**Caso 5. DJ 2025, RUC terminado en 5, régimen general** → vence el 6-abr-2026; si es MYPE de la Ley 31940 → 3-jun-2026.

**Caso 6. Libro diario en hojas sueltas de 2026** → empaste a más tardar el 30-abr-2027.

## Preguntas abiertas para el especialista

- Deducción de la participación pagada después del vencimiento de la DJ pero dentro de los 30 días del D. Leg. 892.
- Base del tope: ¿remuneración vigente al cierre (ley) o promedio mensual (D.S. 009-98-TR art. 7)?
- Norma vigente que excluye a empresas de hasta 20 trabajadores y reformas posteriores a 2018 (agrario, eléctricas).
- Resolución vigente del CNC sobre quién aplica NIIF para las PYMES y quién NIIF plenas.
- Vigencia de la obligación de enviar estados financieros a la SMV tras la sentencia del TC (2016).
- Casillas exactas del FV 710 para cada adición y deducción (cartilla de instrucciones de SUNAT, no descargada).
- Anexo 2 de la RS 234-2006 (plazos máximos de atraso) en su texto vigente.
