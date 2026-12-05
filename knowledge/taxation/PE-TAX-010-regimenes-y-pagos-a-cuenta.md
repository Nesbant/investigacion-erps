---
id: PE-TAX-010
titulo: Régimen tributario del contribuyente (NRUS, RER, RMT, General) con vigencia y fórmula del pago a cuenta mensual
dominio: tributacion
modulos: [configuracion, contabilidad, tesoreria, ventas]
normas:
  - TUO LIR (D.S. 179-2004-EF), art. 55 (tasa 29,5 %, texto D. Leg. 1261, vigente desde 1-1-2017)
  - TUO LIR, art. 85 (pagos a cuenta; texto según Ley 29999, vigente desde 14-3-2013)
  - TUO LIR, Capítulo XV, arts. 117 a 124-A (RER; texto D. Leg. 968 y modificatorias, D. Leg. 1269)
  - Reglamento LIR (D.S. 122-94-EF), art. 54 (texto D.S. 050-2013-EF)
  - D. Leg. 1269 (RMT), arts. 1, 3, 5, 6, 7, 8, 9 y 11 (vigente desde 1-1-2017)
  - D. Leg. 937 (Nuevo RUS), arts. 2, 3, 7, 8, 13 y 16 (texto SUNAT actualizado al 18-2-2022)
  - RS 000257-2025/SUNAT (plazo de atraso de libros ligado al PDT 0625)
  - D.S. 301-2025-EF (UIT 2026 = S/ 5 500)
vigente_desde: 2017-01-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/texto/lir-capvii.txt (art. 55)
  - sources/texto/lir-capxi.txt (art. 85)
  - sources/texto/lir-capxv.txt (RER)
  - sources/texto/rlir-cap11.txt (art. 54 del Reglamento)
  - sources/oficial/tributario/dleg-1269-sunat.pdf → sources/texto/dleg-1269.txt
  - sources/oficial/tributario/dleg-937-nrus.pdf → sources/texto/dleg-937-nrus.txt
  - sources/texto/rs-000257-2025.txt
---

## Definición funcional

El régimen tributario de rentas empresariales es un **atributo de la empresa con vigencia por periodo**. Decide cuatro cosas en el ERP:

1. La fórmula del pago mensual de renta (cuota fija, cuota cancelatoria o pago a cuenta).
2. Si hay declaración jurada anual con regularización.
3. Qué comprobantes puede emitir (el NRUS no emite facturas).
4. Qué libros debe llevar (escala detallada en [[PE-ACC-001]]).

El IGV no depende del régimen de renta, salvo en el NRUS, que lo paga dentro de su cuota (D. Leg. 937, art. 1, objeto del régimen **[NV: artículo no releído]**). La liquidación mensual del IGV está en [[PE-TAX-003]].

## Ámbito y condiciones

### Parámetros 2026 (UIT S/ 5 500, D.S. 301-2025-EF)

| Parámetro | Valor | Norma |
|---|---|---|
| Tope RMT | 1 700 UIT = S/ 9 350 000 de ingresos netos en el ejercicio | D. Leg. 1269, art. 1 |
| Corte del pago a cuenta RMT | 300 UIT = S/ 1 650 000 de ingresos netos del ejercicio | D. Leg. 1269, art. 6.1 |
| Primer tramo de tasa RMT | 15 UIT = S/ 82 500 de renta neta | D. Leg. 1269, art. 5 |
| Tope RER | S/ 525 000 de ingresos netos y S/ 525 000 de adquisiciones en el ejercicio (fijo en soles, no en UIT) | LIR, art. 118 a) (i) y (iii) |
| Activos fijos RER | S/ 126 000 (sin predios ni vehículos) | LIR, art. 118 a) (ii) |
| Personal RER | Hasta 10 personas por turno | LIR, art. 118 a) (iv) |
| Tope NRUS | S/ 96 000 de ingresos brutos y S/ 96 000 de adquisiciones al año; S/ 8 000 al mes | D. Leg. 937, art. 3.1 a) y d), art. 7.1 |
| Activos fijos NRUS | S/ 70 000 (sin predios ni vehículos) | D. Leg. 937, art. 3.1 c) |

Los montos en soles (RER, NRUS) **no se derivan de la UIT**. Los montos en UIT se recalculan cada año con la UIT del ejercicio.

### Comparativo de regímenes

| | NRUS | RER | RMT | Régimen General |
|---|---|---|---|---|
| Quién | Personas naturales y sucesiones indivisas con renta empresarial; oficios (art. 2.1). Las EIRL fueron excluidas desde 1-1-2017 (D. Leg. 1270) | Personas naturales, sociedades conyugales, sucesiones indivisas y personas jurídicas domiciliadas (LIR art. 117) | Contribuyentes del art. 14 LIR domiciliados con ingresos netos ≤ 1 700 UIT (art. 1) | Todos los demás |
| Pago mensual | Cuota fija: Cat. 1 S/ 20; Cat. 2 S/ 50; Categoría Especial S/ 0 (art. 8) | 1,5 % de ingresos netos mensuales, **cancelatorio** (LIR art. 120) | Pago a cuenta: 1 % hasta 300 UIT; luego art. 85 LIR (art. 6) | Pago a cuenta art. 85 LIR |
| Impuesto anual | No hay regularización | No hay regularización; DJ anual de inventario (LIR art. 124-A) | 10 % hasta 15 UIT de renta neta y 29,5 % sobre el exceso (art. 5) | 29,5 % de la renta neta (LIR art. 55) |
| IGV | Incluido en la cuota | Sí, régimen general del IGV (LIR art. 120, último párrafo) | Sí | Sí |
| Comprobantes | Boletas y tickets sin derecho a crédito; prohibido emitir facturas (art. 16.2) | Facturas y boletas | Todos | Todos |
| Libros | **[NV]** (no se releyó el artículo del D. Leg. 937) | Registro de Compras y Registro de Ventas (LIR art. 124) | Escala por ingresos (art. 11; ver [[PE-ACC-001]]) | LIR art. 65 (ver [[PE-ACC-001]]) |

### Exclusiones principales

- **NRUS** (D. Leg. 937, art. 3.1): superar los topes de ingresos o adquisiciones, tener más de una unidad de explotación o activos fijos sobre S/ 70 000. La Categoría Especial (S/ 60 000 anuales, cuota S/ 0) es solo para venta de frutas y hortalizas en mercados o cultivo con venta en estado natural (art. 7.2).
- **RER** (LIR art. 118 b): contratos de construcción; transporte de carga con vehículos de 2 TM o más y transporte terrestre de pasajeros; espectáculos; notarios, comisionistas, agentes de aduana, intermediarios de seguros; casinos; agencias de viaje y publicidad; combustibles; venta de inmuebles; depósitos aduaneros; actividades CIIU de médicos, veterinarios, jurídicas, contabilidad, arquitectura e ingeniería, informática y asesoría empresarial.
- **RMT** (D. Leg. 1269, art. 3 y 3.ª DCF): vinculación por capital con ingresos conjuntos sobre 1 700 UIT; sucursales de empresas del exterior; ingresos netos del ejercicio anterior sobre 1 700 UIT; beneficiarios de las leyes de Amazonía, agraria (Ley 27360), zonas altoandinas y ZOFRATACNA.

## Fórmulas y parámetros (con vigencia)

### Régimen General — pago a cuenta mensual (LIR art. 85; Reglamento art. 54)

```
coef = impuesto_calculado(ejercicio anterior) / ingresos_netos(ejercicio anterior)   -- 4 decimales
       (enero y febrero: ejercicio precedente al anterior)
cuota_a = ingresos_netos_mes × coef
cuota_b = ingresos_netos_mes × 1,5 %
pago_a_cuenta = max(cuota_a, cuota_b)
si no hay impuesto calculado en el ejercicio de referencia → pago_a_cuenta = cuota_b
```

- El coeficiente "se redondea considerando cuatro (4) decimales" (Reglamento art. 54 b) 1 y 2). **[INFERENCIA]** Redondeo aritmético al cuarto decimal.
- Ingresos netos: ingresos gravables de tercera categoría **devengados en el mes**, menos devoluciones, bonificaciones y descuentos (LIR art. 85, penúltimo párrafo; Reglamento art. 54 a) 3, que además excluye el saldo REI).
- Impuesto calculado: tasa del art. 55 aplicada a la renta neta (LIR art. 85).
- Rentas sujetas a retención del art. 73-B no generan pago a cuenta (LIR art. 85, último párrafo).
- Sectores con porcentajes especiales (agrario Ley 31110, acuicultura Ley 31666): el texto de la LIR solo los remite. **[NV]** Fuera de alcance de esta ficha.

### Suspensión y modificación (LIR art. 85, acápites i a iii; Reglamento art. 54 c a e)

| Opción | Quién | Desde | Base | Regla |
|---|---|---|---|---|
| i) Suspender | Quien paga con 1,5 % | Pago de feb, mar, abr o may | EGP al 31-ene, 28/29-feb, 31-mar o 30-abr | Solicitud con registros de inventario de 4 ejercicios; ratio costo de ventas / ventas ≥ 95 % (promedio 4 ejercicios); coeficiente del EGP ≤ Tabla II; coeficientes de los 2 últimos ejercicios ≤ Tabla II; pagos a cuenta previos ≥ IR anual de los 2 últimos ejercicios |
| ii) Modificar | Quien paga con 1,5 % | Pago de mayo | EGP al 30-abr | Coeficiente del EGP; si es menor que el del ejercicio anterior, se usa este último. Sin impuesto calculado: suspende, salvo que haya impuesto en el ejercicio anterior |
| iii) Modificar o suspender | Todos | Pago de agosto | EGP al 31-jul | Coeficiente del EGP; sin impuesto calculado, suspende |

Tabla II (límite del coeficiente para la suspensión): febrero 0,0013; marzo 0,0025; abril 0,0038; mayo 0,0050 (LIR art. 85).

Reglas para el ERP:

- La suspensión **no exime de declarar** cada mes (Reglamento art. 54 c) 1.6).
- Quien suspendió o modificó debe presentar el EGP al 31-jul. Si no lo presenta, vuelve a la regla general hasta presentarlo (LIR art. 85).
- Para i) y ii) no debe haber deuda pendiente por los pagos a cuenta de enero a abril (LIR art. 85).
- Pérdidas arrastrables: en el EGP se deducen 1/12 a 4/12 (o 7/12 al 31-jul) de las pérdidas, con tope del 50 % en el sistema b) (Reglamento art. 54 c) 1.4 y 2.1).
- El EGP se presenta con el **PDT 0625** (RS 140-2013 y 140-2017, citadas en la RS 000257-2025). La RS 000257-2025 fija un plazo de atraso de los libros Diario, Mayor e Inventarios y Balances ligado a esa presentación: el ERP debe tener esos libros cerrados al 30-abr o 31-jul antes de generar el EGP. **[NV]** Plazo exacto en días: no extraído del anexo.

### RMT (D. Leg. 1269, art. 6)

```
si ingresos_netos_acumulados_del_ejercicio(hasta el mes) ≤ 300 UIT:
    pago_a_cuenta = ingresos_netos_mes × 1 %
si no (desde el mes en que supera, inclusive):
    pago_a_cuenta = fórmula del Régimen General (art. 85 LIR)
```

- **[INFERENCIA]** "Ingresos netos anuales del ejercicio" se evalúa como acumulado del ejercicio hasta el mes, porque el art. 6.2 dice "en cualquier mes del ejercicio gravable superen el límite".
- Desde el mes en que supera el límite se aplica el art. 85 (D. Leg. 1269, art. 9.2). Los pagos anteriores siguen siendo pagos a cuenta.
- Tramo de 1 %: puede suspenderse según el reglamento (D.S. 403-2016-EF). **[NV]** No se pudo bajar el reglamento: mef.gob.pe devolvió una página anti-bot (descarga manual pendiente).
- Tramo art. 85: puede suspender o modificar como el Régimen General (art. 6.2, 2.º párrafo).
- Impuesto anual: `min(renta_neta, 15 UIT) × 10 % + max(renta_neta − 15 UIT, 0) × 29,5 %` (art. 5, escala progresiva acumulativa).

### RER (LIR arts. 120 y 122)

`cuota = ingresos_netos_mes × 1,5 %`, con carácter cancelatorio. Si en un mes incurre en un supuesto del art. 118, desde **ese mes** pasa al RMT o al Régimen General; las cuotas anteriores siguen siendo cancelatorias (art. 122).

### NRUS (D. Leg. 937, arts. 7 y 8)

Categoría por el mayor de ingresos o adquisiciones del mes: hasta S/ 5 000 → Cat. 1 (S/ 20); hasta S/ 8 000 → Cat. 2 (S/ 50). Sin categoría comunicada, se considera Cat. 2 (art. 7.3).

## Cambio de régimen y vigencia

| Desde → hacia | Cuándo | Norma |
|---|---|---|
| Inicio de actividades → RMT | Solo con la declaración del mes de inicio, presentada a tiempo | D. Leg. 1269, art. 7 |
| Inicio → RER | Solo con la declaración y pago del mes de inicio, a tiempo | LIR art. 119 a) |
| General → RMT | Con la declaración de **enero** del ejercicio siguiente a aquel en que no incurrió en exclusiones | D. Leg. 1269, art. 8.1 |
| RMT → General | En cualquier mes (voluntario); obligatorio si supera 1 700 UIT o incurre en art. 3 a) o b), y entonces **por todo el ejercicio** | D. Leg. 1269, arts. 8.1 y 9.1 |
| RER → RMT o General | En cualquier mes, con la declaración que corresponda | LIR art. 121 |
| General o RMT → RER | Solo en **enero**; aplica saldos a favor del art. 88 c) y **pierde el arrastre de pérdidas** | LIR art. 121 |
| NRUS → RER, RMT o General | En cualquier mes; las cuotas pagadas son cancelatorias | D. Leg. 937, art. 13.1 |
| General, RMT o RER → NRUS | Solo con la cuota de **enero** del ejercicio siguiente; **pierde saldo a favor del IGV y pérdidas** | D. Leg. 937, art. 13.2 |
| NRUS que emite factura | Inclusión en RMT o General desde el mes del primer comprobante no autorizado | D. Leg. 937, art. 16.2 |

**Consecuencia de diseño:** el ERP guarda `regimen_tributario(empresa, desde_periodo, hasta_periodo, motivo)` y nunca sobrescribe. Un paso RMT → General por superar 1 700 UIT se registra con efecto en el mes del exceso para los pagos a cuenta, pero el impuesto anual se recalcula con el Régimen General para **todo** el ejercicio (D. Leg. 1269, art. 9.1).

## Entidades y estados

- `RegimenTributario`: empresa, régimen (NRUS/RER/RMT/RG), categoría NRUS, desde, hasta, origen (acogimiento, cambio voluntario, cambio obligatorio, inclusión de oficio).
- `ParametroAnual`: año, UIT, topes en UIT, topes en soles (con norma y vigencia).
- `CoeficientePagoCuenta`: empresa, ejercicio, tipo (anual, EGP abril, EGP julio), impuesto calculado, ingresos netos, coeficiente (4 decimales), desde_periodo, PDT 0625 presentado (sí/no, fecha).
- `SuspensionPagoCuenta`: empresa, ejercicio, desde_mes, base (EGP), estado (solicitada, aprobada, denegada, desistida, vigente, terminada).
- `PagoCuentaMensual`: periodo, ingresos netos, cuota coeficiente, cuota 1,5 %/1 %, método aplicado, monto, estado (calculado, declarado, pagado).

Alertas: ingresos acumulados RMT cerca de 300 UIT y de 1 700 UIT; RER cerca de S/ 525 000; NRUS cerca de S/ 8 000 mensuales o S/ 96 000 anuales; intento de emitir factura en NRUS (bloqueo).

## Integraciones (mecanismo)

- **Declaración mensual:** RER, RMT y General declaran el pago mensual en el Formulario 621 junto con el IGV (ver [[PE-TAX-003]]). Cronograma: RS 281-2022/SUNAT (ver [[PE-TAX-003]]).
- **NRUS:** cuota con el Formulario 1611 o la opción de SOL. **[NV]**
- **PDT 0625:** carga manual del EGP en SUNAT; el ERP genera el EGP y el coeficiente, y registra la constancia.
- **DJ anual (FV 710):** fuera del alcance de esta ficha.

## Impacto contable (cuentas PCGE)

Códigos del PCGE 2026 (sources/texto/pcge-2026-catalogo.txt), iguales en el PCGE 2019 salvo donde se indica. Estructura general en [[PE-ACC-002]].

| Operación | Debe | Haber |
|---|---|---|
| Pago a cuenta del mes (RG/RMT): provisión | 1671 Pagos a cuenta del impuesto a las ganancias (2019: "del impuesto a la renta") | 40171 Renta de tercera categoría |
| Pago a SUNAT | 40171 | 1041 Cuentas corrientes operativas |
| Cierre: impuesto del ejercicio | 881 Impuesto a las ganancias – Corriente | 40171 |
| Cierre: aplicación de pagos a cuenta | 40171 | 1671 |
| Cuota RER (cancelatoria) **[INFERENCIA]** | 881 | 40171 |

**[INFERENCIA]** Si los pagos a cuenta superan el impuesto anual, el saldo queda en 1671 o se reclasifica a una cuenta por cobrar a SUNAT según la política contable.

## Casos de prueba (datos sintéticos)

1. **RG, coeficiente menor que 1,5 %.** Impuesto calculado 2025 S/ 59 000; ingresos netos 2025 S/ 4 000 000 → coef 0,01475 → **0,0148**. Ingresos de marzo 2026 S/ 300 000: cuota coef S/ 4 440,00; cuota 1,5 % S/ 4 500,00 → **pago S/ 4 500,00**.
2. **RG, coeficiente mayor.** Impuesto 2025 S/ 90 000; ingresos 2025 S/ 4 000 000 → coef **0,0225**. Marzo S/ 300 000 → **S/ 6 750,00** (mayor que S/ 4 500,00).
3. **RG, enero.** Para enero 2026 se usa el ejercicio 2024. Si en 2024 no hubo impuesto calculado → 1,5 % de los ingresos de enero, sin comparar.
4. **RMT, cruce de 300 UIT.** Ingresos acumulados ene-may 2026 S/ 1 250 000; junio S/ 250 000 (acumulado S/ 1 500 000) → 1 % = **S/ 2 500,00**. Julio S/ 200 000 (acumulado S/ 1 700 000 > S/ 1 650 000) → desde julio art. 85: sin impuesto calculado previo → 1,5 % = **S/ 3 000,00**.
5. **RMT, impuesto anual.** Renta neta S/ 120 000: 82 500 × 10 % = 8 250,00; 37 500 × 29,5 % = 11 062,50 → **S/ 19 312,50**.
6. **RER.** Ingresos netos del mes S/ 40 000 → cuota **S/ 600,00**. En octubre el acumulado del año llega a S/ 530 000 (> S/ 525 000) → desde octubre RMT o General.
7. **NRUS.** Ingresos del mes S/ 6 000 y compras S/ 4 000 → Cat. 2, cuota **S/ 50**. Mes con ingresos S/ 9 000 → supera la categoría más alta: sale del NRUS (art. 3.1 a).
8. **Suspensión.** EGP al 31-mar con coeficiente 0,0030 → puede pedir la suspensión desde **abril** (≤ 0,0038), si cumple los demás requisitos. Con el mismo coeficiente en el EGP al 31-ene no podría suspender desde febrero (> 0,0013).
9. **Cambio a RER desde RMT en marzo** → el ERP lo rechaza: solo procede en enero (LIR art. 121).

## Preguntas abiertas para el especialista

- Medición de los 300 UIT del RMT: ¿acumulado del ejercicio hasta el mes (inferencia de esta ficha) o proyección anual?
- Condiciones del D.S. 403-2016-EF para suspender el pago a cuenta del 1 % del RMT.
- Libros del NRUS y tratamiento contable de la cuota del RER (881 o 64).
- Tratamiento de la vinculación por capital del RMT (art. 3 a) en grupos de empresas que usen el mismo ERP.

## Fuentes

- [SUNAT, TUO LIR por capítulos](https://www.sunat.gob.pe/legislacion/renta/ley/) (copias locales en sources/oficial/lir/)
- [SUNAT, D. Leg. 1269 actualizado](https://www.sunat.gob.pe/legislacion/mypeIR/dl1269.pdf)
- [SUNAT, Nuevo RUS actualizado al 18-2-2022](https://www.sunat.gob.pe/legislacion/rus/rus.pdf)
- [SUNAT, RS 000257-2025](https://www.sunat.gob.pe/legislacion/superin/2025/000257-2025.pdf)
- D.S. 403-2016-EF (reglamento del RMT): [MEF](https://www.mef.gob.pe/en/por-instrumento/decreto-supremo/15259-decreto-supremo-n-403-2016-ef/file) — bloqueado por anti-bot; descarga manual pendiente.
