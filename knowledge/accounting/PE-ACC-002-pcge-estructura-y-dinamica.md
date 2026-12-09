---
id: PE-ACC-002
titulo: PCGE — estructura, contabilidad por naturaleza y por destino, asientos tipo del ERP y transición al PCGE 2026
dominio: contabilidad
modulos: [contabilidad, ventas, compras, inventarios, planillas, activos, tesoreria]
normas:
  - Resolución N.º 002-2019-EF/30 del Consejo Normativo de Contabilidad (PCGE 2019, vigente hasta el 31-12-2027)
  - Resolución N.º 002-2026-EF/30 del Consejo Normativo de Contabilidad (PCGE 2026), arts. 1-3, 2.ª DCF y Única DCD
  - TUO D. Leg. 1438 (D.S. 057-2022-EF), art. 6.2 num. 2 (competencia del CNC)
  - TUO LIR, art. 61 a); Reglamento LIGV, art. 3 num. 3 y art. 5 num. 17
vigente_desde: 2019-01-01
vigente_hasta: 2027-12-31        # PCGE 2019; el PCGE 2026 rige desde 2028-01-01
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/pcge-2026-res-002-2026-ef30.pdf → sources/texto/pcge-2026-res-002-2026-ef30.txt
  - sources/oficial/contable/pcge-2026.pdf → sources/texto/pcge-2026-catalogo.txt (catálogo, 203 págs., gob.pe)
  - sources/oficial/tributario/rligv-cap2.pdf → sources/texto/rligv-cap2.txt
  - sources/oficial/tributario/rligv-cap4.htm → sources/texto/rligv-cap4.txt
  - sources/oficial/contable/pcge-2019.pdf → sources/texto/pcge-2019.txt (PCGE Modificado 2019, MEF; descargado a mano el 2026-12-08)
  - sources/repos/odoo_l10n_pe/addons/l10n_pe/data/template/account.account-pe.csv (implementación del PCGE 2019 en Odoo; solo como referencia de cómo lo resolvieron otros)
---

## Definición funcional

El PCGE es el catálogo de cuentas que usan las empresas privadas y públicas no supervisadas por la SBS. El ERP registra cada operación en cuentas **por naturaleza** (elementos 1 a 7) y, cuando la empresa lo necesita, traslada los gastos a cuentas **por destino o categoría** (elemento 9) mediante la cuenta 79.

- PCGE 2019: aprobado por la Res. 002-2019-EF/30 (citada en los considerandos de la Res. 002-2026-EF/30). Es el vigente hasta el 31-12-2027.
- PCGE 2026: aprobado por la **Res. 002-2026-EF/30** (1-9-2026, El Peruano 4-9-2026). **Obligatorio desde el 1-1-2028.** Se permite aplicarlo antes "en concordancia con las políticas contables adoptadas" (2.ª DCF). Deroga el PCGE 2019 cuando entra en vigencia (Única DCD).
- No aplica a entidades supervisadas por la SBS: la SBS dicta su propio manual (art. 1 y 1.ª DCF).
- El PCGE se subordina a las NIIF: si hay contradicción, prevalecen las NIIF (catálogo 2026, Introducción).
- El PCGE "no ha sido elaborado para satisfacer prescripciones tributarias" (catálogo 2026, sección E). Las reglas tributarias van en la configuración del ERP, no en el plan.

## Estructura de la codificación

Texto del catálogo 2026, cap. I, num. 3 (el documento dice que mantiene la estructura del PCGE Modificado 2019):

| Nivel | Dígitos | Uso |
|---|---|---|
| Elemento | 1 | 1-3 activo · 4 pasivo · 5 patrimonio · 6 gastos por naturaleza · 7 ingresos por naturaleza · 8 saldos intermediarios y resultado · 9 gastos por categoría o destino |
| Rubro o cuenta | 2 | Nivel mínimo de presentación en estados financieros |
| Subcuenta | 3 | Clases dentro del rubro |
| Divisionaria | 4 | Tipo o condición (p. ej. 4011 IGV) |
| Subdivisionaria | 5 | Método de medición o mayor detalle (p. ej. 40111 IGV cuenta propia) |

- Prescripción mínima: 3 dígitos, salvo la cuenta 40 (4 dígitos); algunas cuentas llegan a 5 dígitos (catálogo 2026, cap. IV-C). La empresa puede abrir más niveles.
- **Elemento 0 (cuentas de orden):** el catálogo 2026 no lo define (no aparece en el texto). El PCGE 2019 sí lo tenía: 01 Bienes y valores entregados, 02 Derechos sobre instrumentos financieros, 03 Otras cuentas de orden deudoras, … 09 Contrapartida de cuentas de orden acreedoras (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`). Diseño: permitir cuentas 0x como cuentas de control fuera del balance, sin que entren en los estados financieros.
- **Elemento 8 (2026):** 80 Margen comercial, 81 Producción, 82 Valor agregado, 83 Excedente bruto de explotación, 84 Resultado de operación, 85 Resultado antes de impuesto a las ganancias y financiamiento (probablemente nueva por la NIIF 18 **[INFERENCIA]**), 86 Resultado antes de impuesto, 88 Impuesto a las ganancias (881 corriente, 882 diferido, 883 diferencia de cambio), 89 Determinación del resultado (891 utilidad, 892 pérdida). El elemento sirve para la información que se reporta al INEI (catálogo 2026, introducción al elemento 8).

## Por naturaleza y por destino (elemento 9 y cuenta 79)

- Todo gasto se registra primero en el elemento 6 por su naturaleza (catálogo 2026, introducción del elemento 6).
- Para costear o presentar gastos por función, el saldo se traslada al elemento 9 con **cargo a la cuenta 9x y abono a la 791** "Cargas imputables a cuentas de costos y gastos". Los gastos cubiertos por provisiones pasan por la cuenta 78 (dinámica de la cuenta 79, 2026).
- El saldo acreedor de la 79 debe ser igual a la suma de los saldos deudores del elemento 9; se compensan al cierre (comentarios de la cuenta 79, 2026). Así el gasto no se duplica.
- Compras de consumo inmediato (cuenta 60 que no va a inventario): se trasladan por destino con la 791 (comentarios de la cuenta 60, 2026).
- Obras hechas por la propia empresa: se trasladan con la cuenta 72, no con la 79 (comentarios de la cuenta 79, 2026).

| | PCGE 2019 | PCGE 2026 |
|---|---|---|
| Elemento 9 | Contabilidad analítica de explotación: costos de producción y gastos por función; elemento 9 "Contabilidad analítica de explotación: costos de producción y gastos por función"; las cuentas 90-99 las define cada empresa (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`) | **Gastos por categoría (NIIF 18):** 91 Gastos de operación, 92 Gastos de inversión, 93 Gastos de financiamiento (catálogo 2026, elemento 9) |

**Cuándo se usa el destino:**

- Empresas que presentan el estado de resultados por función (costo de ventas, gastos de administración, gastos de ventas). Es el formato habitual de los estados financieros en el Perú. **[INFERENCIA]**
- Empresas industriales o de servicios que costean la producción (el Reglamento LIR, art. 35 e), exige un Registro de Costos por elementos: materiales directos, mano de obra directa y gastos indirectos; ver [[PE-ACC-001]]).
- Una empresa pequeña que solo presenta por naturaleza puede no usar el elemento 9. El ERP debe permitir activar el destino por empresa. **[INFERENCIA]**

Diseño: cada cuenta de gasto del elemento 6 lleva una **regla de destino** (cuenta 9x, centro de costo o porcentaje de reparto). El ERP genera el asiento 9x/791 en línea o al cierre de mes.

## Fórmulas y parámetros (con vigencia)

| Parámetro | Valor | Vigencia | Fuente |
|---|---|---|---|
| Catálogo vigente | PCGE 2019 | hasta 31-12-2027 | Res. 002-2026-EF/30, 2.ª DCF y Única DCD |
| Catálogo vigente | PCGE 2026 | desde 1-1-2028 (opción de adopción anticipada) | ídem |
| Tasa general del IGV | 18 % (16 % IGV + 2 % IPM) | vigente | **[NV en esta ficha]**: no se releyó el art. 17 LIGV; tasas MYPE en [[PE-TAX-011]] |
| Tipo de cambio de la operación | El de la fecha de la operación | vigente | LIR art. 61 a); detalle en [[PE-TRE-001]] |
| Nacimiento del IGV en anticipos de bienes muebles | Al cobro del anticipo, por el monto percibido. No nace por arras de retractación, depósito o garantía (ni arras confirmatorias) que en conjunto no superen el **3 %** del valor total de venta; si lo superan, nace por el total entregado. En servicios nace al percibir el ingreso | desde 29-8-2012 (D.S. 161-2012-EF) | Reglamento LIGV, art. 3 num. 3 (sources/texto/rligv-cap2.txt) |

## Asientos tipo del ERP (montos en S/, datos sintéticos)

Códigos PCGE 2026 tomados del catálogo (sources/texto/pcge-2026-catalogo.txt). Los códigos PCGE 2019 están contrastados con el PCGE 2019 oficial, `sources/texto/pcge-2019.txt`. **Errata del PDF 2019:** bajo la 7012 "Mercaderías – venta local" repite las subdivisionarias 70111/70112 de la 7011; lo coherente es 70121/70122, que es lo que usan Odoo y el PCGE 2026.

### A1. Venta de mercadería con IGV

Valor de venta 10 000; IGV 18 % = 1 800; total 11 800. Costo de la mercadería 6 000.

| Cuenta 2026 | Debe | Haber |
|---|---:|---:|
| 1212 Facturas por cobrar emitidas en cartera | 11 800,00 | |
| 40111 IGV – Cuenta propia | | 1 800,00 |
| 70121 Mercaderías – venta local – terceros | | 10 000,00 |
| 69121 Costo de ventas – mercaderías venta local – terceros | 6 000,00 | |
| 20111 Mercaderías – costo | | 6 000,00 |
| **Totales** | **17 800,00** | **17 800,00** |

### A2. Compra de mercadería con IGV y su destino (60 → 20 vía 61)

Valor 8 000; IGV 1 440; total 9 440.

| Cuenta 2026 | Debe | Haber |
|---|---:|---:|
| 6011 Compras – mercaderías | 8 000,00 | |
| 40111 IGV – Cuenta propia (crédito fiscal) | 1 440,00 | |
| 4212 Facturas por pagar – emitidas | | 9 440,00 |
| 20111 Mercaderías – costo | 8 000,00 | |
| 6111 Variación de inventarios – mercaderías | | 8 000,00 |
| **Totales** | **17 440,00** | **17 440,00** |

- El traslado 20/61 se hace "de manera simultánea" a la compra (comentarios de la cuenta 60, 2026).
- Al cierre, el saldo de la 691 se transfiere a la 611 y los de la 692-694 a la 71 (comentarios de la cuenta 69, 2026). Así la 61 neta muestra el consumo para el estado por naturaleza.
- El catálogo 2026 tiene **1673 IGV por acreditar en compras**, que se traslada a la 4011 cuando se compensa (comentarios de la cuenta 16, 2026). Sirve para el IGV aún no utilizable: comprobante no anotado en el RCE o crédito sujeto a prorrata. **[INFERENCIA]** El PCGE 2019 ya la tenía (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`).
- Compras en tránsito o importaciones: 6011 contra la 28 Inventarios por recibir y luego 28 → 20 (dinámica de la 28, no releída a detalle). **[NV]**

### A3. Compra de servicio con IGV y detracción (comprador)

Mantenimiento de equipos: valor 5 000; IGV 900; total 5 900. Detracción con el porcentaje del Anexo 3 de la RS 183-2004/SUNAT para el servicio (en el caso, **12 %** **[NV en esta ficha]**): 5 900 × 12 % = 708,00. El depósito "se podrá efectuar sin incluir decimales", redondeando por el primer decimal (RS 183-2004, 5.ª disposición final, incorporada por la RS 178-2005). Es opcional, no obligatorio.

| Asiento | Cuenta 2026 | Debe | Haber |
|---|---|---:|---:|
| Provisión | 6343 Mantenimiento y reparaciones – PPE | 5 000,00 | |
| | 40111 IGV – Cuenta propia | 900,00 | |
| | 4212 Facturas por pagar – emitidas | | 5 900,00 |
| Destino | 91xx Gastos de operación (2026) / 9x (2019) | 5 000,00 | |
| | 791 Cargas imputables a cuentas de costos y gastos | | 5 000,00 |
| Depósito de la detracción en la cuenta del proveedor en el Banco de la Nación | 4212 | 708,00 | |
| | 1041 Cuentas corrientes operativas | | 708,00 |
| Pago del saldo | 4212 | 5 192,00 | |
| | 1041 | | 5 192,00 |
| **Totales** | | **16 800,00** | **16 800,00** |

Comprobación: 708 + 5 192 = 5 900. El crédito fiscal del IGV depende de la constancia de depósito; ver [[PE-TRE-002]].

**Lado del proveedor:** cuando el comprador deposita, el proveedor registra el ingreso en su cuenta de detracciones: D **1042 Cuentas corrientes para fines específicos** 708 / C 1212 708. El catálogo 2026 menciona expresamente las "cuentas específicas para el pago de detracciones" en la subcuenta 104 (sources/texto/pcge-2026-catalogo.txt, cuenta 10). El PCGE 2019 también tenía la 1042 "Cuentas corrientes para fines específicos" (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`): usar la 1042 en ambos planes.

### A4. Planilla mensual

Trabajador A en AFP con comisión sobre saldo: aporte 10 % = 500,00; prima 1,37 % = 68,50; retención de quinta (dato sintético) 200,00. Trabajador B en ONP: 13 % = 650,00. Remuneración de cada uno: 5 000. EsSalud 9 % del total: 900,00. Tasas según [[PE-LAB-003]].

| Cuenta 2026 | Cuenta 2019 (práctica) | Debe | Haber |
|---|---|---:|---:|
| 6211 Sueldos y salarios | 6211 | 10 000,00 | |
| 40173 Renta de quinta categoría | 40173 | | 200,00 |
| 4032 ONP | 4032 | | 650,00 |
| 417 Administradoras de fondos de pensiones | 417 | | 568,50 |
| 4111 Sueldos y salarios por pagar | 4111 | | 8 581,50 |
| 6271 Régimen de prestaciones de salud | 6271 | 900,00 | |
| 4031 ESSALUD | 4031 | | 900,00 |
| **Totales** | | **10 900,00** | **10 900,00** |

Comprobación: 10 000 − 200 − 650 − 568,50 = 8 581,50.

- **AFP en la 417 en ambos planes:** el catálogo 2026 dice que los pasivos con las AFP se reconocen en la 41 y los de las EPS en cuentas por pagar comerciales (comentarios de la cuenta 40, 2026). El PCGE 2019 ya usaba la 417 y su cuenta 40 no tiene subcuenta 407 (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`, catálogo). La **407 "Administradoras de fondos de pensiones" era del PCGE 2010**: aparece solo en la columna 2010 del Anexo III "Cuadro comparativo PCGE 2010 - 2019". Si un cliente todavía usa la 407, viene de un plan anterior a 2019.
- CTS: 6291 / 4151. Gratificaciones: 6214 / 4114. Vacaciones: 6215 / 4115 (códigos 2026).
- Destino: 9x / 791 por el total de las cuentas 62 según el centro de costo del trabajador.

### A5. Depreciación mensual

Laptop de [[PE-AF-001]]: 4 800 × 25 % / 12 = 100,00 al mes.

| Cuenta 2026 | Debe | Haber |
|---|---:|---:|
| 68316 Depreciación PPE costo – equipos diversos | 100,00 | |
| 39516 Depreciación acumulada PPE costo – equipos diversos | | 100,00 |
| 91xx Gastos de operación | 100,00 | |
| 791 Cargas imputables | | 100,00 |
| **Totales** | **200,00** | **200,00** |

En el PCGE 2019 los códigos son **68415** Depreciación de PPE – costo – equipos diversos / **39527** Depreciación acumulada – costo – equipos diversos (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`). La 6814 era del PCGE 2010 y la 3953 de 2019 es la depreciación de la **revaluación**, no del costo. El catálogo 2026 no tiene una subdivisionaria propia para equipos de procesamiento de datos; van en "equipos diversos" o en una sub-subdivisionaria de la empresa. La diferencia entre la depreciación contable y la tributaria va al libro tributario de [[PE-AF-001]] y a la DJ anual ([[PE-ACC-003]]).

### A6. Diferencia de cambio

Ver los cálculos en [[PE-TRE-001]]. Cuentas:

| | PCGE 2019 (oficial) | PCGE 2026 |
|---|---|---|
| Pérdida | 676 Diferencia de cambio | **658** (6581 operación, 6582 inversión), en la cuenta 65 · **676** (6761 activos monetarios, 6762 pasivos monetarios), en la cuenta 67 |
| Ganancia | 776 Diferencia de cambio | **758** (7581 operación, 7582 inversión) · **776** (7761 activos monetarios, 7762 pasivos monetarios) |

El PCGE 2026 define la 658 como diferencias de cambio "de la categoría de operación y la categoría de inversión, de acuerdo con la NIIF 18". La 676 queda para las demás. **[INFERENCIA]** La 676/776 queda para la categoría de financiamiento: préstamos y obligaciones financieras en moneda extranjera. Así, en 2026 una cuenta por cobrar comercial en dólares llevaría su diferencia a la 658/758, y no a la 676/776 como en 2019. **Confirmar con el especialista.**

**Ojo con la 658:** en el PCGE 2019 la 658 era "Gestión medioambiental" (PCGE 2019 oficial, `sources/texto/pcge-2019.txt`); en 2026 es "Diferencia de cambio". Un saldo 2019 en la 658 **no** se traslada a la 658 de 2026. La tabla de equivalencias se arma por significado, nunca por código igual.

### A7. Cobranza y pago

| Asiento | Cuenta | Debe | Haber |
|---|---|---:|---:|
| Cobranza de A1 | 1041 Cuentas corrientes operativas | 11 800,00 | |
| | 1212 | | 11 800,00 |
| Pago de A2 | 4212 | 9 440,00 | |
| | 1041 | | 9 440,00 |
| **Totales** | | **21 240,00** | **21 240,00** |

Si el cliente es agente de retención o el proveedor aplica percepción, se agregan las líneas 40114 y 40113; ver [[PE-TAX-012]].

### A8. Anticipo de cliente (venta de bienes)

Anticipo cobrado: valor 2 000 + IGV 360 = 2 360. Nace el IGV por el monto percibido (Reglamento LIGV, art. 3 num. 3). Venta final de 10 000, con el anticipo deducido en la factura final.

| Asiento | Cuenta 2026 | Debe | Haber |
|---|---|---:|---:|
| Cobro del anticipo | 1041 | 2 360,00 | |
| | 40111 IGV | | 360,00 |
| | 122 Anticipos recibidos (naturaleza acreedora) | | 2 000,00 |
| Factura final | 1212 | 9 440,00 | |
| | 122 Anticipos recibidos | 2 000,00 | |
| | 40111 IGV (8 000 × 18 %) | | 1 440,00 |
| | 70121 Ventas de mercaderías | | 10 000,00 |
| **Totales** | | **13 800,00** | **13 800,00** |

- IGV total de la operación: 360 + 1 440 = 1 800 = 10 000 × 18 %. Es correcto.
- La 122 "es de naturaleza acreedora" aunque esté en la cuenta 12 (catálogo 2026, cuenta 12). Para presentar, el ERP reclasifica su saldo al pasivo. **[INFERENCIA]**
- Anticipos a proveedores: 422 Anticipos otorgados (2026). Si el anticipo es por inventarios ya pactados, véanse los comentarios de la cuenta 42 del catálogo 2026.

## Transición PCGE 2019 → PCGE 2026

Qué cambia, según el propio catálogo 2026 (Introducción y cuadro de cuentas):

1. Alineación con las NIIF y la NIIF para las PYMES publicadas por el IASB hasta el 31-12-2025, incluida la **NIIF 18**, vigente desde el 1-1-2027.
2. Nuevas cuentas para **activos del contrato y costos de contratos con clientes** (NIIF 15): cuenta 15, subcuentas 151-153.
3. **Clasificación de activos financieros según la NIIF 9:** 111 costo amortizado; 112 valor razonable con cambios en resultados; 113 valor razonable con cambios en el ORI.
4. **Criptoactivos:** subcuenta 348; también en la cuenta 20 si son para comercializar.
5. Elemento 9 rehecho como **gastos por categoría** (91 operación, 92 inversión, 93 financiamiento). En el elemento 8, la **85 cambia de significado**: en 2019 era "Resultado antes del impuesto a las ganancias"; en 2026 es "Resultado antes de impuesto a las ganancias y financiamiento", y el resultado antes de impuesto pasa a la **86** (nueva). La 84 pasa de "Resultado de explotación" a "Resultado de operación".
6. Diferencia de cambio, intereses, descuentos y resultados de entidades relacionadas reclasificados por categoría de la NIIF 18 (658/758, 657/757, 706, 7596, entre otros).
7. Se eliminaron subcuentas de poco uso; la empresa puede abrir divisionarias propias.
8. Códigos que se mantienen pero cambian de significado: **658** (2019 gestión medioambiental → 2026 diferencia de cambio) y **85** (2019 resultado antes de impuesto → 2026 resultado antes de impuesto y financiamiento). Las AFP siguen en la 417 en ambos planes. Hay que revisar cuenta por cuenta antes de mapear por código.

**Tabla oficial de equivalencias: no existe.** Hay un precedente: el PCGE 2019 sí traía un **Anexo III "Cuadro comparativo PCGE 2010 - 2019"** con las dos columnas. El catálogo 2026 solo trae el Anexo I (términos) y el Anexo II (normas vigentes). El catálogo 2026 (203 págs.) y la resolución no traen una tabla de correspondencias 2019 → 2026. Se buscó "equivalencia" en todo el texto y no aparece en ese sentido. El ERP debe construir la suya: entregable `reference-data/pcge/equivalencias-2019-2026-borrador.md` (versión final sin "-borrador" cuando la firme el contador), con un mapeo por cuenta (1:1, 1:N con regla, N:1) y revisión de un contador.

**Borrador propio (8-12-2026):** `reference-data/pcge/equivalencias-2019-2026-borrador.md`, armado comparando los dos catálogos oficiales código a código (diff completo en `reference-data/pcge/diff-catalogos-2019-2026.tsv`). Pendiente de revisión contable.

**Fuentes no oficiales (búsqueda del 8-12-2026).** Ninguna trae una tabla completa:

- Mente Corporativa (CPC Gonzalo Tarrillo, 6-9-2026), la más detallada; solo cuentas que cambian, sin tabla: https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/
- Tawa/MISHA (22 y 23-10-2026): parcial y con errores (pone los pasivos por arrendamiento en la 46 "desde la 48"; en 2019 estaban en la 487). No usar como fuente.
- Siscont.info: todavía muestra el elemento 0, que el PCGE 2026 eliminó. No usar.
- Dataset `https://github.com/mat-l-dev/pcge-peru` (JSON de los dos catálogos): sirve para generar el diff código a código; el mapeo sigue siendo manual.
- Odoo `l10n_pe` y OCA `l10n-peru` no tienen el PCGE 2026; ningún ERP local publica herramienta de migración.

**Otros cambios confirmados con los PDF oficiales** (`pcge-2019.txt`, `pcge-2026-catalogo.txt`): la **778** pasa de "participación en resultados de entidades relacionadas" a "intereses por préstamos medidos bajo tasa efectiva"; desaparece la **394** (depreciación acumulada, arrendamiento operativo); son nuevas la **151** (activos del contrato), la **348** (criptoactivos), la **462** (pasivos por arrendamiento por derecho de uso), la **883** (diferencia de cambio del impuesto a las ganancias) y la **6761** (activos monetarios). Mapeos como 675 → 706, 775 → 605 o 731 → 606 son deducciones por nombre **[INFERENCIA]**: validarlos con el contador.

Diseño de la migración:

- Plan de cuentas versionado: `plan_cuentas(version, codigo, nombre, nivel, naturaleza, vigente_desde, vigente_hasta)`.
- La empresa elige la fecha de adopción: 1-1-2028 obligatoria, o un ejercicio anterior. Por defecto, al inicio de un ejercicio, para no mezclar catálogos en el mismo año. **[INFERENCIA]**
- Asiento de apertura por reclasificación de saldos con la tabla de equivalencias. Comparativos del ejercicio anterior reexpresados en la nueva estructura solo para presentación.
- Libros electrónicos (PLE): el código de plan de cuentas se informa con la tabla 17 del PLE (catálogo SUNAT). La existencia de un código "PCGE 2026" en esa tabla no está verificada. **[NV]**

## Entidades y estados

- `plan_cuentas` (versión, código, naturaleza deudora o acreedora, nivel, admite movimiento, requiere tercero, requiere documento, requiere centro de costo, moneda).
- `regla_destino` (cuenta 6x → cuenta 9x o centro de costo, porcentaje, vigencia).
- `plantilla_asiento` por tipo de operación (venta, compra, compra con detracción, anticipo, planilla, depreciación, diferencia de cambio, cobranza, pago).
- Estado del asiento: borrador → contabilizado → (anulado por asiento inverso; no se borra).

## Integraciones (mecanismo)

- Ventas y compras: desde el comprobante del RVIE y del RCE en el SIRE ([[PE-ACC-001]]).
- Planillas: desde el cálculo de la planilla y la PLAME ([[PE-LAB-002]]).
- Tesorería: detracciones ([[PE-TRE-002]]) y tipo de cambio ([[PE-TRE-001]]).

## Casos de prueba (datos sintéticos)

1. A1 a A8: cada asiento cuadra (totales arriba) y el IGV de A8 suma 1 800.
2. Empresa con destino activado: después del cierre, saldo de la 79 = suma de los saldos del elemento 9 (por ejemplo, A3 + A5 = 5 100 en la 791 y 5 100 en la 91).
3. Empresa con PCGE 2019 en 2027 → al abrir 2028 el ERP exige la versión 2026 y la tabla de equivalencias aprobada.
4. Empresa que adopta en 2027 → se permite (2.ª DCF) y queda registrada como adopción anticipada.
5. Migración de un saldo de la 658 del PCGE 2019 (gestión medioambiental) → el mapeo automático por código se rechaza; la tabla de equivalencias debe asignarle una cuenta 2026 de igual significado.

## Preguntas abiertas para el especialista

- En el PCGE 2026, ¿qué diferencias de cambio van a la 658/758 y cuáles a la 676/776?
- ¿El CNC publicará un cuadro comparativo 2019 → 2026 como el Anexo III del PCGE 2019? Al 8-12-2026 no hay ninguno, ni oficial ni de colegios de contadores.
- Código del PCGE 2026 en la tabla 17 del PLE: la tabla solo tiene 01 PCGE, sin versión (ver [[PE-ACC-005]]). ¿SUNAT creará un código nuevo?
