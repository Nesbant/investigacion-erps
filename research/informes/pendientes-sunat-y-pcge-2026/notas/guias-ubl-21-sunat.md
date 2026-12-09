# Guías de elaboración XML UBL 2.1 de SUNAT: inventario y cambios 2026

Fecha de corte: 2026-12-08. Limitación importante: `cpe.sunat.gob.pe` respondió **HTTP 403** a todas las descargas automáticas (WebFetch y curl), tanto en la landing como en la portada. Las URLs de ese dominio salen de la página espejo `orientacion.sunat.gob.pe/11-guias-y-manuales` y de resultados de búsqueda; **no se abrieron los PDF**. Las normas de `www.sunat.gob.pe/legislacion/...` sí se descargaron y leyeron completas.

## 1. URLs oficiales de cada guía PDF y del anexo de catálogos

### Takeaway
Las guías UBL 2.1 "oficiales" son 4 PDF (factura, boleta, NC, ND) en `cpe.sunat.gob.pe/sites/default/files/inline-files/...`. No hay guía UBL 2.1 para resumen diario ni comunicación de baja. El catálogo de códigos no es una guía aparte: es el **Anexo N.° 8 de la RS 097-2012/SUNAT**, modificado por resoluciones posteriores. La última modificación localizada es el Anexo IX de la RS 000048-2026.

### Cited Findings
Guías UBL 2.1 (según la página de orientación; confianza media, porque no se pudo abrir cpe.sunat.gob.pe):
- Factura 2.1: `http://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bfactura%2Bversion%202-1%2B1%2B0%20%282%29_0.pdf`. Los buscadores indexan una variante con el sufijo `_0%20%282%29.pdf`. — [Orientación SUNAT, 11-guias-y-manuales](https://orientacion.sunat.gob.pe/11-guias-y-manuales); [variante indexada](https://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bfactura%2Bversion%202-1%2B1%2B0%20%282%29_0%20%282%29.pdf)
- Boleta 2.1: `http://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bboleta%2Bversion%202-1%2B1%2B0_0_0.pdf`. Variante indexada: `..._0_0_0%20%282%29.pdf`. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales); [variante](https://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bboleta%2Bversion%202-1%2B1%2B0_0_0%20%282%29.pdf)
- Nota de crédito 2.1: `http://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bnota%20de%20cr%C3%A9dito%2Bversion%202-1%2B1%2B0_0_0.pdf` — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)
- Nota de débito 2.1: `http://cpe.sunat.gob.pe/sites/default/files/inline-images/Guia%2BXML%2BNota%20de%20D%C3%A9bito%2Bversion%202-1%2B1%2B0_0.pdf`. Ojo: está en la carpeta `inline-images`. Variante indexada: `inline-files/guia%2Bxml%2Bnota%20de%20d%C3%A9bito%2Bversion%202-1%2B1%2B0_0_0%20%282%29.pdf`. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales); [variante](https://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bnota%20de%20d%C3%A9bito%2Bversion%202-1%2B1%2B0_0_0%20%282%29.pdf)

Guías UBL 2.0 (la página las marca "Vigencia hasta el 30.06.2019"):
- Factura, boleta, NC y ND 2.0 (`gu%C3%ADa%20xml%20para%20factura%20electr%C3%B3nica%20%28ubl%202.0%29_0.pdf`, etc.) y **Resumen diario de boletas y notas 2.0**: `http://cpe.sunat.gob.pe/sites/default/files/inline-files/GUIA_Resumen_de_Boletas_11-01-2018%20%282%29_2_0.pdf` (fecha 11-01-2018 tomada del nombre del archivo). — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)

Otros documentos técnicos:
- Página general de archivos de validación, XSD y XSL: `http://cpe.sunat.gob.pe/informacion_general/operador_servicios_electronicos`. Las reglas de validación están en `https://cpe.sunat.gob.pe/node/88#item-1` y los XSL en `#item-3`, según la documentación de Greenter. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales); [Greenter F001-1, validation.md](https://github.com/thegreenter/F001-1/blob/master/website/docs/validation.md)
- XSD UBL 2.1 de SUNAT: `https://cpe.sunat.gob.pe/sites/default/files/inline-files/2.1.zip` — [Greenter F001-1](https://github.com/thegreenter/F001-1/blob/master/website/docs/validation.md)
- Manual del programador (SEE del contribuyente): `https://cpe.sunat.gob.pe/sites/default/files/inline-files/manual_programador%20%281%29.pdf` — [resultado de búsqueda](https://cpe.sunat.gob.pe/sites/default/files/inline-files/manual_programador%20%281%29.pdf)
- GRE por REST: "Manual de Servicios GRE" (actualizado el 04/10/2022) en `https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual_Servicios_GRE (1).pdf` y "Manual URL – GRE" (25/10/2022), además de un validador de XML para GRE. Autenticación OAuth con client_id y client_secret generados en el menú SOL. — [Manual Servicios GRE](https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual_Servicios_GRE%20(1).pdf); página GRE [cpe.sunat.gob.pe/node/116](https://cpe.sunat.gob.pe/node/116). Ambos datos vienen del resumen del buscador, no de una lectura directa.
- Percepción: "Guía XML Percepción v1.2" en `https://orientacion.sunat.gob.pe/sites/default/files/inline-files/Guia_XML_Percepcion_v1_2.pdf` — [resultado de búsqueda](https://orientacion.sunat.gob.pe/sites/default/files/inline-files/Guia_XML_Percepcion_v1_2.pdf)
- Anexos normativos (base legal de los campos UBL) de la RS 340-2017/SUNAT, en `https://www.sunat.gob.pe/sites/default/files/inline-files/`: `anexoV-340-2017.pdf` (catálogo de códigos), `anexoVIIa…VIId-340-2017.pdf` (estándar UBL 2.1 de factura, boleta, ND y NC) y `anexoVIa…VId-340-2017.pdf` (UBL 2.0). — [Orientación, 10-anexos](https://orientacion.sunat.gob.pe/10-anexos)
- Anexo de RS 000048-2026, que trae modificaciones vigentes desde 2027 de los anexos 1, 2, 3, 4, 5-A, 6, 8 (catálogos), 9 (UBL 2.0), 9-A (UBL 2.1), 10 (baja), 23, 24, 25 y 26: `https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf` (34 páginas, descargado y leído). — [Índice de RS 2026 de SUNAT](https://www.sunat.gob.pe/legislacion/superin/2026/indices/indcor.htm)
- Anexo de RS 000108-2026 (GRE): modifica el Anexo 8 (catálogos, entre ellos el N.° 20), el Anexo 12 (GRE remitente), el Anexo 13 (aspectos técnicos del servicio de recepción) y el Anexo 14 (estándar UBL 2.1 de la guía de remisión remitente y transportista, `DespatchAdvice`). URL: `https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000108-2026.pdf`. — [Índice RS 2026](https://www.sunat.gob.pe/legislacion/superin/2026/indices/indcor.htm)

### Inferences
- Para la implementación, las guías PDF de 2017 sirven de tutorial. La fuente normativa vigente es la combinación de los anexos de la RS 097-2012 (8, 9, 9-A, 10, 5-A), según su última modificación, con el Excel de reglas de validación.
- Los sufijos `_0`, `_0_0` y `(2)` de las URL de Drupal muestran que SUNAT ha resubido los archivos varias veces. Conviene tomar la URL del enlace vivo del portal y no fijarla en el código.

### Gaps
- No se pudo abrir ninguna URL de `cpe.sunat.gob.pe` (HTTP 403): no se confirmó que las URL sigan vivas, ni el número de versión ni la fecha que figuran dentro de cada PDF.
- No se encontró la URL directa de la guía o del anexo XML de **Retención**.
- No se encontró una URL directa del Excel de reglas de validación (está en `node/88`). Su nombre de archivo, según Greenter, es `Reglasdevalidacion-26.08.2026.xlsx`.

## 2. Versión o fecha de la actualización más reciente de cada guía (a diciembre de 2026)

### Takeaway
Las guías PDF UBL 2.1 siguen siendo la **versión 1.0 de 2017**: no hay indicios de que se hayan reeditado. Lo que sí cambia con frecuencia es el **Excel de reglas de validación**: la última versión es del 26/08/2026 y el Excel de la GRE es del 06/11/2026. También cambian los **anexos normativos**: RS 000048-2026, vigente desde el 01/01/2027, y RS 000108-2026, vigente desde el 01/06/2026.

### Cited Findings
- La guía de factura UBL 2.1 dice "Versión 1.0, Mayo 2017", según el extracto del PDF en el buscador (confianza media; no se abrió). — [PDF factura 2.1](https://cpe.sunat.gob.pe/sites/default/files/inline-files/guia%2Bxml%2Bfactura%2Bversion%202-1%2B1%2B0%20%282%29_0%20%282%29.pdf)
- Los nombres de archivo de las cuatro guías 2.1 contienen "version 2-1 1 0", es decir, UBL 2.1 y guía 1.0. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)
- Historial de reglas de validación en la página de orientación: 08/10/2017 (2.0), 19/01/2018, 14/03/2018 (2.1), 05/06/2018 y 30/06/2018 ("Ajustes al 30/06/2018"). Esa página está desactualizada. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)
- Excel "Reglas de validación" publicado por SUNAT el **26/08/2026**: 18 hojas, entre ellas Factura2_0, Boleta2_0, NotaCredito2_0, NotaDebito2_0, "Resumen Diario1_1", "Comunicación de Baja1_0", Percepciones1_0, Retenciones1_0, "Resumen de reversiones1_0", LiquidacionCompra2_0, DAE-SEAE, DOAE-Atribución, DAE-Adquirente2_0, DAE-Operador2_0, CDR-OSE y Firma. Tiene 2 077 códigos de retorno, 45 catálogos y 562 entradas del control de cambios. El README habla de 3 992 reglas y el manifest de 3 977: hay una discrepancia interna en la fuente. — [thegreenter/reglas-validacion-sunat, CHANGELOG](https://github.com/thegreenter/reglas-validacion-sunat/blob/main/CHANGELOG.md); [manifest.json](https://github.com/thegreenter/reglas-validacion-sunat/blob/main/datos/manifest.json)
- Excel "Validaciones GRE" publicado el **06/11/2026** (`ValidacionesGREv20261106_publicacion_v1.0.xlsx`): hojas General, Guía-Remitente2_0 y Guía-Transportista2_0, con 801 reglas y el catálogo D-37. — [CHANGELOG](https://github.com/thegreenter/reglas-validacion-sunat/blob/main/CHANGELOG.md)
- Manual de Servicios GRE (REST): 04/10/2022. Manual URL GRE: 25/10/2022. — [resumen del buscador sobre cpe.sunat.gob.pe/node/116](https://cpe.sunat.gob.pe/node/116)
- Guía XML de Percepción: v1.2 (solo se sabe por el nombre del archivo). — [PDF](https://orientacion.sunat.gob.pe/sites/default/files/inline-files/Guia_XML_Percepcion_v1_2.pdf)

### Inferences
- Para cualquier ERP nuevo conviene tomar el Excel de reglas de validación (26/08/2026 o posterior) como especificación viva y las guías PDF de 2017 solo como referencia estructural. Las guías no reflejan los catálogos ni las validaciones posteriores a 2018.

### Gaps
- Fechas internas de las guías de boleta, NC y ND 2.1: no verificadas por el 403.
- Faltan la fecha y la versión vigentes del manual REST de GRE en 2026: no se sabe si se actualizó después de 2022.
- La fecha de publicación del Excel proviene de un repositorio de terceros (Greenter) creado el 05/12/2026, no de SUNAT. La fuente es secundaria, aunque conserva el Excel original con su hash sha256.

## 3. Qué documentos siguen en UBL 2.0 y cuáles en 2.1

### Takeaway
Factura, boleta, NC, ND, liquidación de compra, GRE, DAE-SEAE y DOAE usan **UBL 2.1**. El **resumen diario** (`SummaryDocuments`), la **comunicación de baja** (`VoidedDocuments`), el resumen de reversiones, la **percepción** y la **retención** siguen con **UBL 2.0 o esquemas propios de SUNAT**. Ni siquiera la RS 000048-2026 los migra.

### Cited Findings
- El anexo de la RS 000048-2026 mantiene un "Anexo N.° 9: Estándar UBL 2.0", que contiene el tag `/SummaryDocuments/sac:SummaryDocumentsLine/...` del resumen diario, y un "Anexo N.° 9-A: Estándar UBL 2.1" con factura, boleta, NC y ND (`/Invoice/cbc:UBLVersionID = "2.1"`). — [anexo-000048-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf)
- En el Anexo 10 modificado, la comunicación de baja remite a las validaciones del "inciso f) del Anexo N.° 9" (UBL 2.0). Las bajas de boletas y de sus notas solo se hacen mediante el resumen diario (Anexo 5-A). — [anexo-000048-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf)
- En el control de cambios del Excel, las entradas de resumen diario, comunicación de baja, resumen de reversiones y percepción figuran con `versionUbl 2.0`; las de NC, ND, DAE-SEAE y DOAE, con 2.1. Los nombres de hoja indican la versión del documento SUNAT ("Resumen Diario1_1", "Comunicación de Baja1_0", "Percepciones1_0", "Retenciones1_0"). — [control-cambios.json](https://github.com/thegreenter/reglas-validacion-sunat/blob/main/datos/control-cambios.json)
- El Anexo 14 (RS 000108-2026) define el "Estándar UBL 2.1 Guía de remisión remitente / transportista" sobre `DespatchAdvice`. — [anexo-000108-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000108-2026.pdf)
- UBL 2.0 para factura y boleta: la página de orientación indica "Vigencia hasta el 30.06.2019". Según un resumen del buscador, la RS 133-2019 habría permitido seguir con 2.0 a ciertos emisores anteriores al 01/10/2018 (confianza baja, no verificado en el texto). — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)

### Inferences
- En un ERP, el generador XML necesita dos familias de plantillas: UBL 2.1 (Invoice, CreditNote, DebitNote, DespatchAdvice) y UBL 2.0 con extensiones SUNAT (SummaryDocuments, VoidedDocuments, Perception, Retention). Así lo hacen también Greenter y OpenUBL.

### Gaps
- No se verificó en el texto de la RS 133-2019 la excepción para seguir emitiendo en UBL 2.0.

## 4. Ejemplos XML oficiales de SUNAT

### Takeaway
No se encontró un paquete oficial y actual de "ejemplos XML" de SUNAT. Lo que SUNAT publica en la práctica son los XSD (`2.1.zip`), los XSL de validación y el facturador **SFS**, que trae XSL y catálogos en `sunat_archivos\sfs\VALI\commons`. Las guías PDF de 2017 incluyen fragmentos XML. Los ejemplos completos que circulan son de terceros.

### Cited Findings
- XSD UBL 2.1 de SUNAT en `cpe.sunat.gob.pe/sites/default/files/inline-files/2.1.zip`. Los XSL de validación están en `node/88#item-3`, "pero no está completo". La versión completa viene en el SFS (`sunat_archivos\sfs\VALI\commons\xsl\validation\2.X\ValidaExprRegFactura-2.0.1.xsl`). — [Greenter F001-1, validation.md](https://github.com/thegreenter/F001-1/blob/master/website/docs/validation.md)
- La página de orientación lista "Archivos XSL" y "Archivos XSD UBL 2.0 / 2.1", pero ningún paquete de ejemplos. — [Orientación](https://orientacion.sunat.gob.pe/11-guias-y-manuales)
- OpenUBL xhandler-rust trae ejemplos en `cli/examples` para Invoice, CreditNote, DebitNote, DespatchAdvice, Perception, Retention, SummaryDocuments, VoidedDocuments y Reversion. — [project-openubl/xhandler-rust](https://github.com/project-openubl/xhandler-rust)

### Inferences
- Para hacer pruebas, la combinación más fiable es XSD 2.1 de SUNAT + XSL del SFS + Excel de reglas. Los ejemplos de Greenter u OpenUBL sirven como fixtures.

### Gaps
- No se verificó si la página de GRE (`node/116`) o `node/88` publican hoy XML de ejemplo, por el 403.

## 5. Cómo referencian y versionan estas guías los proyectos open source

### Takeaway
Greenter, con el repositorio más activo (actividad hasta el 03/12/2026), toma como referencia el **Excel de reglas de validación** y los **XSL/XSD de SUNAT**, más que las guías PDF, y lo versiona por fecha de publicación de SUNAT. OpenUBL migró de xbuilder (Java) a **xhandler-rust**, que tiene bindings para Go, Python y Java. No se revisó la documentación de Nubefact ni de Efact.

### Cited Findings
- `thegreenter/reglas-validacion-sunat` (creado el 05/12/2026) convierte el Excel oficial a JSON, con un tag por fecha de publicación: `2026.08.26` para comprobantes y `2026.11.06` para la GRE. Avisa que "No es una publicación oficial… Ante cualquier diferencia vale el Excel". Guarda los Excel originales en `fuente/excel/`. — [README](https://github.com/thegreenter/reglas-validacion-sunat)
- El `cpe-validator` de Greenter cita como referencia "XSL 2.1" en `https://cpe.sunat.gob.pe/node/88#item-3`. — [greenter/packages/cpe-validator](https://github.com/thegreenter/greenter/tree/master/packages/cpe-validator)
- `thegreenter/xml` se describe como "Creación de XML según el estándar UBL 2.0, 2.1" (último push: 27/11/2026). Greenter también mantiene `thegreenter/gre-api` (cliente de la API REST de la GRE), `thegreenter/sunat-catalog` y `thegreenter/sunat-xsl-reglas`. — [GitHub thegreenter](https://github.com/thegreenter)
- Hoy el README de `project-openubl/xbuilder` corresponde a `xhandler-rust`: "Crea, firma y envía los comprobantes electrónicos (XML UBL) de la SUNAT". Para las guías de remisión pide `--client-id/--client-secret` y aclara que SUNAT no tiene beta para la GRE. Último push: 07/12/2026. — [project-openubl/xbuilder](https://github.com/project-openubl/xbuilder)

### Inferences
- El consenso práctico es que el Excel y los XSL mandan. Las guías PDF de 2017 están desactualizadas frente a los catálogos y validaciones de 2018 a 2026.

### Gaps
- No se revisó la documentación de Nubefact ni de Efact, para no pasar de las 15 llamadas.
- No se verificó qué versión del Excel o de los catálogos usa hoy el núcleo de Greenter (`thegreenter/greenter`) ni OpenUBL. Tampoco si ya implementan los documentos 25, 28 y 56.

## 6. Actualizaciones ligadas a RS 000048-2026 (cambios de 2027) y otras de 2026

### Takeaway
La **RS 000048-2026/SUNAT** (26/03/2026) crea el DAE-SEAE (tipo 56) y el DOAE o Documento de Atribución (tipo 25). También modifica los anexos técnicos 1-4, 5-A, 6, 8, 9, 9-A y 10, entre otros. La **RS 000143-2026** (29/07/2026) aplazó su vigencia al **01/01/2027**, y la designación de emisores al 01/04/2027. SUNAT no publicó nuevas guías PDF: los cambios están en el anexo normativo y en el Excel de reglas (versiones del 24/04, 24/07, 30/07 y 26/08/2026). Aparte, la **RS 000108-2026** (GRE) rige desde el 01/06/2026.

### Cited Findings
- RS 000048-2026/SUNAT, fechada en Lima el 26/03/2026, "Regula la emisión electrónica del documento autorizado emitido por servicios aeroportuarios… y del documento de atribución, designa emisores electrónicos…, modifica la normativa de ese sistema y otros". Aprueba los anexos 29 (DAE-SEAE) y 30 (DOAE) y modifica los anexos 1, 2, 3, 4, 5-A, 6, 8, 9, 9-A, 10, 23, 24, 25 y 26 de la RS 097-2012, los anexos B y C de la RS 117-2017 (SEE-OSE) y los anexos 1, 3 y 4 de la RS 206-2019. Deroga el ítem 5 del Catálogo 11 del Anexo 8. — [000048-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/000048-2026.pdf)
- RS 000143-2026/SUNAT (29/07/2026): "La presente resolución entra en vigor el 1 de enero de 2027, salvo los párrafos 4.3 y 4.4…, que entran en vigor el 1 de abril de 2027". Antes eran el 01/08/2026 y el 01/11/2026. — [000143-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/000143-2026.pdf)
- Cambios técnicos que trae el anexo de la RS 48-2026:
  - Catálogo 01 agrega "25 Documento de atribución" y "56 Comprobante de pago SEAE / DAE-SEAE".
  - Catálogo 10 (tipo de ND) agrega "13 Penalidades".
  - Catálogo 11 (resumen diario) agrega 06-09: gratuitas gravadas, exoneradas, inafectas y exportación.
  - Anexo 5-A (resumen diario) agrega el campo 9-A (nombre del adquirente) y el 16-A (sumatoria de tributos de operaciones gratuitas).
  - Anexo 6: la serie del nombre de archivo admite "C" para el DAE-SEAE y el correlativo del DAE-SEAE llega hasta 9 dígitos.
  - Anexo 10 (baja): series F, C o S y correlativo de hasta 9 dígitos para el DAE-SEAE.
  — [anexo-000048-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf)
- Control de cambios del Excel de reglas:
  - 24/04/2026: "RS N.° 000048-2026/SUNAT – Se agrega la hoja de DAE-Seae y DOAE-Atribución". En el resumen diario, se desagregan las operaciones gratuitas, se agrega la tasa del IGV y se agrega el nombre del adquirente (ERR-2022 queda como OBS hasta el 31/12/2026). En la NC y la ND se ajusta el documento que modifica para aceptar los tipos 28 y 56. En la liquidación de compra, el plazo de baja pasa de 7 a 5 días.
  - 24/07/2026: catálogo 25 "retorna a v14" y se retiran los catálogos 25.1, 25.2 y 25.3; nuevo listado de otros documentos (25, 28 y 56); código nuevo en el catálogo 54.
  - 30/07/2026: "Se posterga la entrada en vigencia del 01/08/2026 al 01/01/2027 de la implementación de los nuevos comprobantes".
  - 26/08/2026: precisión del ERR-3312 en percepción.
  — [control-cambios.json (copia del Excel SUNAT en Greenter)](https://github.com/thegreenter/reglas-validacion-sunat/blob/main/datos/control-cambios.json)
- RS 000108-2026/SUNAT (29/05/2026), vigente desde el 01/06/2026. Modifica los sujetos obligados a emitir la GRE remitente, incorpora un documento ligado al traslado de mercancía extranjera y crea nuevos supuestos de GRE por evento. Su anexo modifica el Anexo 8 (catálogo 20, motivos de traslado, por ejemplo "19") y los anexos 12, 13 y 14 (UBL 2.1 `DespatchAdvice`). Tiene fe de erratas. — [000108-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/000108-2026.pdf); [anexo-000108-2026.pdf](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000108-2026.pdf)
- Proyecto de RS (abril de 2026, comentarios hasta el 25/04/2026): los nuevos inscritos en el RUC del RMT, RER o régimen general serían emisores electrónicos desde la inscripción. — [Proyecto SUNAT abril 2026](https://www.sunat.gob.pe/legislacion/proyectos-ti/2026/abril/caratula.html). SUNAT anunció la designación desde la inscripción en el RUC — [gob.pe noticia](https://www.gob.pe/institucion/sunat/noticias/1398485-contribuyentes-seran-designados-como-emisores-electronicos-desde-que-se-inscriban-en-el-ruc) (no se leyó el contenido de la noticia).
- Fuentes secundarias: según Gestión, hay cambios en la emisión de NC y ND desde el 01/01/2027. Sovos considera que la norma "no introduce cambios sustantivos en la boleta". — [Gestión](https://gestion.pe/opinion/nuevas-reglas-para-la-emision-de-notas-de-credito-y-de-debito-noticia/); [Sovos](https://sovos.com/es/cambios-regulatorios/iva/peru-boleta-venta-electronica-rs-000048-2026-sunat/). El anexo oficial sí modifica el resumen diario de boletas (5-A) y el Anexo 2 (boleta), lo que matiza la lectura de Sovos.

### Inferences
- Para un ERP que emita desde el 01/01/2027 hay que contemplar:
  - Los nuevos códigos de catálogo: 01 (25, 56), 10 (13) y 11 (06-09).
  - El resumen diario con gratuitas desagregadas, tasa de IGV y nombre del adquirente.
  - Las NC y ND que referencian los documentos 28 y 56.
  - El ERR-2022 del resumen diario, que pasará de OBS a error desde el 01/01/2027 (inferido de "OBS hasta el 31/12/2026").
- Las guías PDF de 2017 no recogen nada de esto.

### Gaps
- No se leyó el texto completo de los anexos III-VII (factura, boleta, NC, ND) del anexo de la RS 48-2026. Solo se revisaron los encabezados y los anexos 5-A, 6, 8 y 10.
- No se verificó la RS 000125-2026, que Edicom menciona como aplazamiento a octubre de 2026.
- No se confirmó si SUNAT publicó en cpe.sunat.gob.pe un comunicado o una versión del Excel posterior al 26/08/2026 (por el 403).
