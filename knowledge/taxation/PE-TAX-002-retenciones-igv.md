---
id: PE-TAX-002
titulo: Régimen de retenciones del IGV (agente de retención y proveedor)
dominio: tributacion
modulos: [compras, tesoreria, ventas, contabilidad, facturacion-electronica]
normas:
  - RS 037-2002/SUNAT, arts. 1 a 13 (texto en la copia SUNAT; la tasa del art. 6 no está consolidada)
  - RS 033-2014/SUNAT (tasa 3 % desde 1-3-2014)
  - RS 000367-2025/SUNAT (designa y excluye agentes de retención; vigente desde 1-2-2026)
  - TUO LIGV (D.S. 055-99-EF), arts. 10 c) y 31
  - RS 281-2022/SUNAT (cronograma de obligaciones mensuales, incluidos tributos retenidos)
vigente_desde: 2002-06-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/tributario/rs-037-2002.htm → sources/texto/rs-037-2002.txt
  - sources/oficial/tributario/rs-033-2014.pdf (PDF escaneado, sin texto extraíble)
  - sources/oficial/tributario/orientacion-73-importe-tasa-retencion.htm → sources/texto/orientacion-73-importe-tasa-retencion.txt
  - sources/oficial/tributario/orientacion-75-comprobante-de-retencion.htm → sources/texto/orientacion-75-comprobante-de-retencion.txt
  - sources/oficial/tributario/gobpe-7321-declarar-pagar-retenciones-igv.htm → sources/texto/gobpe-7321-declarar-pagar-retenciones-igv.txt
  - sources/texto/rs-000367-2025.txt
  - sources/oficial/padron-agentes-retencion.zip, sources/oficial/padron-buenos-contribuyentes.zip
---

## Definición funcional

El cliente designado por SUNAT como **agente de retención** retiene parte del IGV que paga a su proveedor y lo entrega a SUNAT. El proveedor descuenta lo retenido de su IGV del mes (RS 037-2002, arts. 1 c, 2, 9 y 11).

Para el ERP hay dos lados:

- **Empresa agente de retención (compras y tesorería):** calcula la retención al pagar, emite el comprobante de retención electrónico y declara con el formulario 626.
- **Empresa proveedora (ventas y contabilidad):** registra la retención sufrida y la aplica en su Formulario 621 ([[PE-TAX-003]]).

## Ámbito y condiciones

- **Operaciones:** venta de bienes, primera venta de inmuebles, servicios y contratos de construcción **gravados con el IGV**. Las notas de débito se suman (RS 037-2002, art. 2).
- **No aplica** a operaciones con liquidación de compra ni póliza de adjudicación (art. 2, último párrafo).
- **Agentes:** los designa y excluye SUNAT por RS, desde la fecha que indique (art. 4). Última actualización encontrada: **RS 000367-2025**, con anexo de designados y de excluidos, vigente desde el **1-2-2026** (antes, RS 000229-2024). El padrón se descarga de SUNAT (copia local: `sources/oficial/padron-agentes-retencion.zip`).
- **Momento:** al **pagar**, sin importar la fecha de la operación (art. 7). "Pago" incluye la retribución parcial o total, el pago en especie (al entregar los bienes) y la **compensación** (en la fecha en que se realiza) (art. 1 f).

## Excepciones

| Caso | Norma |
|---|---|
| Pago ≤ S/ 700 **y** comprobantes involucrados ≤ S/ 700 | RS 037-2002, art. 3 |
| Proveedor **buen contribuyente** (verificado al momento del pago). Si lo excluyen del régimen, se le retiene desde el 1.er día del mes siguiente a la notificación | art. 5 a) y último párrafo |
| Proveedor que también es **agente de retención** | art. 5 b) |
| Proveedor **agente de percepción** | art. 5 h) |
| Documentos del num. 6.1 del art. 4 del Reglamento de Comprobantes | art. 5 c) |
| Boletas, tickets o cintas sin derecho a crédito fiscal | art. 5 d) |
| Operaciones sin obligación de emitir comprobante | art. 5 e) |
| Operaciones sujetas al **SPOT** (detracción) | art. 5 f); ver [[PE-TAX-001]] |
| Unidades ejecutoras del Sector Público que operan mediante encargo | art. 5 g) |

La condición de buen contribuyente, agente de retención o agente de percepción del proveedor se verifica **en la fecha de pago** (art. 5, último párrafo). Padrones con vigencia, ver [[PE-REF-001]].

## Fórmulas y parámetros (con vigencia)

| Parámetro | Valor | Vigencia | Norma |
|---|---|---|---|
| Tasa | 6 % | 1-6-2002 a 28-2-2014 | RS 037-2002, art. 6 (texto original) |
| Tasa | **3 %** | operaciones cuyo nacimiento de la obligación del IGV es desde el **1-3-2014** | RS 033-2014/SUNAT (publicada el 1-2-2014), según orientación SUNAT 7.3 |
| Monto mínimo | S/ 700 (pago y comprobantes) | desde 2002 | art. 3 |

```
pago_pen = pago (moneda extranjera × TC promedio ponderado venta SBS de la fecha de pago;
           si no hay publicación ese día, el último)            -- art. 7
tasa     = 6 % si nacimiento_obligacion_IGV < 2014-03-01, si no 3 %
aplica   = no excluido(proveedor, comprobante, fecha_pago)
           y no (pago_pen ≤ 700 y total_comprobantes_del_pago ≤ 700)
retencion = round(pago_pen × tasa, 2)   -- [INFERENCIA] redondeo a 2 decimales; la RS no fija regla
neto_a_pagar = pago − retencion
```

- La base es el **importe de la operación**, que incluye el IGV (art. 1 e).
- En pagos parciales, la tasa se aplica a **cada pago** (art. 7).
- **Notas de crédito:** no cambian retenciones ya hechas ni dan devolución. La retención que correspondería a la nota se puede descontar de retenciones de operaciones con el mismo proveedor aún no retenidas (art. 2, párrafos 3 y 4, texto RS 050-2002).
- **[NV]** La RS 033-2014 está escaneada (sin texto). La tasa del 3 % se toma de la orientación oficial de SUNAT (sección 7.3), que cita la RS y su vigencia.

## Comprobante de retención

- Se entrega al proveedor al retener (art. 8). Desde el **1-1-2018** su emisión es **obligatoriamente electrónica** (CRE), desde SOL o desde el sistema del contribuyente (orientación SUNAT 7.5).
- Con el CRE se elimina la obligación de llevar el Registro del Régimen de Retenciones (orientación SUNAT 7.5).
- Numeración correlativa propia, desde 1, independiente de la serie impresa (orientación SUNAT 7.5).
- Se puede emitir un solo comprobante por proveedor por varias retenciones del mismo mes, si se emite dentro de ese mes y consigna la fecha de cada retención (art. 8, num. 5).
- **Tipo de documento 20** (Comprobante de Retención) y serie que empieza con `R`: conocimiento previo. **[NV]** Confirmar en el catálogo 01 (y el catálogo 23 "retenciones", 2 códigos) del Excel de validaciones ([[PE-REF-001]]); la guía XML v1.0 (2015) codifica el régimen "01 = tasa 3 %".
- Datos mínimos: proveedor (RUC y nombre), fecha, por cada comprobante pagado (tipo, serie, número, fecha), monto del pago e importe retenido (art. 8, num. 2).

## Declaración y pago

- **Agente:** declara el total de retenciones del periodo y paga con el formulario 626, **aunque no haya retenido** (art. 9). Hoy se usa **"Declara Fácil 626 – Retenciones IGV"** en SOL; el PDT 626 queda para caso fortuito o fuerza mayor (gob.pe, trámite 7321, revisado en esta sesión).
- Pago: NPS, banco con el formulario 1662, tarjeta o **cargo a la cuenta de detracciones** (gob.pe 7321). Puede pagarse antes de declarar.
- No puede compensar el saldo a favor del exportador contra las retenciones (art. 9).
- Vencimiento: cronograma mensual por último dígito del RUC (RS 281-2022, art. 3 y Anexo I; ver [[PE-TAX-003]]).
- **Corrección al informe previo:** el Declara Fácil **617** ("Otras retenciones") que cambió en 2026 (RS 000024 y 000047-2026) es para el IGV de la liquidación de compra y de no domiciliados, no para este régimen.
- **Proveedor:** consigna lo retenido en su Formulario 621 (art. 10). Aplica las retenciones recibidas **hasta el último día del periodo** que declara (art. 11). El exceso se arrastra; no se compensa con otras deudas, y puede pedir devolución si se mantiene sin aplicar **3 periodos consecutivos** (art. 11, texto RS 061-2005; concordante con LIGV art. 31).

## Interacción con detracción y percepción

| Situación | Resultado | Norma |
|---|---|---|
| Operación sujeta a detracción | Solo detracción | RS 037-2002, art. 5 f) |
| Proveedor agente de percepción | No se retiene | art. 5 h) |
| Cliente agente de retención frente a proveedor agente de percepción | No se retiene. **[NV]** Si el proveedor percibe en ese caso: ver Ley 29173 y [[PE-TAX-012]] | — |
| Proveedor que sufre retenciones y percepciones | Ambas se deducen del IGV a pagar del mes | LIGV art. 31 |
| Reforma anunciada en septiembre de 2026 (tasas y nuevos agentes) | Sin norma al 4-12-2026 | `regulations/changelog.md` |

## Entidades y estados

- `PadronAgenteRetencion`, `PadronBuenContribuyente`, `PadronAgentePercepcion`: RUC, desde, hasta, RS (con historial).
- `Retencion` (lado agente): pago, proveedor, comprobantes cubiertos, base, tasa, monto, CRE (serie, número, estado SUNAT), periodo de declaración, estado (`calculada`, `emitida`, `aceptada`, `rechazada`, `declarada`, `pagada`).
- `RetencionRecibida` (lado proveedor): CRE recibido, comprobante, monto, periodo de aplicación, saldo no aplicado acumulado.
- Configuración de la empresa: `es_agente_retencion` con vigencia (desde la RS de designación; hasta la RS de exclusión).

Reglas de tesorería:

- La orden de pago calcula la retención con los padrones **a la fecha de pago** y la tasa según la **fecha de nacimiento de la obligación** del comprobante.
- Si el comprobante tiene detracción, la orden de pago no calcula retención (art. 5 f).
- Una compensación de cuentas con el proveedor también genera retención (art. 1 f).

## Integraciones (mecanismo)

- **CRE:** envío desde el sistema del contribuyente u OSE, o emisión manual en SOL. Formato UBL de retención. **[NV]** Versión de esquema vigente.
- **Declaración:** carga manual en Declara Fácil 626 con el total del periodo; el ERP entrega el resumen por periodo.
- **Padrones:** descarga periódica de SUNAT y carga como tabla con vigencia ([[PE-REF-001]]).

## Impacto contable (cuentas PCGE)

Códigos PCGE 2026 (sources/texto/pcge-2026-catalogo.txt), iguales en 2019. La RS 037-2002 (art. 13 a) pide una cuenta "IGV – Retenciones por pagar": se usa **40114 IGV – Régimen de retenciones**. **[INFERENCIA]** Usar la misma subcuenta en ambos lados (acreedora en el agente, deudora en el proveedor) es práctica, no norma.

**Agente de retención (factura de S/ 11 800 con IGV):**

| Momento | Debe | Haber |
|---|---|---|
| Pago al proveedor | 4212 Facturas por pagar – emitidas 11 800,00 | 1041 Cuentas corrientes operativas 11 446,00 |
| | | 40114 IGV – Régimen de retenciones 354,00 |
| Pago a SUNAT (626) | 40114 354,00 | 1041 354,00 |

**Proveedor:**

| Momento | Debe | Haber |
|---|---|---|
| Cobro con retención | 1041 11 446,00 | 1212 Facturas por cobrar 11 800,00 |
| | 40114 354,00 | |
| Aplicación en el 621 | 40111 IGV – Cuenta propia 354,00 | 40114 354,00 |

## Casos de prueba (datos sintéticos)

1. **Pago total.** Factura de S/ 11 800 (IGV incluido), proveedor sin exclusiones → retención **S/ 354,00**; neto **S/ 11 446,00**.
2. **Pago parcial de comprobante mayor a S/ 700.** Factura de S/ 1 000; pago de S/ 500 → **S/ 15,00** (el comprobante supera S/ 700).
3. **Dos comprobantes pequeños en un solo pago.** Dos facturas de S/ 400 pagadas juntas (S/ 800) → el pago supera S/ 700 → **S/ 24,00**.
4. **Bajo el mínimo.** Factura de S/ 600 pagada completa → **no se retiene**.
5. **Buen contribuyente.** Proveedor en el padrón a la fecha de pago → **no se retiene**, aunque no lo estuviera al facturar.
6. **Con detracción.** Servicio 037 por S/ 5 900 → solo detracción S/ 708 ([[PE-TAX-001]]); **no se retiene**.
7. **Moneda extranjera.** Factura de US$ 1 180 pagada; TC SBS de la fecha de pago 3,700 → S/ 4 366,00 × 3 % = **S/ 130,98**.
8. **Nota de crédito previa al pago [INFERENCIA].** Factura S/ 2 360 y nota de crédito S/ 236, ambas sin retener; pago neto S/ 2 124 → **S/ 63,72**.
9. **Tasa histórica.** Pago en 2026 de una factura con nacimiento de la obligación en febrero de 2014 → **6 %**.
10. **Proveedor que acumula.** IGV del mes S/ 100; retenciones recibidas S/ 354 → aplica S/ 100 y arrastra **S/ 254**. Tras 3 periodos consecutivos con saldo puede pedir devolución.
11. **Agente excluido.** La empresa figura en el Anexo 2 de la RS 000367-2025 → no retiene en pagos desde el 1-2-2026.

**Casos negativos** (errores encontrados en repos externos, ver `sources/repos/README.md`; el ERP debe pasarlos):

12. **Base con IGV, no sin IGV.** Factura de S/ 11 800 (valor S/ 10 000 + IGV S/ 1 800), pago total → **S/ 354,00**. Un cálculo sobre el valor sin IGV daría S/ 300,00: es incorrecto (la base es el importe de la operación con IGV, RS 037-2002, art. 1 e).
13. **Umbral en soles.** Factura de US$ 200 con TC SBS 3,700 = S/ 740 → supera S/ 700 → retención **S/ 22,20**. Comparar US$ 200 contra 700 (sin convertir) dejaría de retener: es incorrecto.

## Preguntas abiertas para el especialista

- Regla de redondeo del importe retenido (¿2 decimales en cada pago o por comprobante?).
- Retención por compensación de deudas cruzadas: ¿cómo documentarla en el CRE?
- Si la reforma anunciada en 2026 cambia la tasa, ¿la nueva tasa regirá por nacimiento de la obligación (como en 2014) o por fecha de pago?

## Fuentes

- [SUNAT, RS 037-2002](https://www.sunat.gob.pe/legislacion/superin/2002/037.htm)
- [SUNAT Orientación, 7.3 Importe de la operación y tasa de retención](https://orientacion.sunat.gob.pe/73-importe-de-la-operacion-y-tasa-de-retencion)
- [SUNAT Orientación, 7.5 Comprobante de Retención](https://orientacion.sunat.gob.pe/75-comprobante-de-retencion)
- [SUNAT, RS 033-2014 (escaneada)](https://www.sunat.gob.pe/legislacion/superin/2014/033-2014.pdf)
- [SUNAT, RS 000367-2025](https://www.sunat.gob.pe/legislacion/superin/2025/000367-2025.pdf)
- [gob.pe, Declarar o pagar retenciones del IGV](https://www.gob.pe/7321-declarar-o-pagar-retenciones-del-igv)
