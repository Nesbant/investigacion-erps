# PLE – Anexo N.° 3 "Tablas" (Libros electrónicos) y tablas del SIRE

Fecha de corte: 2026-12-08. Se descargaron y leyeron los archivos oficiales (PDF/XLS) directamente de sunat.gob.pe; donde se indica "verificado" es porque se leyó el texto del archivo, no un resumen.

## 1. URL oficial del Anexo 3 y fecha de su última versión

### Takeaway
SUNAT publica el Anexo 3 "Tablas" del PLE en dos archivos que no han cambiado desde 2015–2016: un PDF escaneado de la R.S. 169-2015/SUNAT y un XLS ("PLEAnexo3TABLASfinal.xls") guardado por última vez el 02/11/2015. No encontré en sunat.gob.pe una versión consolidada más reciente. Confianza: media-alta en las URL y fechas; media en que sean "lo vigente" sin cambios, porque SUNAT no publica un texto consolidado con historial.

### Cited Findings
- PDF oficial "ANEXO 3: TABLAS" (10 páginas, escaneado con OCR deficiente): https://www.sunat.gob.pe/legislacion/superin/2015/anexo3-rs169-2015.pdf. El servidor da `Last-Modified: 27 Feb 2016`. Verificado con descarga directa — [SUNAT](https://www.sunat.gob.pe/legislacion/superin/2015/anexo3-rs169-2015.pdf)
- XLS oficial con una hoja por tabla, en texto limpio: https://www.sunat.gob.pe/orientacion/amazon/ple/PLEAnexo3TABLASfinal.xls. Metadatos: Author SUNAT, "Last Saved" 02/11/2015; el servidor da `Last-Modified: 27 Feb 2016`. Es la mejor fuente para cargar los catálogos — [SUNAT](https://www.sunat.gob.pe/orientacion/amazon/ple/PLEAnexo3TABLASfinal.xls)
- Copia histórica del Anexo 3 de la R.S. 329-2010/SUNAT en SPIJ (versión antigua; solo sirve como referencia) — [SPIJ](https://spij.minjus.gob.pe/Graficos/Peru/2010/diciembre/23/R-329-2010-SUNAT-Anexo%203.pdf)
- Las rutas que se suelen adivinar (`anexo3-286-2015.pdf`, `anexoIII-286-2015.pdf`, `anexo3-042-2018.pdf`, etc.) dan 404. Lo probé con curl.
- La página de preguntas frecuentes del SLE en orientacion.sunat.gob.pe (node/1164) no enlaza el Anexo 3; solo enlaza la R.S. 195-2021 y un PDF de preguntas frecuentes de 2016 — [SUNAT Orientación](https://orientacion.sunat.gob.pe/node/1164)

### Inferences
- El Anexo 3 pertenece a la R.S. 286-2009/SUNAT (SLE-PLE). Las tablas se han reemplazado con resoluciones modificatorias; la R.S. 169-2015/SUNAT es la última que publicó el anexo completo.
- Para un ERP conviene tomar el XLS como fuente, porque el PDF tiene OCR ilegible en la tabla 10.

### Gaps
- No encontré una versión consolidada del Anexo 3 posterior a 2016 en sunat.gob.pe. Tampoco pude confirmar que no hubo modificaciones puntuales entre 2016 y 2026 en tablas distintas de la 13.
- No pude acceder al índice de resoluciones tributarias por año. El archivo `indices/indcor.htm` de 2024 solo lista resoluciones corporativas/internas.

## 2. Qué resolución modificó por última vez el Anexo 3 y qué cambió

### Takeaway
La última modificación documentada es la R.S. 042-2018/SUNAT. Cambió la **tabla 13 "Catálogo de existencias"** del Anexo 3 y las estructuras 3.7, 7.1, 12.1 y 13.1 del Anexo 2, para usar UNSPSC (OSCE/Naciones Unidas) o GTIN. La R.S. 108-2020/SUNAT postergó su vigencia y aprobó el PLE 5.2, utilizable desde el 01/01/2021. Las resoluciones de 2024–2026 que encontré no tocan el Anexo 3 del PLE: se refieren al SIRE y a los CPE.

### Cited Findings
- La R.S. 108-2020/SUNAT (27/06/2020) modifica la R.S. 042-2018/SUNAT "respecto a los códigos para identificar las existencias". Esa norma establece el uso opcional del UNSPSC o el GTIN en los registros de activos fijos, inventario permanente en unidades físicas e inventario permanente valorizado. El uso es obligatorio si el código se consignó en el CPE — [SUNAT R.S. 108-2020](https://www.sunat.gob.pe/legislacion/superin/2020/108-2020.pdf)
- El texto sustituido dice que se modifican las estructuras 3.7, 7.1, 12.1 y 13.1 "del anexo N.° 2 … y la tabla 13: 'Catálogo de existencias' del anexo N.° 3: 'Tablas' de la Resolución". También aprueba el PLE 5.2 "a disposición … desde el 1 de enero de 2021" — [SUNAT R.S. 108-2020](https://www.sunat.gob.pe/legislacion/superin/2020/108-2020.pdf)
- El anexo de la R.S. 042-2018 define el campo "Código de la existencia" con 16 dígitos: los 8 primeros son la clasificación UNSPSC (segmento, familia, clase, commodity) y los 8 últimos el ítem OSCE, o 00000000 si no existe. Agrega que "El Catálogo de Naciones Unidas es el mismo que se hace referencia en la Tabla 13" — [SUNAT anexo R.S. 042-2018](https://www.sunat.gob.pe/legislacion/superin/2018/anexo-042-2018.pdf)
- La R.S. 108-2020 también incorpora la anotación independiente del ICBPER en los registros de ventas y compras (Ley 30884) — [SUNAT R.S. 108-2020](https://www.sunat.gob.pe/legislacion/superin/2020/108-2020.pdf); [El Peruano](https://busquedas.elperuano.pe/dispositivo/NL/1869146-1)
- La R.S. 000125-2026/SUNAT (30/06/2026) no toca las tablas. Posterga del periodo junio 2026 al periodo **octubre 2026** la obligación SIRE para los principales contribuyentes con ingresos 2024 mayores a 2 300 UIT. Además permite seguir usando el SLE-PLE hasta el periodo setiembre 2026. Rige desde el 01/07/2026 — [SUNAT R.S. 000125-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000125-2026.pdf)

### Inferences
- La tabla 13 del XLS de 2015 todavía lista 1 = Naciones Unidas, 3 = GS1 (EAN-UCC) y 9 = Otros. El anexo II de la R.S. 042-2018 (texto sustituido por la 108-2020) trae la tabla 13 actualizada, pero no extraje su contenido exacto. Hay que leer `anexo-042-2018.pdf`, líneas cercanas a "TABLA 13", o el anexo de la 108-2020.

### Gaps
- No verifiqué el contenido final de la tabla 13 según la 042-2018/108-2020. Aparece en el anexo de la 042-2018, pero no lo transcribí.
- No hallé resoluciones de 2024–2026 que modifiquen el Anexo 3 del PLE. No encontrarlas no prueba que no existan.

## 3. Lista de tablas del Anexo 3 y códigos de las tablas 2 y 10

### Takeaway
El Anexo 3 tiene 29 tablas con numeración discontinua: faltan 7–9, 23–24, 26 y 29, que fueron derogadas o no existen. Las tablas 2 y 10 se transcriben abajo tal como están en el XLS oficial de 2015.

### Cited Findings
Fuente de todo este apartado: [XLS oficial SUNAT](https://www.sunat.gob.pe/orientacion/amazon/ple/PLEAnexo3TABLASfinal.xls), contrastado con el [PDF R.S. 169-2015](https://www.sunat.gob.pe/legislacion/superin/2015/anexo3-rs169-2015.pdf).

**Índice de tablas:**
1. Tipo de medio de pago (001–013, 101–108 comercio exterior, 999 otros)
2. Tipo de documento de identidad
3. Entidad financiera
4. Tipo de moneda (ISO 4217)
5. Tipo de existencia
6. Código de la unidad de medida
10. Tipo de comprobante de pago o documento
11. Código de la aduana: 30 códigos de 3 dígitos, por ejemplo 019 Tumbes, 118 Marítima del Callao, 235 Aérea del Callao, 172 Tacna y 965 Dependencia Postal de Salaverry
12. Tipo de operación (de inventarios): 01 Venta nacional … 38 Retiro por sustitución de bien siniestrado, 91–98 Otros 1–8 y 99 Otros
13. Catálogo de existencias: 1 Naciones Unidas, 3 GS1 (EAN-UCC), 9 Otros (versión 2015)
14. Método de valuación: 1 Promedio ponderado, 2 PEPS, 3 Existencias básicas, 4 Detallista, 5 Identificación específica, 9 Otros
15. Tipo de título (01–10, 99)
16. Tipo de acciones o participaciones (01–04)
17. Plan de cuentas: 01 PCGE, 02 PCG Revisado, 03–06 planes SBS, 07 Plan Contable Gubernamental, 99 Otros
18. Tipo de activo fijo: 1 No revaluado o revaluado sin efecto tributario, 2 Revaluado con efecto tributario
19. Estado del activo fijo: 1 En desuso, 2 Obsoletos, 9 Resto
20. Método de depreciación: 1 Línea recta, 2 Unidades producidas, 9 Otros
21. Código de agrupamiento del costo de producción valorizado anual: 1 Proceso productivo, 2 Línea de producción, 3 Producto, 4 Proyecto, 9 Otros
22. Catálogo de estados financieros: 01–08 "Superintendencia del Mercado de Valores" por sector (Diversas, Seguros, Bancos y Financieras, AFP, Agentes de intermediación, Fondos de inversión, Patrimonio en fideicomisos, ICLV) y 09 Otros
25. Convenios para evitar la doble tributación: 00 Ninguno, 01 Canadá, 02 Chile, 03 CAN, 04 Brasil, 05 México, 06 Corea, 07 Suiza, 08 Portugal, 09 Otros
27. Tipo de vinculación económica
28. Patrimonio neto (códigos de cuentas del elemento 5)
30. Clasificación de los bienes y servicios adquiridos: 1 Mercadería, materia prima, suministro, envases y embalajes; 2 Activo fijo; 3 Otros activos; 4 Gastos de educación, recreación, salud, representación, capacitación, viaje, mantenimiento de vehículo y premios; 5 Otros gastos
31. Tipo de renta (no domiciliados): códigos 00–… con el artículo de la LIR y el código de renta OCDE, por ejemplo 01 Arrendamiento de predios (art. 9 a), OCDE 06) y 04 Regalías (OCDE 12)
32. Modalidad del servicio prestado por el no domiciliado: 1 Íntegramente en Perú, 2 Parte en Perú, 3 Exclusivamente en el extranjero
33. Exoneraciones de operaciones de no domiciliados (art. 19 LIR)
34. Código de los rubros de los estados financieros: códigos alfanuméricos por sector y estado, por ejemplo Sector Diversas, Estado de Situación Financiera: 1D0109 Efectivo y equivalentes, 1D0106 Inventarios, 1D01ST Total activos corrientes, 1D020T Total de activos
35. Países: unos 270 registros con códigos de 4 dígitos que empiezan en 9001 (por ejemplo 9001 Bouvet Island, 9002 Côte d'Ivoire)

**Tabla 2 – Tipo de documento de identidad (PLE, versión 2015):**
0 Otros tipos de documentos · 1 DNI · 4 Carnet de extranjería · 6 RUC · 7 Pasaporte · A Cédula diplomática de identidad

**Tabla 10 – Tipo de comprobante de pago o documento (PLE, versión 2015):**
00 Otros · 01 Factura · 02 Recibo por honorarios · 03 Boleta de venta · 04 Liquidación de compra · 05 Boletos de transporte aéreo (regular de pasajeros) · 06 Carta de porte aéreo · 07 Nota de crédito · 08 Nota de débito · 09 Guía de remisión – Remitente · 10 Recibo por arrendamiento · 11 Póliza de Bolsas de Valores/Productos/agentes de intermediación · 12 Ticket o cinta de máquina registradora · 13 Documentos del sistema financiero, seguros y cooperativas (SBS) · 14 Recibo por servicios públicos · 15 Boletos de transporte terrestre urbano/ferroviario local · 16 Boletos de viaje de transporte nacional de pasajeros · 17 Documento de la Iglesia Católica por arrendamiento · 18 Documento de AFP · 19 Boleto o entrada a espectáculos públicos · 20 Comprobante de retención · 21 Conocimiento de embarque (carga marítima) · 22 Comprobante por operaciones no habituales · 23 Pólizas de adjudicación (remates) · 24 Certificado de pago de regalías (PERUPETRO) · 25 Documento de atribución · 26 Recibo por tarifa de uso de agua superficial (agrario) · 27 Seguro Complementario de Trabajo de Riesgo · 28 Documentos de servicios aeroportuarios (etiquetas autoadhesivas) · 29 Documentos de COFOPRI · 30 Documentos de empresas adquirentes (tarjetas de crédito/débito) · 31 Guía de remisión – Transportista · 32 Documentos de recaudadoras de la Garantía de Red Principal (Ley 27133) · 33 Manifiesto de pasajeros · 34 Documento del operador · 35 Documento del partícipe · 36 Recibo de distribución de gas natural · 37 Documentos de revisiones técnicas vehiculares · 40 Comprobante de percepción · 41 Comprobante de percepción – Venta interna · 42 Documentos de adquirientes (tarjetas emitidas por ellas mismas) · 43 Boletos de aviación comercial no regular · 44 Billetes de lotería, rifas y apuestas · 45 Documentos de centros educativos y culturales (actividades no gravadas) · 46 Formulario de declaración-pago o boleta de pago de tributos internos · 48 Comprobante de operaciones – Ley 29972 · 49 Constancia de depósito – IVAP (Ley 28211) · 50 DUA – Importación definitiva · 51 Póliza o DUI fraccionada · 52 Despacho simplificado – Importación simplificada · 53 Declaración de mensajería o courier · 54 Liquidación de cobranza · 55 BVME para transporte ferroviario de pasajeros · 56 Comprobante de pago SEAE · 87 Nota de crédito especial · 88 Nota de débito especial · 89 Nota de ajuste de operaciones – Ley 29972 · 91 Comprobante de no domiciliado · 96 Exceso de crédito fiscal por retiro de bienes · 97 Nota de crédito – No domiciliado · 98 Nota de débito – No domiciliado

### Inferences
- En la tabla 10 del PLE de 2015 **no existe el código 99** ni los códigos 38, 39, 47, 57–86, 90, 92–95. No encontré evidencia oficial de un código 99 en el PLE ni en el SIRE.
- La tabla 12 del PLE es de tipo de operación de inventarios (kárdex), no el "tipo de operación" del CPE (Catálogo 51, por ejemplo 0101 o 0112).

### Gaps
- No transcribí completas las tablas 3, 4, 5, 6, 27, 28, 31, 33, 34 y 35; están en el XLS.
- La tabla 22 del XLS dice "Superintendencia del Mercado de Valores" en todas las filas 01–08. Lo transcribí tal cual; no verifiqué si SUNAT corrigió esa redacción después.

## 4. ¿El SIRE usa las mismas tablas? Cambios 2024–2026 y relación con los catálogos CPE 01 y 06

### Takeaway
El SIRE **no usa el Anexo 3 del PLE**. Tiene su propio "Anexo N.° 1 – Tablas", con otra numeración. Su contenido proviene de las tablas del PLE con ampliaciones:
- Tabla 1 (tipo de documento de identidad) agrega B, C, D, E, F y G.
- Tabla 3 (tipo de comprobante) agrega columnas de validación de serie y número, e incluye por ejemplo el código 64.

La R.S. 112-2021 creó el anexo; la R.S. 040-2022 lo amplió con las tablas del RCE (tablas 11 a 23) y la R.S. 000138-2023 lo modificó. Confianza: alta en la estructura; media en el detalle de los códigos nuevos.

### Cited Findings
- Anexo N.° 1 de la R.S. 112-2021/SUNAT (RVIE), "ANEXO N.º 1 – TABLAS":
  - Tabla 1 Tipo de documento de identidad; Tabla 2 Tipo de moneda; Tabla 3 Tipo de comprobante de pago o documento; Tabla 4 Código de la aduana.
  - Tabla 5 Reglas generales del RVIE; Tabla 6 Estructuras del RVIE; Tabla 7 Código de anotación de registro (CAR); Tabla 8 Procedimiento para ajustes posteriores.
  - Tabla 9 Estado de validez del CP; Tabla 10 Tipo de medio de pago.
  
  — [SUNAT anexo R.S. 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf)
- La tabla 1 del SIRE (R.S. 112-2021) tiene estos códigos: 0 Doc. trib. no dom. sin RUC · 1 DNI · 4 Carnet de extranjería · 6 RUC · 7 Pasaporte · A Cédula diplomática · B Documento de identidad del país de residencia (no domiciliado) · C Tax Identification Number (TIN) · D Identification Number (IN) · E Tarjeta Andina de Migración · F Permiso Temporal de Permanencia (PTP) — [SUNAT anexo R.S. 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf)
- La R.S. 000138-2023/SUNAT (27/06/2023), que modifica las R.S. 112-2021 y 040-2022, agrega en la tabla 1 el código **G – Salvoconducto** y sustituye parcialmente la tabla 3 (por ejemplo, la validación de serie de la liquidación de compra) y las tablas 5 y 8 — [SUNAT anexo I R.S. 138-2023](https://www.sunat.gob.pe/legislacion/superin/2023/anexoI-000138-2023.pdf); [R.S. 138-2023](https://www.sunat.gob.pe/legislacion/superin/2023/000138-2023.pdf)
- La tabla 3 del SIRE (RVIE) incluye para cada código las columnas "Información de la propuesta", "Información del archivo plano que complementa la propuesta" y las longitudes y validaciones de serie y número. Uno de los códigos listados es el 64, un servicio vinculado al transporte aéreo (oxígeno en vuelo, acompañamiento de menores), según un fragmento del texto. No pude leer bien su descripción por el layout del PDF — [SUNAT anexo R.S. 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf)
- La R.S. 040-2022/SUNAT (RCE) reemplaza el "Anexo 01 – Tablas" e incorpora, entre otras:
  - Tabla 11 Tipo de comprobante de pago o documento – RCE; Tabla 12 Reglas generales del RCE; Tabla 13 Estructuras del RCE; Tabla 14 Estado de validez – RCE; Tabla 15 Ajustes posteriores.
  - Tabla 16 Países; Tabla 17 Tipo de vinculación económica; Tabla 18 Convenios de doble tributación; Tabla 19 Tipo de renta; Tabla 20 Modalidad del servicio del no domiciliado; Tabla 21 Exoneraciones de no domiciliados.
  - Tabla 22 Inclusiones y exclusiones de la propuesta RCE; Tabla 23 Clasificación de bienes y servicios adquiridos.
  
  — [SUNAT anexo R.S. 040-2022](https://www.sunat.gob.pe/legislacion/superin/2022/anexo-040-2022.pdf); [R.S. 040-2022](https://www.sunat.gob.pe/legislacion/superin/2022/040-2022.pdf)
- La correspondencia entre numeraciones es: PLE tabla 2 → SIRE tabla 1; PLE tabla 4 → SIRE tabla 2; PLE tabla 10 → SIRE tabla 3 (RVIE) y tabla 11 (RCE); PLE tabla 11 → SIRE tabla 4; PLE tabla 1 → SIRE tabla 10; PLE tabla 35 → SIRE tabla 16; PLE tabla 27 → SIRE tabla 17; PLE tabla 25 → SIRE tabla 18; PLE tabla 31 → SIRE tabla 19; PLE tabla 32 → SIRE tabla 20; PLE tabla 33 → SIRE tabla 21; PLE tabla 30 → SIRE tabla 23. La armé comparando los títulos — [anexo 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf), [anexo 040-2022](https://www.sunat.gob.pe/legislacion/superin/2022/anexo-040-2022.pdf), [XLS PLE](https://www.sunat.gob.pe/orientacion/amazon/ple/PLEAnexo3TABLASfinal.xls)
- Cronograma SIRE: la R.S. 000125-2026 traslada a los principales contribuyentes con ingresos mayores a 2 300 UIT al periodo octubre 2026 — [SUNAT R.S. 000125-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000125-2026.pdf)
- Un buscador indicó que el anexo de la R.S. 000049-2026 (CPE) restringe en ciertos casos el tipo de comprobante a 01, 03, 12, 07 y 08 y menciona el tipo de operación 0112. Es un dato secundario: solo vi el resumen del buscador y no leí el archivo — [SUNAT anexo R.S. 000049-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000049-2026.pdf)

### Inferences
- Para un ERP en 2026 la referencia operativa de los registros de ventas y compras es la tabla del SIRE (Anexo 1 de la R.S. 112-2021 y la 040-2022, con sus modificatorias). El Anexo 3 del PLE sigue rigiendo para los demás libros que continúan en el PLE (Diario, Mayor, Inventarios y Balances, Activos Fijos, Kárdex), con las tablas 5, 6, 12, 13, 14, 17–22, 28 y 34.
- Los códigos de comprobante del PLE (tabla 10) y del SIRE (tablas 3 y 11) usan la misma codificación de 2 dígitos. Por mi conocimiento previo, sin verificar en esta sesión, coinciden con el Catálogo N.° 01 de los CPE para los códigos comunes (01, 03, 07, 08, 09, 12, 14, 20, 31, 40, etc.). Lo mismo aplica a la tabla 2/1 de documento de identidad y el Catálogo N.° 06 (0, 1, 4, 6, 7, A, B, C, D, E, F, G). El Catálogo 06 tiene además "-" (varios/ventas menores a S/ 700 con boleta), que no existe en el PLE.

### Gaps
- No verifiqué en esta sesión el texto oficial de los catálogos CPE 01 y 06 (cpe.sunat.gob.pe, "Anexo 8 – Catálogos"). La equivalencia y las diferencias (por ejemplo "-" o códigos exclusivos CPE como 71/72 para guías) quedan sin confirmar.
- No encontré resoluciones de 2024–2026 que agreguen códigos nuevos a la tabla 3/11 del SIRE ni a la tabla 10 del PLE. Tampoco hallé evidencia oficial de un código "99" de comprobante.
- No pude leer completa la descripción del código 64 del SIRE ni la lista final de la tabla 3 posterior a la R.S. 138-2023: el PDF es una tabla con columnas superpuestas.
- No revisé las resoluciones de 2024–2025 sobre SIRE (por ejemplo 000293-2024, 000217-2025 y 000392-2025, que aparecieron en el buscador) para descartar cambios en las tablas. Esa revisión queda pendiente.
