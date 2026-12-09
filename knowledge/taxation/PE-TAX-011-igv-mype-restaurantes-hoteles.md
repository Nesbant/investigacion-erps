---
id: PE-TAX-011
titulo: Tasa especial de IGV para MYPE de restaurantes, hoteles y alojamientos turísticos
dominio: tributacion
modulos: [ventas, facturacion-electronica, contabilidad, configuracion]
normas:
  - Ley 31556 (publicada el 12-08-2022), arts. 1 a 4
  - Ley 32219 (publicada el 29-12-2024), modifica los arts. 1, 3 y 4 de la Ley 31556
  - Reglamento D.S. 237-2022-EF (adecuación ordenada por la Ley 32219; no leído)
vigente_desde: 2022-09-01
vigente_hasta: 2027-12-31
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/ley-31556-consolidado.pdf (texto original de 2022, sin la Ley 32219)
---

## Tasas por año

| Periodo | IGV | IPM | Tasa total aplicable | Fuente |
|---|---|---|---|---|
| Sep-2022 a dic-2024 | 8 % | 2 % | 10 % | Ley 31556 art. 3 y 4; IPM [NV] |
| 2025 | 8 % | 2 % | 10 % | Ley 32219 art. 3; IPM [NV] |
| 2026 | 8 % | 2,5 % | **10,5 %** | Ley 32219 (IGV); SUNAT Orientación (IPM y total) |
| 2027 | 12 % | 3 % | **15 %** | Ley 32219 (IGV); SUNAT Orientación (IPM y total) |
| Desde 2028 | 16 % | 2 % | 18 % | Fin de vigencia (Ley 32219 art. 4) |

**Conflicto resuelto:** la prensa y la propia ley hablan de "8 %" para 2026 y SUNAT de "10,5 %". Ambas cifras son correctas: 8 % es solo el IGV y 10,5 % es la tasa total con el IPM. El ERP trabaja con la tasa total.

**[NV]** El desglose del IPM (2 / 2,5 / 3 %) viene de la orientación de SUNAT; no se leyó el artículo de la Ley 32219 que lo fija.

## Requisitos (Ley 31556 art. 2 y SUNAT Orientación)

- Micro o pequeña empresa según el art. 5 del TUO de la Ley MYPE (D.S. 013-2013-PRODUCE): ventas anuales de hasta 1 700 UIT.
- Persona natural o jurídica con rentas empresariales, afecta al IGV. El NRUS no está afecto.
- Actividad principal: restaurantes, hoteles o alojamientos turísticos. La Ley 31556 menciona además catering y concesionarios de alimentos en su objeto.
- Al menos **70 %** de los ingresos provienen de esas actividades.
- Sin vinculación económica con otras empresas o grupos, ni grupo económico que en conjunto no cumpla las condiciones.
- Declaración mensual con el Formulario Virtual 621.

## Pérdida y recuperación (SUNAT Orientación)

- Si supera el tope de ventas o baja del 70 %, aplica el 18 % desde el mes siguiente al último mes evaluado.
- Puede recuperar la tasa especial desde el mes siguiente al que vuelve a cumplir.
- SUNAT puede fiscalizar y cobrar la diferencia con multas.

## Implicancias para el ERP

- La tasa de IGV no es una constante: se resuelve por **fecha de emisión**, **empresa** (si califica ese mes) y **línea** (solo las operaciones de la actividad beneficiada).
- En el XML del CPE el tributo sigue siendo IGV (código 1000) con otro porcentaje. El Excel de validaciones del 25-11-2026 acepta las tasas **10,00, 10,50, 15,00 y 18,00** (regla 3291 de la nota de crédito) y valida la tasa vigente a la fecha de emisión (2993). Si el emisor usa una tasa especial y no figura en el **"Padrón de Tasa especial del IGV - Restaurantes y hoteles"**, SUNAT devuelve la observación **4439** (no rechaza). Fuente: `sources/texto/cpe-ajustes-validaciones-v20261125.tsv`.
- Un control mensual por empresa: ventas de los últimos 12 meses frente a 1 700 UIT y proporción de ingresos de la actividad frente al 70 %. Si no cumple, la tasa del mes siguiente vuelve al 18 %.
- Las notas de crédito y débito usan la tasa del comprobante original, no la del día de emisión de la nota. **[NV]** Confirmar con el especialista.
- El registro de compras del cliente recibe IGV al 10,5 % o 15 %: el ERP debe aceptarlo como crédito fiscal sin forzar el 18 %.
- La localización Community de Odoo 19 (`l10n_pe`) **solo trae IGV 18 %**: no cubre esta tasa. Es un hueco de mercado.
- El 1-ene-2027 cambia la tasa (10,5 % a 15 %) y el 1-ene-2028 vuelve al 18 %. Cambio por tabla con vigencia, sin despliegue.

## Casos de prueba (datos sintéticos)

1. Restaurante MYPE que califica; boleta del 15-dic-2026 por S/ 105 incluido el impuesto → base S/ 95,02, IGV S/ 9,98 (10,5 %).
2. La misma venta el 2-ene-2027 → tasa 15 %.
3. Hotel con 65 % de ingresos de alojamiento en el periodo evaluado → 18 % desde el mes siguiente.
4. Nota de crédito de enero de 2027 sobre una factura de diciembre de 2026 → tasa de la factura original (por confirmar).
5. Factura del 3-ene-2028 → 18 %.

## Preguntas abiertas para el especialista

- Periodo exacto de evaluación de los 12 meses y del 70 % (¿mes a mes?).
- Tasa en notas de crédito y débito sobre comprobantes de otro año.
- ¿Las ventas de bienes no relacionadas (por ejemplo, souvenirs en un hotel) van al 18 %?
- ¿Hay proyecto de ley de prórroga después de 2027?

## Fuentes

- [El Peruano, Ley 32219](https://busquedas.elperuano.pe/dispositivo/NL/2357993-3)
- [Congreso, Ley 31556](https://leyes.congreso.gob.pe/Documentos/2021_2026/ADLP/Texto_Consolidado/31556-TXM.pdf)
- [SUNAT Orientación](https://orientacion.sunat.gob.pe/node/1981)
