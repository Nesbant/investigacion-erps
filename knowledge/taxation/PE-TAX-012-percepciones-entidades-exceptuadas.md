---
id: PE-TAX-012
titulo: Percepciones del IGV — listado de entidades exceptuadas
dominio: tributacion
modulos: [ventas, compras, configuracion]
normas:
  - Ley 29173 (régimen de percepciones del IGV), art. 11
  - D.S. 205-2026-EF (publicado el 30-09-2026)
vigente_desde: 2026-10-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: parcial   # solo cubre el listado de exceptuadas; el régimen de venta interna va en PE-TAX-013
validado_por: null
fuente_local: []   # el D.S. 205-2026-EF y su anexo no están descargados
---

Régimen completo de percepciones (tasas, comprobante 40, cobro en factura): [[PE-TAX-013]], planificada.

## Definición funcional

- El D.S. 205-2026-EF aprueba el **"Listado de entidades que podrán ser exceptuadas de la percepción del IGV"** (art. 11 de la Ley 29173).
- Rige desde el primer día del mes siguiente a su publicación: **1 de octubre de 2026**.
- El listado es un anexo publicado en la sede digital del MEF, no en El Peruano.
- **Corrección al informe de investigación:** se había descrito como "lista de exceptuados" solo con fuente de blog. Está confirmado en El Peruano, y se refiere a **entidades** (clientes), no a bienes ni a importaciones.
- El texto no dice si deroga el listado anterior ni cuántas entidades incluye. **[NV]**

## Reglas para el ERP (agente de percepción)

- Antes de cobrar la percepción en una venta, consultar si el cliente está en el listado vigente a la fecha de la operación.
- El listado se reemplaza por decreto supremo (la investigación previa lo describía como trimestral; **[NV]**). Guardarlo como tabla con vigencia y conservar los anteriores para auditoría.
- El anexo está en la sede del MEF: hay que bajarlo y cargarlo a mano en cada cambio. Es un tema para la vigilancia normativa.

## Entidades y estados

- `ListadoExceptuadas(id, norma, publicado, vigente_desde, vigente_hasta, archivo_fuente, sha256)`.
- `EntidadExceptuada(listado_id, ruc, razon_social)`.
- En la venta: `percepcion_aplicable` se calcula con el listado vigente a la **fecha de la operación** y se guarda el `listado_id` usado.

## Casos de prueba (datos sintéticos)

| # | Caso | Resultado esperado |
|---|---|---|
| 1 | Venta del 15-10-2026 a un RUC que figura en el listado del D.S. 205-2026-EF | No se percibe; se guarda el listado usado |
| 2 | Venta del 15-10-2026 a un RUC que no figura | Se aplica la percepción según [[PE-TAX-013]] |
| 3 | Venta del 20-09-2026 a un RUC que solo figura en el listado del D.S. 205-2026-EF | Se usa el listado anterior, vigente a esa fecha |
| 4 | Nota de crédito de octubre sobre una venta de septiembre | Usa el listado de la venta original **[INFERENCIA]** |

## Preguntas abiertas para el especialista

- ¿El D.S. 205-2026-EF deroga el listado anterior? ¿Cuántas entidades incluye?
- ¿Cada cuánto se reemplaza el listado (¿trimestral?)?
- ¿Qué listado rige para una nota de crédito o débito: el de la venta o el de la nota?
- Pendiente de descarga: el anexo del D.S. 205-2026-EF, desde la página del MEF "Entidades exceptuadas de la percepción del IGV", para versionarlo en `reference-data/`.

## Fuentes

- [El Peruano, D.S. 205-2026-EF](https://busquedas.elperuano.pe/dispositivo/NL/2559612-2)
- [MEF, entidades exceptuadas de la percepción del IGV](https://www.mef.gob.pe/es/normatividad-sp-9322/por-temas/entidades-exceptuadas-de-la-percepcion-del-igv)
