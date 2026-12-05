---
id: PE-TAX-003
titulo: Liquidación mensual del IGV y del pago a cuenta de renta (Formulario 621), crédito fiscal, prorrata y cronograma
dominio: tributacion
modulos: [contabilidad, compras, ventas, tesoreria, configuracion]
normas:
  - TUO LIGV (D.S. 055-99-EF), arts. 11, 12, 18, 19, 23, 25, 29, 30 y 31
  - Reglamento LIGV (D.S. 029-94-EF), art. 6 num. 6 (prorrata; texto D.S. 130-2005-EF) y art. 7 num. 1
  - Ley 29215, art. 2 (oportunidad de anotación) — texto original no leído; nuevo texto en el D. Leg. 1669
  - D. Leg. 1669 (publicado el 28-9-2024), arts. 4 y 5 (arts. 19 y 37 LIGV; art. 2 Ley 29215), vigencia condicionada
  - TUO Ley 28194 (bancarización), arts. 4 y 8 — no leídos en esta sesión; datos de la orientación SUNAT
  - RS 281-2022/SUNAT, arts. 1 a 7 y anexos I y II (cronograma de 2023 en adelante)
vigente_desde: 2023-01-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/tributario/ligv-cap4.htm, ligv-cap5.pdf, ligv-cap6.pdf, ligv-cap7.htm, ligv-cap8.pdf → sources/texto/ligv-cap*.txt
  - sources/oficial/tributario/rligv-cap5.pdf, rligv-cap6.htm → sources/texto/rligv-cap5.txt, rligv-cap6.txt
  - sources/oficial/tributario/dleg-1669.pdf → sources/texto/dleg-1669.txt
  - sources/oficial/tributario/rs-281-2022.pdf, rs-281-2022-anexo1.pdf, rs-281-2022-anexo2.pdf → sources/texto/
  - sources/oficial/tributario/cronograma-mensual-2026.htm → sources/texto/cronograma-mensual-2026.txt
  - sources/oficial/tributario/gobpe-8006-fv621.htm → sources/texto/gobpe-8006-fv621.txt
---

## Definición funcional

Cada mes la empresa determina el IGV (débito menos crédito fiscal, menos retenciones y percepciones) y el pago mensual de renta según su régimen ([[PE-TAX-010]]), y declara ambos en el **Formulario Virtual 621**. El ERP prepara los importes desde el RVIE y el RCE ([[PE-ACC-001]], [[PE-ACC-004]]), muestra la conciliación y genera los asientos de liquidación.

## Ámbito y condiciones

- Sujetos del IGV en RER, RMT y Régimen General. El NRUS no usa el 621.
- Periodo: mes calendario. Declaración y pago **dentro del mes siguiente**, según el cronograma (LIGV art. 30; RS 281-2022).
- Se declaran operaciones gravadas y exoneradas, el crédito fiscal y, en su caso, el impuesto retenido o percibido (LIGV art. 29).

## Fórmulas y parámetros (con vigencia)

### 1. Débito fiscal (impuesto bruto)

```
impuesto_bruto_operacion = base_imponible × tasa          -- LIGV art. 12
impuesto_bruto_mes = Σ impuesto_bruto_operacion del periodo
                     ± ajustes por notas de crédito y débito del mes   -- Reglamento art. 7 num. 1
```

- Tasa general 18 % (16 % IGV + 2 % IPM). **[NV]** Artículo 17 de la LIGV y Ley del IPM no releídos en esta sesión. Tasa especial MYPE de restaurantes y hoteles: [[PE-TAX-011]].
- Los ajustes por descuentos, devoluciones y anulaciones van **en el mes en que se emite la nota**, no en el del comprobante original (Reglamento LIGV art. 7 num. 1).

### 2. Crédito fiscal

**Requisitos sustanciales** (LIGV art. 18): IGV consignado por separado en el comprobante (o pagado en la importación o en la utilización de servicios de no domiciliados); la adquisición es **gasto o costo** para el impuesto a la renta y se **destina a operaciones gravadas**.

**Requisitos formales** (LIGV art. 19):

- a) IGV discriminado en el comprobante, nota de débito o documento de SUNAT de la importación.
- b) Nombre y RUC del emisor sin confusión con los datos públicos de SUNAT, y emisor **habilitado** a la fecha de emisión.
- c) Comprobante **anotado** en el Registro de Compras. El incumplimiento parcial, tardío o defectuoso de deberes formales del registro **no hace perder** el crédito, que se ejerce en el periodo al que corresponde la adquisición (texto vigente según la copia SUNAT, Ley 29214).
- Comprobantes con defectos: no se pierde el crédito si el total (con IGV y percepción) se pagó con los **medios de pago** y requisitos del Reglamento (art. 19, penúltimos párrafos; Reglamento art. 6 num. 2.3).

**Oportunidad de anotación (dos regímenes que el ERP debe soportar):**

| Régimen | Regla | Estado |
|---|---|---|
| Ley 29215, art. 2 (texto anterior) | Anotación dentro de los **12 periodos** siguientes a la emisión; crédito en el periodo de anotación | Texto no leído en esta sesión; lo cita la investigación previa. **[NV]** |
| D. Leg. 1669, art. 5 (nuevo art. 2 de la Ley 29215) | **Electrónicos:** en el periodo del mes de emisión o del pago del impuesto. **No electrónicos:** hasta 2 meses siguientes. **Con detracción:** hasta 3 meses siguientes. Crédito en el periodo de la hoja donde se anotó. Comprobantes emitidos antes de su vigencia: regla vigente a su emisión (Única DCT) | Rige desde la vigencia de la RS que regule cómo confirmar, rectificar o complementar la propuesta SIRE (Única DCF). **[NV]** RS y fecha no identificadas |

Detracción y crédito: ver [[PE-TAX-001]] (depósito hasta el 5.º día hábil del mes de vencimiento, en la redacción del D. Leg. 1669).

**Bancarización:** operaciones desde **S/ 2 000 o US$ 500** deben pagarse con medios de pago; si no, no dan derecho a crédito fiscal ni a gasto o costo (orientación SUNAT "Monto de la operación"; umbral desde el 1-4-2022; la RS 000047-2026 lo repite). **[NV]** Arts. 4 y 8 del TUO de la Ley 28194 no releídos. Ficha propia pendiente: PE-TAX-014.

### 3. Prorrata (operaciones gravadas y no gravadas)

LIGV art. 23 y Reglamento art. 6 num. 6:

```
1. Clasificar cada compra: solo gravadas/exportación (crédito 100 %), solo no gravadas (0 %), comunes.
2. Para las comunes:
   p = Σ (gravadas + exportaciones) 12 meses / Σ (gravadas + no gravadas + exportaciones) 12 meses × 100
       -- 12 meses incluyendo el mes del crédito; porcentaje con 2 decimales
   credito_comunes = IGV_comunes × p
3. credito_mes = credito_exclusivas_gravadas + credito_comunes
```

- Solo aplica si en los 12 meses (incluido el actual) hubo **al menos una vez** operaciones gravadas y no gravadas. Con menos de 12 meses de actividad, se cuenta desde el inicio (Reglamento art. 6.2).
- No gravadas incluye exoneradas, inafectas, servicios gratuitos, venta de inmuebles cuya adquisición estuvo gravada, entre otras. No se consideran no gravadas: transferencias de bienes no muebles, las de ciertos incisos del art. 2, transferencia de créditos al factor, transferencias fiduciarias y bonificaciones sobre operaciones gravadas. Las importaciones y la utilización de servicios **no entran** al cálculo (Reglamento art. 6.2 i y ii).
- Las operaciones con IVAP se tratan como no gravadas (Ley 28211, art. 6, citado al pie del art. 23).
- **Cambio con el D. Leg. 1669** (cuando rija): SUNAT propone el RCE; la proporción de compras comunes sale de los 12 meses anteriores del RCE, la prorrata de los 12 meses del RVIE "computados desde el mes anterior", y si no hubo operaciones en los 12 meses, se usa el mes; sin operaciones anotadas, 100 % (nuevo art. 37 LIGV). **[INFERENCIA]** El ERP debe guardar la clasificación del destino por compra y poder recalcular con ambas reglas.

### 4. Impuesto resultante, saldo a favor, retenciones y percepciones

```
igv_resultante = impuesto_bruto_mes − credito_fiscal_mes − saldo_a_favor_anterior   -- LIGV arts. 11 y 25
si igv_resultante < 0: saldo_a_favor_siguiente = −igv_resultante; igv_resultante = 0
aplicable = min(igv_resultante, percepciones_mes + retenciones_mes + saldos_no_aplicados_anteriores)
igv_a_pagar = igv_resultante − aplicable                                              -- LIGV art. 31
saldo_no_aplicado = (percepciones + retenciones + saldos anteriores) − aplicable       -- se arrastra
```

- El saldo a favor del crédito fiscal se aplica en los meses siguientes "hasta agotarlo" (LIGV art. 25).
- Retenciones y percepciones no aplicadas: se arrastran; tras **3 periodos consecutivos** sin poder aplicarlas se puede pedir devolución; o compensación a pedido de parte (LIGV art. 31). Retenciones: solo las recibidas hasta el último día del periodo ([[PE-TAX-002]]). Percepciones: [[PE-TAX-012]].
- **[NV]** Orden de imputación dentro del 621 (casillas) no verificado contra el formulario.

### 5. Renta mensual

El 621 incluye el pago mensual de renta (RER 1,5 %; RMT 1 % o art. 85; General art. 85). Fórmulas en [[PE-TAX-010]]. **[NV]** Créditos contra el pago a cuenta (Reglamento LIR art. 55: saldo a favor de ejercicios anteriores, ITAN) no tratados aquí.

### 6. Redondeo

- IGV por comprobante: 2 decimales (lo fija el XML del CPE; ver [[PE-CPE-002]]).
- **[NV]** Declaración: SUNAT pide importes en soles sin decimales en el 621; no se encontró la norma. El ERP debe guardar el monto exacto y el redondeado, y llevar la diferencia a una cuenta de redondeo. **[INFERENCIA]**

### 7. IGV Justo (postergación MYPE)

Las MYPE con ventas anuales hasta 1 700 UIT pueden **postergar el pago del IGV tres meses** sin intereses ni multas (LIGV art. 30, texto Ley 30524, desde 1-1-2017). **[NV]** Requisitos del reglamento (número de decreto no verificado) no leídos.

## Declaración: Formulario 621

- Se presenta en SOL, "Mis declaraciones y pagos", como **Declara Fácil 621**: original, **sustitutoria** (hasta el vencimiento) o **rectificatoria** (después del vencimiento). SUNAT precarga parte de la información y se puede modificar lo que vino de los libros electrónicos (gob.pe, página 8006, actualizada el 18-2-2026).
- Con el SIRE, la propuesta de ventas y compras del periodo alimenta el 621 (emprender.sunat.gob.pe, citado por la búsqueda; no abierto: devuelve 403 a clientes automáticos). El RCE tiene un servicio de consulta del FV 0621 y otro de coeficiente de prorrata ([[PE-ACC-004]]).
- **Declaración simplificada:** según una página de orientación antigua, no la pueden usar quienes tuvieron retenciones o percepciones del IGV en el periodo. **[NV]** Vigencia de esa restricción en 2026.
- **Sin API:** el ERP genera un resumen por casilla para carga manual. **[NV]** Numeración de casillas vigente.

## Cronograma de vencimientos

- La **RS 281-2022/SUNAT** fija el cronograma **"para el año 2023 y siguientes"** (art. 1). No hay una RS nueva cada año: SUNAT publica cada año el calendario con fechas, calculado con la regla del Anexo I.
- **Regla del Anexo I** (declaración y pago, incluye retenciones, percepciones e ITF):

| Último dígito del RUC | 0 | 1 | 2 y 3 | 4 y 5 | 6 y 7 | 8 y 9 | Buenos contribuyentes y UESP |
|---|---|---|---|---|---|---|---|
| Día hábil del mes siguiente | 11.º | 12.º | 13.º | 14.º | 15.º | 16.º | 17.º |

- **Regla del Anexo II** (máximo atraso del RVIE y del RCE, sea SIRE, SLE-PLE o SLE-Portal): un día hábil antes, del **10.º al 16.º**.
- **Calendario 2026 publicado por SUNAT** (copia local `cronograma-mensual-2026.htm`): por ejemplo, el periodo noviembre 2026 vence el 17-dic (0), 18-dic (1), 21-dic (2 y 3), 22-dic (4 y 5), 23-dic (6 y 7), 24-dic (8 y 9) y 28-dic (buenos contribuyentes). El periodo diciembre 2026 vence entre el 18 y el 26 de enero de 2027.
- **Diseño:** guardar el calendario oficial publicado como tabla por año y, solo como respaldo, calcularlo con la regla y un **calendario de feriados**. Comprobación: julio 2026 tiene el 23-jul como no hábil en la tabla de SUNAT (buenos contribuyentes: 24-jul = 17.º día hábil). **[INFERENCIA]** Los días no laborables del sector público declarados por decreto también podrían mover el conteo: preferir siempre la tabla publicada.
- Prórrogas por emergencia u otras causas se publican aparte (orientación SUNAT, "Prórroga de vencimientos de declaraciones y pagos mensuales 2026", que cita la RS 051-2019). **[NV]**

## Entidades y estados

- `LiquidacionMensual`: empresa, periodo, versión (original, sustitutoria, rectificatoria), débito, crédito (exclusivo, común, prorrata %), saldo a favor anterior y siguiente, retenciones y percepciones del mes y arrastre, IGV a pagar, renta (base, método, monto), fecha de vencimiento, número de orden SUNAT, estado (`borrador`, `cerrada`, `declarada`, `pagada`, `rectificada`).
- `CompraCreditoFiscal`: comprobante, destino (gravada, no gravada, común), periodo de anotación, periodo de crédito, motivo de diferimiento (detracción tardía, no anotado, bancarización), estado.
- `CalendarioVencimiento`: año, periodo, grupo de dígitos, fecha (origen: publicado o calculado).
- `Feriado`: fecha, tipo (feriado nacional, día no laborable), norma.

## Integraciones (mecanismo)

- RVIE/RCE en el SIRE: descargar propuesta, conciliar y aceptar o reemplazar ([[PE-ACC-004]]).
- Formulario 621: carga manual en SOL con el resumen del ERP; registrar número de orden y constancia.
- Pago: NPS, débito en cuenta o cuenta de detracciones ([[PE-TAX-001]]).

## Impacto contable (cuentas PCGE)

Códigos PCGE 2026 (sources/texto/pcge-2026-catalogo.txt), iguales en 2019. Los asientos de compra y venta están en [[PE-ACC-002]]; aquí solo la liquidación.

| Operación | Debe | Haber |
|---|---|---|
| Aplicar retenciones recibidas | 40111 IGV – Cuenta propia | 40114 IGV – Régimen de retenciones |
| Aplicar percepciones sufridas | 40111 | 40113 IGV – Régimen de percepciones |
| Pago del IGV a SUNAT | 40111 | 1041 Cuentas corrientes operativas (o 1042 si se paga con la cuenta de detracciones) |
| Crédito fiscal diferido (no anotado o detracción tardía) | 1673 IGV por acreditar en compras | 4212 |
| Pase al periodo en que procede | 40111 | 1673 |
| Compras de uso común (antes de la prorrata) | 40117 IGV – Destinado a operaciones comunes | 4212 |
| Prorrata: parte deducible | 40111 | 40117 |
| Prorrata: parte no deducible **[INFERENCIA]** | 6411 Impuesto general a las ventas y selectivo al consumo, o mayor costo del bien | 40117 |

El saldo deudor de 40111 al cierre del mes es el saldo a favor; el saldo acreedor es el IGV por pagar. Pago a cuenta de renta: [[PE-TAX-010]].

## Casos de prueba (datos sintéticos)

1. **Mes normal.** Ventas gravadas: base S/ 100 000, IGV S/ 18 000. Compras con crédito: base S/ 60 000, IGV S/ 10 800. Retenciones recibidas S/ 354; percepciones S/ 500. IGV resultante 18 000 − 10 800 = 7 200 → a pagar 7 200 − 354 − 500 = **S/ 6 346**.
2. **Saldo a favor.** Mes 1: débito S/ 5 000, crédito S/ 8 000 → saldo a favor **S/ 3 000**. Mes 2: débito S/ 9 000, crédito S/ 2 000 → 7 000 − 3 000 = **S/ 4 000** a pagar.
3. **Prorrata.** Últimos 12 meses (incluido el actual): gravadas + exportación S/ 800 000; total S/ 1 000 000 → **80,00 %**. IGV de compras comunes S/ 5 000 → crédito **S/ 4 000**; S/ 1 000 a costo o gasto.
4. **Sin prorrata.** La empresa no tuvo operaciones no gravadas en los 12 meses → el IGV de las compras comunes es crédito al 100 %.
5. **Retenciones mayores que el impuesto.** IGV resultante S/ 100; retenciones S/ 354 → paga **S/ 0** y arrastra **S/ 254**.
6. **Nota de crédito de otro mes.** Factura de octubre con IGV S/ 1 800; nota de crédito de noviembre por S/ 180 de IGV → el débito de **noviembre** baja en S/ 180; octubre no cambia.
7. **Anotación con el D. Leg. 1669 vigente.** Factura electrónica de enero de 2027 que el ERP intenta anotar en marzo de 2027 → fuera de plazo para crédito en marzo; con la regla anterior (12 periodos) sí procedía. El ERP decide según la norma vigente a la fecha de emisión.
8. **Vencimiento.** Periodo noviembre 2026, RUC terminado en 3 → **21-12-2026** (calendario SUNAT 2026; 13.º día hábil de diciembre, con 8 y 9 de diciembre feriados).
9. **Máximo atraso del RCE [INFERENCIA].** Mismo periodo y dígito → 12.º día hábil de diciembre = **18-12-2026** (cálculo con la regla del Anexo II; no hay tabla publicada en local).
10. **Bancarización.** Factura de S/ 2 360 pagada en efectivo → el ERP bloquea el crédito de S/ 360 y lo marca para revisión.

## Preguntas abiertas para el especialista

- ¿Rige ya el D. Leg. 1669 (anotación en el mes de emisión)? ¿Qué RS lo activó?
- Redondeo a enteros en el 621 y cuenta de la diferencia.
- Restricción vigente de la declaración simplificada con retenciones o percepciones.
- Tratamiento contable preferido del IGV no deducible por prorrata (6411 o costo).

## Fuentes

- [SUNAT, TUO LIGV, cap. VI (crédito fiscal)](https://www.sunat.gob.pe/legislacion/igv/ley/capitul6.pdf) y [cap. VIII (declaración y pago)](https://www.sunat.gob.pe/legislacion/igv/ley/capitul8.pdf)
- [SUNAT, Reglamento LIGV, cap. V (art. 6)](https://www.sunat.gob.pe/legislacion/igv/regla/cap5.pdf)
- [Congreso, D. Leg. 1669](https://leyes.congreso.gob.pe/Documentos/2021_2026/Decretos/Legislativos/2024/DL-1669.pdf)
- [SUNAT, RS 281-2022](https://www.sunat.gob.pe/legislacion/superin/2022/281-2022.pdf), [Anexo I](https://www.sunat.gob.pe/legislacion/superin/2022/anexo1-281-2022.pdf), [Anexo II](https://www.sunat.gob.pe/legislacion/superin/2022/anexo2-281-2022.pdf)
- [SUNAT, cronograma de obligaciones mensuales 2026](https://www.sunat.gob.pe/orientacion/cronogramas/2026/cObligacionMensual2026.html)
- [gob.pe, Formulario Virtual 621](https://www.gob.pe/8006-formulario-virtual-n-621-igv-renta-mensual)
- [SUNAT Orientación, monto de la operación (bancarización)](https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion)
