---
id: PE-CPE-001
titulo: Cambios al SEE y CPE desde 2027 (RS 000048-2026, postergada por RS 000143-2026)
dominio: facturacion-electronica
modulos: [ventas, compras, facturacion-electronica, contabilidad]
normas:
  - RS 000048-2026/SUNAT (firmada el 26-03-2026) y su anexo
  - RS 000143-2026/SUNAT (firmada el 29-07-2026)
vigente_desde: 2027-01-01
vigente_hasta: null
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/rs-000048-2026.pdf
  - sources/oficial/rs-000048-2026-anexo.pdf
  - sources/oficial/rs-000143-2026.pdf
  - sources/oficial/cpe-vigente/cpe-ajustes-validaciones-v20261125.xlsx (texto: sources/texto/cpe-ajustes-validaciones-v20261125.tsv)
notas_detalladas: research/informes/cpe-2027-rs-048-y-143/notas/
---

## Resumen

La RS 000143-2026 solo mueve fechas; no cambia contenido. Hay dos hitos:

| Hito | Qué entra en vigor |
|---|---|
| **1-ene-2027** | Vigencia general de la RS 048: nuevos documentos (DOAE y DAE-SEAE), catálogos, plazos, contingencia, notas sobre DAE, cambios del resumen diario y lotes |
| **1-abr-2027** | Designación de nuevos emisores (arts. 5, 7 y 14) y párrafos 4.3 y 4.4 |

Verificado en el texto de la RS 143: "entra en vigor el 1 de enero de 2027, salvo los párrafos 4.3 y 4.4…" y designaciones "desde el 1 de abril de 2027".

Entre el 1-ene y el 31-mar-2027 la regulación ya rige, pero la designación todavía no: el ERP necesita **activación por fecha y por cliente**.

## Cambios que afectan a cualquier emisor (P0)

1. **Catálogo 10:** nuevo motivo de nota de débito **13 "Penalidades"**. La ND por penalidades va siempre como inafecta.
2. **Catálogo 11 (resumen diario):** se deroga el ítem 05 "Gratuitas" y se usan 06 Gratuitas-Gravada, 07 Gratuitas-Exoneradas, 08 Gratuitas-Inafectas y 09 Gratuitas-Exportación. El Excel de validaciones del 26-08-2026 ya trae 05 a 09 (según `greenter/sunat-catalog`).
3. **Resumen diario:**
   - totales de gratuitas desagregados;
   - `TaxTotal` de IGV gratuito (9996);
   - tasa `Percent` por tributo;
   - nombre del adquirente opcional (an..250).
4. **Catálogo 51:** se precisa el tipo de operación 0101.
5. **Plazos de envío** (calendario, parametrizables):

   | Documento | Plazo |
   |---|---|
   | Factura, DAE, recibo de servicios públicos y sus notas | Emisión + 3 días |
   | Liquidación de compra (SEE-Del) | + 1 día |
   | Comunicación de baja, resumen diario, DOAE | + 7 días desde el día siguiente a la generación |
   | Declaración jurada por documento físico de contingencia | + 7 días |

6. **Comunicación de baja:** un lote solo con documentos del mismo día de generación. En SEE-OSE, las boletas se anulan dentro del resumen diario del día de emisión.
7. **Lotes:** máximo 1 000 XML, misma fecha y RUC, sin duplicados, ID `RUC-LT-AAAAMMDD-n`, con rechazo parcial (estado por documento).
8. **Contingencia:** ya no se pueden usar los documentos autorizados de los literales b), c) y k) del art. 6.1 del RCP; solo factura o boleta impresa. Cada documento físico requiere una declaración jurada informativa, con sustitutoria (dentro de plazo) y rectificatoria (fuera de plazo).
9. **Notas de crédito y débito:**
   - pueden modificar un DAE (serie F si el modificado es '56');
   - en SEE-Del, el documento de referencia debe tener CDR aceptada;
   - se admiten notas electrónicas sobre ciertos documentos autorizados físicos emitidos hasta el 31-12-2026.
10. **Proveedor de un consorcio:** si el cliente es partícipe de un contrato de colaboración sin contabilidad independiente, la factura lleva `cac:ContractDocumentReference` tipo **2** con número de contrato, descripción y porcentaje de participación del cliente.
11. **Fecha de emisión anticipada** permitida en factura y DAE (SEE-OSE).

## Cambios para clientes específicos (P1, según cartera)

| Cliente | Cambio |
|---|---|
| Operador o partícipe de consorcio o joint venture | **DOAE (tipo 25)**: un documento mensual por partícipe que atribuye crédito fiscal, costo y gasto. Montos por atribuir y atribuidos en 4 conceptos, % entre 0.01 y 99.99, resolución SUNAT de 21 caracteres. Firma con certificado propio (no del PSE). **Portal web para partícipes con acceso por 1 año.** Bloque CCE tipo 1 en las ventas del partícipe |
| Aeropuertos | **DAE-SEAE (tipo 56)** para la TUUA: serie C, correlativo de hasta 9, datos de pasajero, usuario y vuelo, QR opcional |
| Recaudadoras de la Garantía de Red Principal | Pasan a emitir factura y boleta electrónicas |
| Servicios públicos | Serie S, nueva tasa de IGV 23A |
| Supervisadas por la SBS | Serie F o B, `C001` para físicos, correlativo de hasta 10, plazo de 7 días desde el mes siguiente |

Lado compras: cualquier empresa puede **recibir** un DAE '56' (viajes de empleados) o un DOAE '25' (si es partícipe). Ambos deben aceptarse en recepción de XML y en el Registro de Compras.

## Cambios de validación que entran el 1-1-2027 (Excel de SUNAT, versión 25-11-2026)

Fuente: hoja "Control de Cambios" de `sources/texto/cpe-ajustes-validaciones-v20261125.tsv`. Las fechas del Excel vienen como número de serie: 46136 = 24-4-2026, 46227 = 24-7-2026, 46233 = 30-7-2026, 46351 = 25-11-2026, 46388 = 1-1-2027. Todos los ajustes previstos para el 1-8-2026 se postergaron al 1-1-2027 (filas del 24-7-2026 y del 30-7-2026).

| Código | Qué cambia | Documentos | Impacto en el ERP |
|---|---|---|---|
| ERR-3496 | **Código de producto SUNAT**: las observaciones 4332 y 4337 pasan a **error**. Se acepta `00000000`, `99999999` o un código del listado | FAC, BOL, NC, ND; también LC (con ERR-3506) | El maestro de productos debe tener el código SUNAT válido o rechazará la emisión |
| ERR-3286 (antes OBS-4028) | NC que modifica una **boleta**: su monto no puede superar el del documento modificado; pasa de observación a error | NC | Bloquear antes de enviar |
| ERR-3503 | NC: los montos no pueden superar los del documento referenciado (01 y 03 con error; DAE 30, 34 y 42 con OBS-4028) | NC | Ídem |
| ERR-3261 | Una nota solo puede modificar **un** documento, ahora para más tipos de nota | NC | — |
| ERR-3507 | ND por penalidades (13): solo operaciones inafectas | ND | Coincide con el catálogo 10 de arriba |
| ERR-2993, ERR-3291, ERR-3279, OBS-4290, OBS-4310, OBS-4439, ERR-3504 | Ajustes por la **tasa de 15 %** (MYPE de restaurantes y hoteles, ver [[PE-TAX-011]]) | FAC, BOL, NC, ND, resumen diario | La tasa sale de la tabla con vigencia, nunca fija |
| OBS-4019 | Resumen diario: IGV calculado con la tasa declarada y tolerancia reducida a **1 sol** | RC | — |
| ERR-2022 | Resumen diario: el nombre del adquirente (campo 10.3, nuevo) es observación hasta el 31-12-2026 y error desde el 1-1-2027 | RC | Guardar y enviar el nombre del cliente en boletas |
| ERR-3497 a 3502 | Datos del contrato de colaboración empresarial | FAC | Solo para clientes con contratos de colaboración |
| ERR-0151, ERR-0159, ERR-2308 | Nombre de archivo y comunicación de baja aceptan los tipos 25, 28 y 56 | General, RA | — |

## Lo que el texto no trae

- Rutas XML completas: están en las guías UBL de `cpe.sunat.gob.pe` (descarga manual pendiente). Las validaciones y los códigos de error ya están en local (Excel del 25-11-2026).
- Fechas de publicación en El Peruano: solo constan las de firma.

## Contradicciones y erratas detectadas

- **Usuario del DAE-SEAE:** el cuerpo dice que no es obligatorio identificarlo, pero el anexo 29 lista sus campos con catálogo 06. Probablemente sean opcionales; confirmar en el XSD.
- **Número de contrato:** an..30 en el DOAE y el SFS, an..50 en el UBL de factura.
- **Porcentaje n(2,2):** no queda claro cómo se expresa el 100 %.
- **Campo 13 del DOAE:** dice 21 caracteres, pero su ejemplo tiene 20.
- **Ruta de la nota de débito:** el anexo escribe `/CreditNote`; parece errata.
- **Correlativo del recibo SP:** 8 en los anexos 23/24, 10 en el anexo 1.
- **Corrección de un DOAE entregado:** no existen notas sobre él y la baja solo procede para documentos no entregados.

## Casos de prueba (datos sintéticos)

1. ND con motivo 13 y línea gravada: el ERP la bloquea; debe ser inafecta.
2. Resumen diario de 2027 con línea gratuita gravada: usa el código 06, no el 05.
3. Lote de 1 001 XML: el ERP lo divide antes de enviar.
4. Comunicación de baja con documentos de dos fechas: se generan dos lotes.
5. Factura emitida el 2-ene-2027 sin enviar el 6-ene: alerta el día 4 y bloqueo al vencer el plazo.
6. Factura a cliente partícipe de un consorcio: incluye `ContractDocumentReference` tipo 2 con su porcentaje.
7. Fecha de sistema 15-mar-2027 en un cliente que se designa desde el 1-abr: no se exige el nuevo emisor; con fecha 1-abr sí.

## Preguntas abiertas para el especialista

1. ¿Algún cliente actual o previsto es consorcio, aeropuerto, recaudador de la GRP, empresa de servicios públicos o supervisada por la SBS?
2. ¿Cómo se corrige un DOAE ya entregado?
3. ¿Qué serie usa el DOAE?
4. ¿Nuestro OSE o PSE soportará DOAE y DAE-SEAE el 1-ene-2027?
5. ¿Habrá otra postergación? Vigilar SUNAT antes del 1-ene-2027.
