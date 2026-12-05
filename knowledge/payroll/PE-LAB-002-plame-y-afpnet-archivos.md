---
id: PE-LAB-002
titulo: Archivos de importación de PLAME / T-Registro y de declaración en AFPnet
dominio: planillas
modulos: [planillas, rrhh, tesoreria]
normas:
  - RS 000213-2026/SUNAT (PDT PLAME 4.7, desde el periodo octubre de 2026)
  - Anexo 3 "Estructura de los archivos de importación de T-Registro y de la Planilla Mensual" (versión julio de 2023)
  - Tablas paramétricas de la Planilla Electrónica (actualizadas al 30-11-2026)
  - AFPnet, "Guía rápida para empleadores: declarar y pagar planillas y regularizaciones" (actualización 20-08-2026)
vigente_desde: 2026-10-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/plame/anexo3-estructuras-importacion-jul23.xls → sources/texto/plame-anexo3/*.tsv
  - sources/oficial/plame/tablas-parametricas-30-11-2026.xlsx → sources/texto/plame-tablas-parametricas/*.tsv
  - sources/oficial/plame/tabla22-conceptos-22-09-2026.pdf
  - sources/oficial/afpnet/Guia_de_usuario_Declarar_y_pagar_planillas_y_regularizaciones.pdf
---

## PLAME 4.7: qué cambia

La RS 000213-2026 aprueba la versión 4.7 solo para adecuarse a la nueva RMV (S/ 1 230, D.S. 015-2026-TR). **No cambia las estructuras de importación**: siguen las del Anexo 3 de julio de 2023, que es la versión que publica SUNAT. Se usa desde el periodo octubre de 2026 y para rectificar desde noviembre de 2011.

## Convenciones comunes a los archivos de PLAME

- Texto plano con campos separados por `|`.
- Nombre del archivo: `0601` + `AAAA` + `MM` + RUC (11) + extensión. Ejemplo: `0601202610` + RUC + `.rem`.
- Montos: enteros sin separador, o con punto decimal y como máximo 2 decimales. Sin comas.
- Documentos del trabajador según la Tabla 3: 01 DNI, 04 CE, 07 pasaporte, 09 carné de solicitante de refugio, 22, 23 PTP, 24 y 26 CPP.

## Archivos de la planilla mensual (PLAME)

| Estructura | Extensión | Contenido | Campos |
|---|---|---|---|
| 7 | `.ps4` | Prestadores de 4.ª categoría | — |
| 12 | `.or5` | Trabajador: otras rentas de 5.ª | — |
| 14 | `.jor` | Jornada | tipo doc, n.º doc, horas ordinarias (≤ 360), minutos (≤ 59), horas de sobretiempo (≤ 360), minutos |
| 15 | `.snl` | Días subsidiados y no laborados | tipo doc, n.º doc, tipo de suspensión (Tabla 21), días (0–31) |
| 18 | `.rem` | Ingresos, tributos y descuentos | tipo doc, n.º doc, concepto (Tabla 22, 4 dígitos), monto devengado (7,2), monto pagado o descontado (7,2) |
| 19 | `.pen` | Pensionista: ingresos y descuentos | — |
| 20 | `.4ta` | Comprobantes de 4.ª categoría | tipo doc, n.º doc, tipo de comprobante (Tabla 23), serie, número, monto (12,2), fecha de emisión y de pago (`dd/mm/aaaa`), retención 4.ª (1/0), régimen pensionario (1 ONP, 2 SPP, 3 no aplica), aporte (7,2) |
| 21, 22, 25, 27, 28 | `.for`, `.pte`, `.tas`, `.poc`, `.sec` | Formación laboral, terceros SCTR, tasas SCTR/IES, pensionista otras condiciones, semanas contributivas | Ver `sources/texto/plame-anexo3/` |
| 26 | `.toc` | Otras condiciones del trabajador | tipo doc, n.º doc, Asegura tu Pensión (derogado, 0), +Vida (0/1/2), FDSA o retención Ley 29903, domiciliado (1/2) |

Reglas destacadas del `.rem`:

- No se informan los códigos de totales de la Tabla 22 (0100, 0200 … 0808): los calcula el PDT.
- Para descuentos (700s) y aportes del trabajador (601, 602, 605, 606, 608, 609, 611, 613–615, 617, 618, 801–811), solo cuenta el monto pagado o descontado.
- Los conceptos 0601, 0606, 0608 y 0609 exigen régimen SPP (Tabla 11: 21–25).
- Los conceptos 126 y 127 solo para microempresas inscritas en el REMYPE.
- El concepto 618 solo para CAS.

El campo a campo de las estructuras 7, 12, 19, 21, 22, 25, 27 y 28 está en `sources/texto/plame-anexo3/`.

## Archivos de T-Registro

Estructuras 1 a 6, 9 a 11, 13, 17, 23, 24 y 29 a 31: establecimientos, datos personales, datos del trabajador, periodos, derechohabientes, cuenta de abono y afiliación sindical. Detalle en `sources/texto/plame-anexo3/`. Pendiente transcribirlas en una ficha propia.

## Tablas paramétricas (30-11-2026)

37 hojas, convertidas en `sources/texto/plame-tablas-parametricas/`. Las clave para un motor de planillas:

| Tabla | Uso |
|---|---|
| 3 | Tipo de documento |
| 8 | Tipo de trabajador, pensionista o prestador |
| 11 | Régimen pensionario |
| 12 | Tipo de contrato |
| 21 | Tipo de suspensión (21 y 22 = subsidios EsSalud) |
| 22 | Ingresos, tributos y descuentos, con afectaciones a EsSalud, ONP, AFP, renta de 5.ª, etc. |
| 32 | Régimen de aseguramiento de salud |
| 33 | Régimen laboral |
| 36 | Entidad bancaria |

Deben versionarse en `reference-data/plame/` con la fecha de actualización de SUNAT.

## AFPnet (archivo de declaración de aportes)

Excel (columnas A–Q, sin las filas de título 1–3) o texto de ancho fijo, **141 posiciones** por línea:

| # | Campo | Posición (texto) | Formato | Valores |
|---|---|---|---|---|
| 1 | Secuencia | 1–5 | 9(5) | Correlativo |
| 2 | CUSPP | 6–17 | A(12) | Opcional |
| 3 | Tipo de documento | 18 | 9(1) | 0 DNI, 1 CE, 2 militar o policial, 3 libreta adolescente, 4 pasaporte, 6 PTP, 7 carné RREE, 8 cédula extranjero, 9 refugio, 10 CPP (no cabe en 1 dígito; **[NV]**) |
| 4 | Número de documento | 19–38 | A(20) | Conservar ceros a la izquierda |
| 5–7 | Apellido paterno, materno, nombres | 39–98 | A(20) c/u | |
| 8 | Relación laboral vigente en el mes | 99 | S/N | |
| 9 | Inicio de la RL en el mes | 100 | S/N | |
| 10 | Cese de la RL en el mes | 101 | S/N | |
| 11 | Excepción de aportar | 102 | A(1) | Blanco (aporta), L licencia, U subsidio EsSalud, J jubilado, I invalidez, P inicio después del cierre, O otro |
| 12 | Remuneración asegurable | 103–111 | 9(7).9(2) | Sin punto: 600.20 → `000060020` |
| 13 | Aporte voluntario con fin previsional | 112–120 | 9(7).9(2) | |
| 14 | Aporte voluntario sin fin previsional | 121–129 | 9(7).9(2) | |
| 15 | Aporte voluntario del empleador | 130–138 | 9(7).9(2) | |
| 16 | Tipo de trabajo | 139 | A(1) | N normal (por defecto), C construcción, M minería, P pesquería |
| 17 | AFP | 140–141 | A(2) | HA Hábitat, HO Horizonte, **NV Unión Vida**, IN Integra, PR Profuturo, RI Prima; vacío si se desconoce |

- Una línea por trabajador; solo se repite si en el mes tuvo varios tipos de trabajo.
- Si hay pesqueros, se presenta además un archivo de semanas contributivas.
- Los códigos **HO Horizonte** y **NV Unión Vida** son históricos: Unión Vida se fusionó con Prima en diciembre de 2006 (OCDE, nivel E) y Horizonte también fue absorbida. Hoy operan cuatro AFP (Habitat, Integra, Prima, Profuturo). Los códigos se conservan, probablemente para regularizaciones de periodos antiguos. **[INFERENCIA]**

## Implicancias para el ERP

- Un exportador por estructura, versionado por versión del PDT (aunque la 4.7 no cambió el formato) y capaz de regenerar periodos pasados para rectificar.
- Los conceptos de planilla del ERP se mapean a códigos de la Tabla 22; ese mapeo es configuración, no código.
- AFPnet usa **otra codificación de documentos** que SUNAT (DNI = 0 en AFPnet, 01 en PLAME): necesita una tabla de equivalencias.
- El maestro de AFP es una tabla con vigencia (incluye códigos históricos HO y NV); el código de AFP del trabajador viene de su afiliación.
- Datos personales de trabajadores: aplicar la Ley 29733 (acceso restringido, registro de accesos, pruebas solo con datos sintéticos).

## Casos de prueba (datos sintéticos)

1. `.rem` con concepto 0121 (remuneración básica) S/ 1 230,00 devengado y pagado → `01|12345678|0121|1230.00|1230.00`.
2. `.rem` con concepto 0608 a un trabajador ONP → el ERP lo bloquea.
3. `.snl` con 32 días → error (máximo 31).
4. AFPnet: remuneración 600,20 → `000060020` en posiciones 103–111; la línea mide 141.
5. AFPnet: trabajador con subsidio EsSalud todo el mes → excepción `U`.

## Preguntas abiertas para el especialista

- Codificación del tipo de documento 10 (CPP) en el formato de texto de AFPnet.
