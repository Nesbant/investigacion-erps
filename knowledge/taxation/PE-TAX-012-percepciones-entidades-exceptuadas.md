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
estado: borrador (parcial)
validado_por: null
---

## Hallazgo

- El D.S. 205-2026-EF aprueba el **"Listado de entidades que podrán ser exceptuadas de la percepción del IGV"** (art. 11 de la Ley 29173).
- Rige desde el primer día del mes siguiente a su publicación: **1 de octubre de 2026**.
- El listado es un anexo publicado en la sede digital del MEF, no en El Peruano.
- **Corrección al informe de investigación:** se había descrito como "lista de exceptuados" solo con fuente de blog. Está confirmado en El Peruano, y se refiere a **entidades** (clientes), no a bienes ni a importaciones.
- El texto no dice si deroga el listado anterior ni cuántas entidades incluye. **[NV]**

## Implicancias para el ERP (agente de percepción)

- Antes de cobrar la percepción en una venta, consultar si el cliente está en el listado vigente a la fecha de la operación.
- El listado se reemplaza por decreto supremo (la investigación previa lo describía como trimestral; **[NV]**). Guardarlo como tabla con vigencia y conservar los anteriores para auditoría.
- El anexo está en la sede del MEF: hay que bajarlo y cargarlo a mano en cada cambio. Es un tema para la vigilancia normativa.

## Pendiente

- Descargar el anexo del D.S. 205-2026-EF desde la página del MEF "Entidades exceptuadas de la percepción del IGV" y versionarlo en `reference-data/`.
- Completar la ficha con tasas (2 %, 0,5 %, 1 %), comprobante de percepción (tipo 40) y cobro en factura (operación 2001).

## Fuentes

- [El Peruano, D.S. 205-2026-EF](https://busquedas.elperuano.pe/dispositivo/NL/2559612-2)
- [MEF, entidades exceptuadas de la percepción del IGV](https://www.mef.gob.pe/es/normatividad-sp-9322/por-temas/entidades-exceptuadas-de-la-percepcion-del-igv)
