---
id: REF-PCGE-EQ-2019-2026
titulo: Tabla de equivalencias PCGE 2019 → PCGE 2026 (borrador para revisión contable)
estado: borrador
validado_por: null
fecha: 2026-12-08
fuentes:
  - sources/texto/pcge-2019.txt (PCGE 2019 oficial)
  - sources/texto/pcge-2026-catalogo.txt (PCGE 2026, Res. 002-2026-EF/30)
  - reference-data/pcge/diff-catalogos-2019-2026.tsv (comparación automática hasta 5 dígitos)
---

# Equivalencias PCGE 2019 → 2026 (borrador)

**No existe tabla oficial** ni de terceros completa al 8-12-2026 (ver [[PE-ACC-002]]). Este borrador sale de comparar los dos catálogos oficiales código a código. Sirve para que el contador revise **solo lo que cambia**; nada de aquí se usa en producción sin su firma.

## Cómo se armó

1. `pcge_diff.py` extrae código y nombre de la lista de cuentas de cada PDF y compara por código. Uso: `python3 -I reference-data/pcge/pcge_diff.py sources/texto/pcge-2019.txt sources/texto/pcge-2026-catalogo.txt 5`.
2. Estados: `igual` (mismo código y nombre, ignorando tildes y mayúsculas), `CAMBIA` (mismo código, otro nombre), `NUEVA`, `ELIMINADA`.
3. **Limitación:** la extracción es mecánica. Fallan los títulos de cuentas de dos dígitos que ocupan dos líneas (14, 40, 44 salen como "eliminadas" y no lo están) y el índice de los elementos 6 a 8, que el PDF trae en columnas. Las cuentas de 3 dígitos se revisaron a mano abajo.

## Resumen a nivel de subcuenta (3 dígitos)

| Estado | Cantidad | Tratamiento |
|---|---|---|
| Igual | 283 | Automático 1:1 |
| Cambia solo la redacción | ≈ 30 | Automático 1:1 (lista A) |
| Cambia el significado | ≈ 20 | **Contador** (lista B) |
| Eliminada | ≈ 40 | **Contador**: decidir destino (lista C) |
| Nueva | ≈ 25 | Sin saldo de origen salvo reclasificación (lista D) |

Hasta 5 dígitos: 1 035 iguales, 242 con otro nombre, 316 eliminadas y 315 nuevas. El grueso está en la 39 (depreciación acumulada), que se reordenó entera.

## A. Mismo código, solo cambia la redacción (1:1 automático)

10, 105, 122 (anticipos de clientes → anticipos recibidos), 19 (estimación de cobranza dudosa → deterioro por pérdida crediticia), 215, 272, 273, 279, 298, 322, 33, 337, 34, 347, 36, 361–366, 37, 371, 39, 391, 395, 398, 409 (otros costos administrativos e intereses → sanciones y otros costos administrativos), 422 (anticipos a proveedores → anticipos otorgados), 455, 472, 491, 561, 637, 686, 693, 695, 703, 722, 723, 725, 776, 84, 841.

Revisar con el contador solo la **409** (el nombre nuevo ya no dice "intereses") y la **367** (de "inversiones mobiliarias" a "inversiones en subsidiarias, asociadas y negocios conjuntos").

## B. Mismo código, otro significado: nunca mapear por código

| Código | 2019 | 2026 | Propuesta (a validar) |
|---|---|---|---|
| 111 | Inversiones mantenidas para negociación | Inversiones al costo amortizado | Según el modelo de negocio NIIF 9 de cada inversión |
| 301 | Inversiones mantenidas hasta el vencimiento | Subsidiarias | 2019 301 → 2026 111 **[INFERENCIA]** |
| 302 | Instrumentos de derecho patrimonial | Asociadas | Según el tipo de participación |
| 303 | Certificados de participación en fondos | Negocios conjuntos | Contador |
| 492 | Participaciones de los trabajadores diferidas | Ganancia por venta con arrendamiento posterior | Contador |
| 493 | Intereses diferidos | Subsidios recibidos diferidos | 2019 495 → 2026 493 |
| 494 | Ganancia en venta con arrendamiento financiero paralelo | Pasivo del contrato | 2019 494 → 2026 492; 2019 496 (ingresos diferidos) → 2026 494 si son contratos con clientes |
| 658 | Gestión medioambiental | Diferencia de cambio | 2019 658 → 2026 **650** |
| 682 | Depreciación derecho de uso – arrendamiento financiero | Depreciación propiedades de inversión – arrendamiento financiero | Contador |
| 683 | Depreciación derecho de uso – arrendamiento operativo | Depreciación de propiedades, planta y equipo | Contador |
| 684 | Depreciación de propiedad, planta y equipo | Depreciación PPE – arrendamiento financiero | 2019 684 → 2026 **683** |
| 757 | Recuperación de deterioro de activos inmovilizados | Participación en resultados de relacionadas | 2019 778 → 2026 757; 2019 757 → contador |
| 778 | Participación en resultados de relacionadas | Intereses por préstamos a tasa efectiva | 2019 778 → 2026 757 |
| 85 | Resultado antes de impuesto | Resultado antes de impuesto y financiamiento | 2019 85 → 2026 **86** |

## C. Eliminadas: hay que elegir destino

| 2019 | Nombre | Propuesta (a validar) |
|---|---|---|
| 112, 113 | Otras inversiones financieras; acuerdo de compra | 111 u otra cuenta de la 11 según NIIF 9 |
| 166, 176 | Activos por instrumentos financieros | Contador |
| 181, 184, 185 | Costos financieros; primas por opciones; mantenimiento de activos (anticipados) | 189 otros gastos contratados por anticipado **[INFERENCIA]** |
| 274–278 | Activos biológicos y depreciaciones dentro de la 27 | Contador (la 27 de 2026 ya no lleva depreciación acumulada) |
| 304, 308 | Participaciones en acuerdos conjuntos; acuerdos de compra | 304 → 303 negocios conjuntos |
| 323 | PPE – arrendamiento operativo | 32 activos por derecho de uso (NIIF 16) |
| 372, 373 | Participaciones diferidas; intereses diferidos | Contador |
| 392–394 | Depreciaciones de arrendamiento | Reordenamiento de la 39: mapear a 5 dígitos |
| 487 | Provisión por activos por derecho de uso | **462** pasivos por arrendamiento |
| 495–497 | Subsidios, ingresos y costos diferidos | 495 → 493; 496 → 494; 497 → contador |
| 563–565 | Resultados de activos financieros para negociación | Contador |
| 572, 573 | Excedente de revaluación (acciones liberadas; relacionadas) | 573 → 586 **[INFERENCIA]** |
| 655 | Costo neto de enajenación de inmovilizados | Contador |
| 675 | Descuentos concedidos por pronto pago | **706** |
| 678 | Participación en resultados de relacionadas (pérdida) | **657** |
| 689 | Provisiones | Contador |
| 73 / 731 | Descuentos, rebajas y bonificaciones obtenidos | **606** |
| 74 / 741 | Descuentos, rebajas y bonificaciones concedidos | Contador (¿709 o menor ingreso en la 70?) |
| 755 | Recuperación de cuentas de valuación | Contador |
| 772 | Rendimientos ganados | 778 o 779 **[INFERENCIA]** |
| 775 | Descuentos obtenidos por pronto pago | **605** |
| 851 | Resultado antes de impuesto | **86** (el PCGE 2026 no trae subcuenta 861; confirmar) |

## D. Nuevas sin equivalente directo

15 / 151–153 (activos y costos de contratos con clientes), 196, 348 criptoactivos, 425 acuerdos de financiamiento, 462 pasivos por arrendamiento, 463 pasivos por reembolsos, 524 pago basado en acciones, 586, 593 adopción por primera vez de NIIF, 605, 606, 650, 657, 706, 707 ingresos como agente, 750, 758 diferencia de cambio (ingreso), 86, 883, 91–93 (gastos por categoría NIIF 18).

## Preguntas para el contador

1. ¿Las propuestas en negrita son correctas (658 → 650, 684 → 683, 675 → 706, 775 → 605, 731 → 606, 678 → 657, 778 → 757, 487 → 462, 85 → 86)?
2. ¿Dónde van los saldos de 655, 689, 755, 563–565 y 74x?
3. La 39 se reordenó entera: ¿se reclasifica la depreciación acumulada por activo desde el registro de activos fijos o desde los saldos contables?
4. ¿El ERP migra solo saldos de apertura o también reexpresa el ejercicio comparativo?

## Uso en el ERP

Tabla `pcge_equivalencia(codigo_2019, codigo_2026, tipo[1:1|1:N|N:1], regla, validado_por, fecha)`. El asiento de apertura con el plan 2026 se bloquea mientras quede alguna cuenta con saldo sin equivalencia validada (ver [[PE-ACC-002]], caso 5).
