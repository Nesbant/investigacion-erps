# Datos de referencia peruanos y ecosistema open source para un ERP peruano (corte: 4 de diciembre de 2026)

Niveles de evidencia: **A** = fuente oficial (SUNAT, INEI, RENIEC, gob.pe), **B** = documentación o código de un ERP adoptado (Odoo), **C** = repositorio maduro o registro de paquetes, **E** = fuente secundaria o inferencia.
Las métricas de GitHub, Packagist, PyPI, npm y Maven se consultaron por API el 2026-12-04. Las cabeceras HTTP de las descargas de SUNAT se leyeron ese mismo día.

## 1. Catálogos SUNAT de CPE (Anexo 8): publicación oficial, versión vigente, formato y frecuencia

### Takeaway
Los catálogos de CPE siguen siendo el **Anexo N.° 8 de la RS 097-2012/SUNAT y sus modificatorias**. Las resoluciones de 2026 los siguen citando por número (01, 51, 55…). En la práctica, la versión vigente y descargable está en los **Excel de "Reglas de validación"** que publica cpe.sunat.gob.pe. A diciembre de 2026, la versión más reciente es la del **26.08.2026 para CPE** y la del **06.11.2026 para la GRE**. No hay JSON oficial. El portal cpe.sunat.gob.pe está detrás de un desafío de Cloudflare que bloquea la descarga automatizada.

### Cited Findings
- (A) Las resoluciones de SUNAT de 2026 siguen remitiendo al "catálogo N.° 01 del Anexo N.° 8 de la RS 097-2012/SUNAT" (tipo de documento, p. ej. código '25'), al catálogo 51 (tipo de operación) y al catálogo 55 (código de identificación del concepto tributario, p. ej. 3001 detracción de recursos hidrobiológicos). — [Anexo RS 000033-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000033-2026.pdf); [Anexo RS 000048-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf); [Anexo RS 000049-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000049-2026.pdf)
- (A) Hay una RS 108-2026 publicada en cpe.sunat.gob.pe (carpeta de archivos 2026-06) y su anexo en sunat.gob.pe. No pude leer su contenido: el portal CPE devolvió 403. — [RS 108-2026 en cpe.sunat](https://cpe.sunat.gob.pe/sites/default/files/2026-06/Resoluci%C3%B3n%20de%20Superintendencia%20108-2026_0.PDF); [Anexo 000108-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000108-2026.pdf)
- (A) El Anexo 8 de 2017 trae el juego completo de catálogos: el catálogo 05 (tipos de tributo) rige para UBL 2.1, y los catálogos 51–58 se usan con UBL 2.1. — [Anexo VII RS 117-2017](https://www.sunat.gob.pe/legislacion/superin/2017/anexoIX-117-2017.pdf); [Anexo E RS 245-2017](https://www.sunat.gob.pe/legislacion/superin/2017/anexoE-245-2017.pdf)
- (A) Según la página "Código de producto" de cpe.sunat.gob.pe (modificada el 13/07/2026), los CPE en UBL 2.1 pueden usar el Código de Producto SUNAT o un código GS1, y el código de producto SUNAT no es requisito mínimo en facturas ni boletas. — [cpe.sunat.gob.pe/informacion_general/codigoproducto](https://cpe.sunat.gob.pe/informacion_general/codigoproducto)
- (C) `greenter/sunat-catalog` v1.0.0 (2026-12-02, MIT) genera los catálogos y códigos de retorno **a partir de los Excel de validaciones de SUNAT**. Declara como fuente "Reglas de validación de los comprobantes electrónicos **26.08.2026**" (41 catálogos, 2077 códigos de retorno) y "Validaciones de la guía de remisión electrónica **06.11.2026**" (14 catálogos, 2040 códigos). Advierte que "un mismo catálogo puede tener contenido distinto en cada fuente". — [thegreenter/sunat-catalog README](https://github.com/thegreenter/sunat-catalog)
- (C) Contenido de los catálogos según ese mismo Excel:
  - 01 tipo de documento: 41 códigos.
  - 02 monedas: referencia ISO 4217.
  - 03 unidades de medida: referencia **UN/ECE Recommendation 20 Rev. 13**.
  - 04 países: ISO 3166-1.
  - 05 tributos: 10 códigos.
  - 06 documento de identidad: 13 códigos.
  - 07 afectación del IGV: 19 códigos.
  - 09 notas de crédito: 13 códigos.
  - 10 notas de débito: 6 códigos.
  - 13 ubigeo: referencia al "Catálogo de ubigeos del INEI".
  - 17 tipo de operación: 20 códigos.
  - 20 motivo de traslado: 13 códigos.
  - 22 percepciones / 23 retenciones.
  - 25 producto SUNAT: referencia UNSPSC v14_0801.

  El repositorio tiene archivos para los catálogos 01–27, 51–61 y 63–65 (CPE) y 01, 03, 06, 13, 18, 20, 25, 52, 55, 61, 63, 64 y uno "D-37" (GRE). No hay archivo para el catálogo 62. — [thegreenter/sunat-catalog](https://github.com/thegreenter/sunat-catalog)
- (E) Comprobado el 2026-12-04: `cpe.sunat.gob.pe/informacion_general/catalogos` y `cpe.sunat.gob.pe/node/122` responden HTTP 403 con una página "Just a moment… Enable JavaScript and cookies" (desafío gestionado de Cloudflare). — prueba propia con curl.

### Inferences
- La fuente operativa para sincronizar catálogos son los **Excel de reglas de validación** (CPE y GRE), no el PDF del Anexo 8, que solo se reedita cuando sale una RS. Cambian varias veces al año: entre las versiones de agosto y noviembre de 2026 hubo actualizaciones en CPE y en GRE. Conviene versionar el catálogo con la fecha del Excel.
- Hay que modelar el catálogo **por fuente (CPE/GRE)** y no como una tabla global. Greenter documenta que el contenido difiere.
- Como Cloudflare bloquea el acceso automatizado, la descarga tiene que ser manual o semiautomática y quedar registrada en el repositorio, por ejemplo como fixtures versionados.
- Tablas que vienen de estándares externos (catálogos 02, 03, 04 y 25: ISO 4217, UN/ECE Rec 20, ISO 3166, UNSPSC): conviene cargarlas desde la fuente del estándar y filtrarlas con el Excel de SUNAT.

### Gaps
- No pude abrir cpe.sunat.gob.pe (403), así que no confirmé el nombre exacto de los archivos Excel, su URL ni el historial de versiones oficial. La fecha 26.08.2026 / 06.11.2026 viene de Greenter (C), no de SUNAT.
- No verifiqué qué cambia la RS 108-2026 ni si toca catálogos.
- No hay evidencia de un formato JSON o CSV oficial de los catálogos.
- No confirmé si el "catálogo 62" de la pregunta existe en la versión vigente. Greenter salta del 61 al 63.

## 2. Tablas del PLE / SIRE (Anexo 3 de libros electrónicos)

### Takeaway
No encontré una página oficial que publique hoy el "Anexo 3 – Tablas" del PLE como archivo descargable estructurado. Las tablas están en PDF dentro de las resoluciones del PLE, y su numeración cambia entre resoluciones (en el PLE, tipo de comprobante = tabla 10; en el registro de 2021, tabla 3 del Anexo 1). SUNAT publica un documento de "Control de versiones del PLE". Para SIRE hay anexos propios en resoluciones de 2023 a 2026.

### Cited Findings
- (A) En el PLE, el tipo de comprobante se valida "con parámetro tabla 10". — [Anexo D RS 357-2015](https://www.sunat.gob.pe/legislacion/superin/2015/anexoD-357-2015.pdf)
- (A) En una resolución de 2021 sobre registros electrónicos, el tipo de comprobante figura en la "Tabla 3 del Anexo N.° 1", con otra numeración. — [Anexo RS 026-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-026-2021.pdf); [Anexo RS 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf)
- (A) SUNAT publica un PDF de control de versiones del PLE. — [Control de versiones del PLE](https://emprender.sunat.gob.pe/sites/default/files/inline-files/Control%20de%20versiones%20del%20PLE_0.pdf)
- (A) Anexos con estructuras para SIRE y registros: — [Anexo III RS 000138-2023](https://www.sunat.gob.pe/legislacion/superin/2023/anexoIII-000138-2023.pdf); [Charla SIRE (2024)](https://charlas.sunat.gob.pe/sites/default/files/2024-09/SIRE.pdf)
- (C/E) Ecosistema open source de PLE y SIRE: es muy escaso y poco adoptado.
  - [HectorWatanabe/sunat-ple](https://github.com/HectorWatanabe/sunat-ple): PHP, MIT, 0★, último push 2026-07-01.
  - [martinezint/odoo18-peru-localization](https://github.com/martinezint/odoo18-peru-localization): Python, AGPL-3.0, 3★, 2026-05-19.
  - [SwodLore/API-SIRE](https://github.com/SwodLore/API-SIRE): Go, sin licencia, 4★, 2025-12.
  - [yefrinoscar/sunat-sire](https://github.com/yefrinoscar/sunat-sire): TS, sin licencia, 1★, 2026-08.
  - [ruizsanchezmonica/sunat-pysire](https://github.com/ruizsanchezmonica/sunat-pysire): GPL-3.0, 1★, 2026-06.
  - [contaperu/contaperu](https://github.com/contaperu/contaperu): Python, MIT, 7★, ~3 contribuidores, release v16.2.0 del 2026-11-27, publicado en PyPI como `contaperu` 16.2.0, copyright "Global Procesos AI S.A.C.". Tiene carpetas `tests`, `estandar` y `REFERENCIAS.md`.

  — consulta a la API de GitHub y PyPI, 2026-12-04

### Inferences
- Lo práctico es transcribir las tablas del PLE/SIRE a datos versionados propios, con la resolución de origen en cada tabla. No conviene depender de una librería: ninguna supera los 10★ ni tiene adopción visible.
- La numeración de tablas no es estable entre PLE y SIRE. Conviene una clave compuesta (régimen + n.° de tabla + versión).

### Gaps
- No pude ubicar ni verificar la lista vigente de las "tablas 1–36" del Anexo 3, ni si SIRE las reemplazó del todo para el RVIE y el RCE. La página del PLE en sunat.gob.pe no apareció en las búsquedas.
- No encontré la frecuencia de actualización de esas tablas.

## 3. Ubigeo: INEI vs RENIEC, fuente oficial y catálogo exigido en CPE/GRE

### Takeaway
SUNAT exige en CPE y GRE el **ubigeo del INEI**: el catálogo 13 dice literalmente "Catálogo de ubigeos del INEI". Odoo 19 trae el ubigeo como CSV de unos 1 875 distritos con código de 6 dígitos. No conseguí una fuente oficial que documente la codificación de RENIEC frente a la del INEI.

### Cited Findings
- (A) El catálogo 13 "Ubicación geográfica" indica que se use el catálogo de ubigeos del INEI. — [Anexo D RS 357-2015](https://www.sunat.gob.pe/legislacion/superin/2015/anexoD-357-2015.pdf); confirmado en el Excel 2026 según [thegreenter/sunat-catalog](https://github.com/thegreenter/sunat-catalog) (C)
- (A) SUNAT usa el ubigeo INEI con corte por año. Por ejemplo, su listado de distritos sin oficina toma los "códigos de Ubicación Geográfica del INEI al 2022". — [Distritos sin oficina (SUNAT)](https://orientacion.sunat.gob.pe/sites/default/files/inline-files/Distritos_Sin_Oficina.pdf)
- (A) El padrón reducido del RUC trae el campo **Ubigeo** del domicilio fiscal y de los locales anexos. — [Orientación SUNAT – Padrón reducido](https://orientacion.sunat.gob.pe/padron-reducido-del-ruc-para-descarga)
- (B) Odoo 19 (`l10n_pe` v3.1, LGPL-3, autores Vauxoo y Odoo S.A.) incluye `data/res.city.csv` y `data/l10n_pe.res.city.district.csv`. Este último tiene 1 875 filas de datos con código de 6 dígitos (p. ej. `010101` Chachapoyas). — [odoo/odoo 19.0 addons/l10n_pe](https://github.com/odoo/odoo/tree/19.0/addons/l10n_pe)
- (C/E) Repositorios de ubigeo:
  - [ernestorivero/Ubigeo-Peru](https://github.com/ernestorivero/Ubigeo-Peru): 152★, sin licencia, último push 2019.
  - [jmcastagnetto/ubigeo-peru-aumentado](https://github.com/jmcastagnetto/ubigeo-peru-aumentado): R, MIT, 65★, 2022.
  - [CONCYTEC/ubigeo-peru](https://github.com/CONCYTEC/ubigeo-peru): 48★, 2021.
  - [RitchieRD/ubigeos-peru-data](https://github.com/RitchieRD/ubigeos-peru-data): CC0, 2024.
  - [MichaelSuarez0/ubigeos_peru](https://github.com/MichaelSuarez0/ubigeos_peru): Python, MIT, 10★, 2026-11-20.

  — API de GitHub, 2026-12-04

### Inferences
- (E) Por conocimiento general, no verificado aquí: RENIEC usa su propia codificación de ubigeo en el DNI, que difiere de la del INEI en varios departamentos. Un ERP debería guardar el ubigeo INEI como clave y, si integra datos de RENIEC, mantener una tabla de equivalencias.
- Los cambios de demarcación (distritos nuevos) obligan a versionar la tabla. El dataset de Odoo es un buen punto de partida, pero hay que contrastarlo con el INEI.

### Gaps
- No encontré la URL oficial vigente de descarga del ubigeo INEI (xls/csv) ni su fecha de última versión. Tampoco encontré un documento oficial que compare RENIEC con INEI.
- No verifiqué si `ubigeo-peru-aumentado` incluye la columna RENIEC.
- No verifiqué qué campos de ubigeo exige la GRE (punto de partida y llegada) en las reglas del 06.11.2026.

## 4. CIIU Rev. 4 (INEI) y actividad económica en el RUC

### Takeaway
El RUC registra la actividad económica en **CIIU Rev. 4**, con una actividad principal y hasta dos secundarias. SUNAT ofrece un listado descargable y un buscador, y el INEI tiene su propio buscador CIIU Rev. 4 en gob.pe. La base legal que cita SUNAT para la actualización es la **RS 304-2024/SUNAT**.

### Cited Findings
- (A) La página de SUNAT "Actualización de actividad económica" cita como base legal la RS N.° 304-2024/SUNAT. — [Orientación SUNAT node/590](https://orientacion.sunat.gob.pe/node/590)
- (A) SUNAT ofrece la relación completa de CIIU Rev. 4 para descargar y un buscador por descripción o sección (según el fragmento de la búsqueda). — [Orientación SUNAT – Actualización de actividad económica](https://orientacion.sunat.gob.pe/3-actualizacion-de-actividad-economica)
- (A) El INEI publica en gob.pe el servicio "Conocer CIIU Revisión 4 de tu actividad económica". — [gob.pe/INEI CIIU Rev.4](https://www.gob.pe/institucion/inei/pages/20793-conocer-clasificacion-industrial-internacional-uniforme-ciiu-revision-4-de-tu-actividad-economica)
- (A) Una actividad principal y hasta dos secundarias. — [Guía Tributaria Aduanera NAF (SUNAT)](https://cultura.sunat.gob.pe/sites/default/files/Guia-Tributaria-Aduanera_NAF.pdf)
- (A) El reglamento de la Ley del RUC es la RS 210-2004/SUNAT, modificada entre otras por la RS 000130-2024/SUNAT. — [RS 210-2004](https://www.sunat.gob.pe/legislacion/superin/2004/210-2004.pdf); [RS 000130-2024](https://www.sunat.gob.pe/legislacion/superin/2024/000130-2024.pdf)

### Inferences
- La tabla CIIU Rev. 4 es estable: la revisión de la ONU no cambia desde 2008. Basta cargarla una vez. La actividad de cada contribuyente no viene en el padrón reducido, así que hay que consultarla aparte.

### Gaps
- No obtuve la URL directa ni el formato del archivo CIIU de SUNAT o del INEI.
- No confirmé si SUNAT usa una adaptación nacional de 5 dígitos ni qué resolución adoptó Rev. 4 en el RUC.

## 5. Padrón reducido del RUC, padrones de agentes y consulta RUC/DNI (oficial vs privada)

### Takeaway
El padrón reducido del RUC se descarga gratis de SUNAT, se actualiza **a diario** (la página decía "Actualizado al 04/12/2026") y pesa unos **396 MB comprimido**. Los padrones de agentes de retención y de buenos contribuyentes también se descargan como TXT zip, pero con fechas de modificación antiguas (feb-2026 y jul-2025). Para el DNI, el acceso oficial a RENIEC exige un convenio con tarifas. Los proveedores privados, como Decolecta/apis.net.pe, declaran que hacen **scraping** de fuentes oficiales, lo que trae riesgo contractual y de datos personales.

### Cited Findings
- (A) Página oficial: "Padrón Reducido (Actualizado al 04/12/2026)". Enlaces: `http://www2.sunat.gob.pe/padron_reducido_ruc.zip` y `padron_reducido_local_anexo.zip`. — [sunat.gob.pe/descargaPRR/mrc137_padron_reducido.html](http://www.sunat.gob.pe/descargaPRR/mrc137_padron_reducido.html)
- (A) Cabecera HTTP del zip el 2026-12-04: `Content-Length: 396043854` (~396 MB), `Last-Modified: Fri, 04 Dec 2026 07:42:12 GMT`. — [padron_reducido_ruc.zip](http://www2.sunat.gob.pe/padron_reducido_ruc.zip)
- (A) Campos del listado general: RUC, nombre o razón social, estado del contribuyente, condición de domicilio, ubigeo y domicilio fiscal. Campos de los locales anexos: RUC, ubigeo y dirección. — [Orientación SUNAT](https://orientacion.sunat.gob.pe/padron-reducido-del-ruc-para-descarga)
- (E) Al descomprimir sale `padron_reducido_ruc.txt`. Volumen reportado: "más de 11 millones" de registros, luego "aprox. 14.5 millones". — [gist giansalex](https://gist.github.com/giansalex/7f98a378265902672324469ccbc67b46); [jorgechavez6816/sunat_padron_ruc](https://github.com/jorgechavez6816/sunat_padron_ruc)
- (A) Padrón de agentes de retención: `https://www.sunat.gob.pe/descarga/AgentRet/AgenRet_TXT.zip`, 127 544 bytes, `Last-Modified: 02 Feb 2026`. Padrón de buenos contribuyentes: `https://www.sunat.gob.pe/descarga/BueCont/BueCont_TXT.zip`, 1 113 759 bytes, `Last-Modified: 10 Jul 2025`. Ambos responden 200. La ruta que probé para el padrón de percepción (`/descarga/AgentPercep/AgenPercep_TXT.zip`) dio 404. — prueba propia con curl, 2026-12-04. Encontré estas rutas por convención de nombres, no enlazadas desde una página que haya leído.
- (A) gob.pe permite consultar el estado de hasta 100 RUC subiendo un .txt comprimido en .zip. — [gob.pe/13397](https://www.gob.pe/13397-consultar-el-estado-de-hasta-100-numeros-de-ruc)
- (A) RENIEC: para la "consulta en línea" y la verificación de identidad se presenta una solicitud a la Oficina de Convenios con certificado de vigencia de poder del representante legal y se suscribe un convenio. Hay modalidades de línea dedicada, verificación masiva y web service biométrico dactilar o facial. — [gob.pe/13543](https://www.gob.pe/13543)
- (A) RENIEC cobra por consulta, individual o masiva, con convenios y tarifas. El acceso a la ficha se organiza en niveles, y el ciudadano puede pedir saber qué entidades o RUC consultaron su DNI. — [Documento RENIEC al Congreso, may-2025](https://www.congreso.gob.pe/Docs/comisiones2024/Ciencia/files/reniec_congreso_05may25_(1).pdf); [gob.pe – quién consultó tu DNI](https://www.gob.pe/100393-acceder-a-la-informacion-sobre-quien-consulto-tu-dni)
- (E) Decolecta (que también opera apis.net.pe, cuyos ejemplos apuntan a `api.decolecta.com`) declara: "realiza scraping automatizado sobre fuentes oficiales del Perú como SUNAT, SBS". Su API DNI "devuelve solo nombres y apellidos asociados al DNI desde fuentes públicas". apis.net.pe pide que las llamadas se hagan desde el backend. — [decolecta.com](https://decolecta.com); [apis.net.pe](https://apis.net.pe)
- (C) Proyectos para cargar el padrón: [joelibaceta/static-padron-ruc](https://github.com/joelibaceta/static-padron-ruc) (Python, MIT, 2026-08-20), [RoyJHL/PadronReducidoRUC](https://github.com/RoyJHL/PadronReducidoRUC) (C#, MIT, 2025) y [fnaquira/ruc-peru](https://github.com/fnaquira/ruc-peru) (2020).

### Inferences
- Para validar el RUC dentro del ERP, lo más sólido y sin costo es una **réplica local del padrón reducido** con carga diaria incremental. Trae estado, condición y ubigeo, pero no la actividad CIIU ni el régimen.
- Para el DNI, la única vía oficial es el convenio con RENIEC, que tiene costo. Los proveedores privados se apoyan en scraping. Eso es riesgo E: términos de uso, disponibilidad y tratamiento de datos personales bajo la Ley 29733. Si se usa uno, conviene tratarlo como dependencia opcional y reemplazable.
- Los padrones de agentes y de buenos contribuyentes cambian poco, aunque la RS que los modifica sí puede cambiar. Basta revisar periódicamente `Last-Modified`.

### Gaps
- No verifiqué el texto de la Ley 29733 ni pronunciamientos de la ANPD sobre proveedores de consulta DNI. No encontré los términos de uso de Decolecta.
- No encontré una API REST oficial y pública de SUNAT para consultar RUC. Tampoco encontré documentación vigente sobre el acceso de privados a la PIDE (la PIDE es para entidades públicas).
- No verifiqué la URL oficial vigente del padrón de agentes de percepción.

## 6. Repositorios y librerías open source (evaluación)

### Takeaway
El núcleo más maduro es **Greenter (PHP)**: release v5.5.0 del 2026-11-27, unos 21 contribuidores, alrededor de 1 M de descargas de `greenter/xmldsig`, y pruebas con PHPStan, Psalm y SonarCloud. La alternativa seria en JVM y Rust es **Project OpenUBL**: xhandler-java (Apache-2.0) y xhandler-rust. **OCA/l10n-peru está prácticamente inactivo**: solo hay módulos en las ramas 7.0, 8.0 y 12.0, y de la 14.0 a la 20.0 apenas el andamiaje. **Odoo Community 19 no trae EDI peruano**: solo `l10n_pe` y `l10n_pe_pos`. No hay localizaciones activas de ERPNext ni de Dolibarr para Perú.

### Cited Findings
Fuente común: API de GitHub (repos, contributors, releases, commits y tree), Packagist, PyPI, npm y Maven Central, consultadas el 2026-12-04. "Contrib." es una aproximación por paginación de la API.

| Proyecto | Lenguaje / licencia | ★ / forks | Contrib. | Último release | Último commit | Pruebas / calidad | Cobertura | Adopción | Ev. |
|---|---|---|---|---|---|---|---|---|---|
| [thegreenter/greenter](https://github.com/thegreenter/greenter) | PHP / MIT | 379 / 167 | ~21 | v5.5.0 (2026-11-27) | 2026-12-03 "Limpieza de plantillas: solo UBL 2.1 y GRE 2022 (#314)" | `tests`, phpunit, PHPStan, Psalm, SonarCloud, php-cs-fixer; monorepo `packages`; existe `UPGRADE-6.0.md` | Factura, boleta, NC/ND, resúmenes, bajas, GRE 2022, retención y percepción (vía paquetes) | Packagist `greenter/greenter`: 61 955 descargas totales, 6 399 en el último mes | C |
| [greenter/xmldsig](https://github.com/thegreenter/xmldsig) | PHP / BSD-3 | 40 / 16 | ~4 | v6.0.0 (2026-11-24) | 2026-11-24 | `tests`, PHPStan, `SECURITY.md` | Firma XMLDSig de CPE | **1 032 756** descargas totales, 48 740 en el mes, 11 dependientes | C |
| greenter/xml, ws, lite, report | PHP / MIT | 11 (xml), 7 (ws) | — | xml/lite actualizados 2026-11-27 | — | — | Plantillas UBL, cliente SOAP/REST SUNAT, fachada, PDF | xml 121 086; ws 115 210; lite 100 987; report 43 393 descargas | C |
| [thegreenter/ubl-validator](https://github.com/thegreenter/ubl-validator) | PHP / MIT | 16 | ~2 | v2.3.0 (2026-09-02) | 2026-09-02 | `tests` + Infection (pruebas de mutación) | Validación XSD de UBL 2.1 | 197 538 descargas, 10 dependientes | C |
| [thegreenter/sunat-catalog](https://github.com/thegreenter/sunat-catalog) | PHP / MIT | 0 | ~2 | v1.0.0 (2026-12-02) | 2026-12-02 | `tests`, `tools` (generador desde Excel) | Catálogos CPE/GRE + 4 117 códigos de retorno | 77 descargas (paquete nuevo) | C |
| [giansalex/lycet](https://github.com/giansalex/lycet) | PHP / MIT | 106 | ~11 | v1.4.0 (2026-11-10) | 2026-11-27 | `tests`, Dockerfile | API REST sobre Greenter (sirve como microservicio para ERPs en otros lenguajes) | 106★ | C |
| [codersfree/laravel-greenter](https://github.com/codersfree/laravel-greenter) | Twig / **sin licencia** | 33 | — | — | 2026-10-05 | — | Integración Laravel | — | E |
| [project-openubl/xhandler-java](https://github.com/project-openubl/xhandler-java) (antes XBuilder/XSender) | Java / Apache-2.0 | 28 / 22 | ~6 | GitHub v5.1.1 (2026-01-23); tag v6.0.0-alpha.2 | 2026-11-27 (dependabot) | `testdata`, `examples`, jreleaser; módulos `xbuilder`, `xsender`, `xhandler-core`; `SECURITY.md` | Generación UBL + envío a SUNAT; extensiones Quarkus y Spring Boot | Maven Central `io.github.project-openubl:xbuilder`/`xsender`: última versión **5.0.2 (jun-2024)**, que no coincide con el release v5.1.1 de GitHub | C |
| [project-openubl/xhandler-rust](https://github.com/project-openubl/xhandler-rust) | Rust / Apache-2.0 | 22 / 17 | ~4 | v3.0.0 (2023-09-23); tag v6.0.0-alpha.2 | 2026-11-26 | `cli`, `xhandler-wasm`, `docs`, `guia-homologacion-gem-anexo1.md` | Generación, firma y envío; compila a WASM | — | C |
| [project-openubl/ublhub](https://github.com/project-openubl/ublhub) | TS / Apache-2.0 | 24 | — | — | **2024-09-27** | — | Servidor de envío | Inactivo | E |
| [GasperSoft/GasperSoft.SUNAT](https://github.com/GasperSoft/GasperSoft.SUNAT) | C# / MIT | 36 | ~3 | sin releases | 2026-08-29 "Fix Validacion importe retencion" | carpeta `Pruebas`, `ManualesSunat` | UBL, DTO, retenciones | — | C/E |
| [erickorlando/openinvoiceperu](https://github.com/erickorlando/openinvoiceperu) | C# / Apache-2.0 | 44 | — | — | **2022-05-22** | — | Facturación .NET | Inactivo | E |
| [alvarez25leo/cpeforge](https://github.com/alvarez25leo/cpeforge) | Rust / MIT | 8 | ~2 | sin releases | 2026-11-11 | `tests`, `oracle`, `deny.toml`, clippy | Generación y firma de CPE | Muy baja | E |
| [contaperu/contaperu](https://github.com/contaperu/contaperu) | Python / MIT | 7 | ~3 | v16.2.0 (2026-11-27), PyPI | 2026-11-27 | `tests`, `CHANGELOG`, `ARQUITECTURA.md` | Contabilidad, SIRE y estándares (herramientas MCP) | Muy baja | E |
| [OCA/l10n-peru](https://github.com/OCA/l10n-peru) | (Odoo) / AGPL-3.0 | 18 / 17 | — | sin releases | ramas 14.0–18.0: 2025-02-02 "update dotfiles"; 19.0: 2025-09-30 "Initial commit"; 20.0: 2026-09-28 "Initial commit" | Solo andamiaje OCA (pre-commit, pylint) | Módulos solo en 7.0 y 8.0 (`l10n_pe_toponyms`, `l10n_pe_vat_sunat_validation`, `l10n_pe_invoice`…) y 12.0 (`l10n_pe_toponym`). Último PR (#18) de 2020 | **Inactivo de hecho** | C |
| [odoo/odoo `l10n_pe`](https://github.com/odoo/odoo/tree/19.0/addons/l10n_pe) | Python / LGPL-3 | — | Vauxoo + Odoo S.A. | 19.0 (manifest v3.1) | — | CI de Odoo | Plan contable, tipos de documento LATAM, tipos de identidad, ubigeo (departamento/provincia/distrito), bancos. En 19.0 los módulos `l10n_pe*` son solo `l10n_pe` y `l10n_pe_pos`; en 18.0 había además `l10n_pe_website_sale`. **No hay `l10n_pe_edi` en el repositorio Community** | Base de cualquier instalación Odoo | B |
| [odoope/l10n_pe](https://github.com/odoope/l10n_pe) | Python / sin licencia | 10 | ~5 | — | 2017-11-14 | — | RUC, toponimia, base e-invoice (Odoo 11) | Inactivo | E |
| [confluxperu/l10n_pe_edi_pse](https://github.com/confluxperu/l10n_pe_edi_pse) | Python / sin licencia | 2 | — | — | 2026-12-03 | — | EDI Odoo vía PSE | Muy baja | E |
| ERPNext Perú ([liberorbis/erpnext-peru](https://github.com/liberorbis/erpnext-peru) y forks) | Python / GPL | 0–1 | — | — | 2015–2019 | — | — | Inactivo | E |
| Dolibarr Perú | — | — | — | — | — | — | La búsqueda "dolibarr peru" en GitHub no devolvió repositorios | — | E |

Firmadores y otras librerías:
- `signxml` (PyPI, Apache-2.0): v5.4.0 del 2026-12-03. Es un firmador XMLDSig genérico de Python, no específico de SUNAT. — [PyPI signxml](https://pypi.org/project/signxml/) (C)
- Paquetes npm de 2026 con adopción desconocida: `sunat-engine-nest` 2.3.7 (2026-12-03), `@alonso804/sunat-sdk` 0.5.0 (2026-11-16), `@kembec/facturacion-electronica-sunat-sdk` 1.0.0-rc.9 (2026-10-27), `@crafter/sunat-cli` 0.16.0 (2026-08-30), `tribu` 0.1.0-experimental. Catálogo `sunat-catalogs-pe` 1.0.7 (2023-12-28, sin mantenimiento). — [npm registry search "sunat"](https://www.npmjs.com/search?q=sunat) (E)
- Otros catálogos: [EliuTimana/SunatCatalogos](https://github.com/EliuTimana/SunatCatalogos) (MIT, 2021) y [jldamians/sunat-catalogs](https://github.com/jldamians/sunat-catalogs) (2019) están desactualizados. [Aeunius/catalogos-sunat-js](https://github.com/Aeunius/catalogos-sunat-js) (MIT, 2026-09, 0★) es reciente pero sin adopción. (E)

### Inferences
- Para un ERP en un stack que no sea PHP, hay dos opciones realistas:
  1. Usar Greenter detrás de **Lycet** como microservicio REST. Es la opción más adoptada y con más pruebas.
  2. Usar **OpenUBL xhandler** en Java o Rust. La licencia Apache-2.0 es más cómoda para un producto comercial que la AGPL de OCA.
- El último commit de Greenter ("solo UBL 2.1 y GRE 2022") y el archivo `UPGRADE-6.0.md` sugieren que viene una versión 6 que deja de soportar formatos antiguos. Hay que planear el bloqueo de versión.
- Con xmldsig en v6.0.0, Greenter pasó de la 5.3.0 (jun-2026, dato del brief) a la v5.5.0 (nov-2026): el ritmo de releases es alto.
- La falta de EDI en Odoo Community y la inactividad de OCA significan que el mercado Odoo en Perú depende de Odoo Enterprise (`l10n_pe_edi`, no verificado) o de partners con módulos propietarios. Ese vacío es una oportunidad.
- Licencias: AGPL (OCA) y GPL (ERPNext) imponen obligaciones si se distribuye o se ofrece como SaaS. MIT, BSD y Apache (Greenter, OpenUBL, GasperSoft) no.
- Fuera del ecosistema PHP, ningún componente de PLE/SIRE ni de catálogos tiene adopción. Conviene construirlos en casa con datos versionados, y `greenter/sunat-catalog` sirve como referencia del formato.

### Gaps
- No verifiqué la cobertura de pruebas en porcentaje de ninguna librería. Solo confirmé que existen carpetas o configuración de pruebas.
- No verifiqué los módulos de Odoo Enterprise (`l10n_pe_edi`) ni su documentación oficial.
- No obtuve descargas de npm ni de Maven, ni dependientes de GitHub ("used by"), para medir la adopción fuera de PHP.
- La diferencia de versiones de OpenUBL entre Maven Central (5.0.2, 2024) y el release v5.1.1 de GitHub (2026) puede deberse a otro groupId o a una publicación pendiente. No lo aclaré.
- No evalué la localización peruana de Dolibarr fuera de GitHub (DoliStore).
