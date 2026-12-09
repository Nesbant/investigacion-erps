# Implementaciones open source de planilla peruana y datos de referencia (al 2026-12-08)

Método: metadatos de GitHub con `gh api` (lenguaje, licencia, `pushed_at`, estrellas) consultados el 2026-12-08; páginas de Odoo Apps con WebFetch; prueba directa con `curl` de los endpoints de SUNAT y BCRP. No se clonó nada. La búsqueda de GitHub topó el límite de tasa a mitad de camino, así que la búsqueda no es exhaustiva (ver Gaps).

## Inventario de repositorios (ficha por repo)

### Takeaway
Para datos de referencia hay material reutilizable con licencia permisiva (MIT/CC0), pero casi todo está desactualizado salvo unos pocos repos de 2026. Las pistas conocidas son en su mayoría antiguas (2019–2022) y varias no tienen licencia, así que sirven solo como referencia de diseño.

### Cited Findings
Formato: repo | lenguaje | licencia | último push | estrellas | qué cubre.

**Padrón reducido RUC**
- `jorgechavez6816/sunat_padron_ruc` | Jupyter Notebook | sin licencia | 2021-11-15 | 3 | Descarga del padrón con el software propietario IDEA (IDEAScript) más Python. Produce un archivo IMD de unos 14,5 M de registros. No hay tests. Está abandonado y depende de una herramienta comercial. — [gh api repos/jorgechavez6816/sunat_padron_ruc](https://github.com/jorgechavez6816/sunat_padron_ruc)
- `joelibaceta/static-padron-ruc` | Python | MIT | 2026-08-20 | 3 | En una sola pasada descarga el ZIP de SUNAT, lo parsea y lo parte en shards TSV.gz por `ruc % N` (unos 55 KB por shard). Guarda el domicilio en un *sidecar* aparte, porque solo ~14% de los RUC traen dirección (~41 MiB). Se publica en GitHub Pages y tiene un workflow que revisa si cambió la fuente (`make check`). Es el más moderno y el más reutilizable. — [README](https://github.com/joelibaceta/static-padron-ruc)
- `fnaquira/ruc-peru` | JavaScript (Express + MongoDB) | sin licencia | 2020-03-21 | 8 | Carga el padrón reducido en MongoDB (pide ≥10 GB de disco). También consulta el tipo de cambio y los porcentajes de AFP. Usa la URL antigua `sunat.gob.pe/descargaPRR/mrc137_padron_reducido.html`. Está abandonado y no tiene licencia. — [README](https://github.com/fnaquira/ruc-peru)
- `yersey20037/consulta-ruc-dni` | JavaScript (Node 22+, `node:sqlite`, sin dependencias) | MIT | 2026-08-26 | 2 | API HTTP sobre una réplica local del padrón reducido que se descarga y recarga cada madrugada. — [README](https://github.com/yersey20037/consulta-ruc-dni)
- `RoyJHL/PadronReducidoRUC` | C# | MIT | 2025-03-22 | 1 | Web API que busca en el archivo del padrón. — [repo](https://github.com/RoyJHL/PadronReducidoRUC)
- Otros que aparecieron en la búsqueda, sin revisar a fondo: `badcode256/proy-consulta-ruc` (TS, sin licencia, 2022), `gohunter/veritify-nest` (2024), `YamilNSolis/padron-ruc-sunat-analytics` (PostgreSQL/Power BI, 2026). — [búsqueda GitHub "padron ruc sunat"](https://github.com/search?q=padron+ruc+sunat&type=repositories)
- Validación del dígito verificador del RUC: `enlinea777/Validar-Ruc-Peruano` | PHP | GPL-3.0 | 2017-04-21 | 1. Está marcado como copyleft y no revisé su código. — [repo](https://github.com/enlinea777/Validar-Ruc-Peruano)
- Fuente oficial verificada hoy: `https://www2.sunat.gob.pe/padron_reducido_ruc.zip` respondió HTTP 200, `content-length` 396.227.529 bytes (~378 MiB) y `last-modified: Tue, 08 Dec 2026 07:42:06 GMT`, es decir que se actualiza a diario. Está detrás de Cloudflare. — [padron_reducido_ruc.zip](https://www2.sunat.gob.pe/padron_reducido_ruc.zip)

**Ubigeo**
- `jmcastagnetto/ubigeo-peru-aumentado` | R (datos CSV/JSON/RDS) | MIT | 2022-01-24 | 65 | Equivalencias RENIEC↔INEI por departamento, provincia y distrito. Suma ISO-3166-2, FIPS, lat/long, superficie, altitud, IDH 2019 y pobreza. Tiene DOI en Zenodo. Los datos más recientes son de 2020–2022. — [README](https://github.com/jmcastagnetto/ubigeo-peru-aumentado)
- `jmcastagnetto/ubigeo-peru` | PHP | BSD-2-Clause | 2019-05-01 | 14 | Predecesor; remite al repo "aumentado". — [repo](https://github.com/jmcastagnetto/ubigeo-peru)
- `ernestorivero/Ubigeo-Peru` | PHP | sin licencia | 2019-10-05 | 152 | Departamentos, provincias y distritos en SQL, JSON, XML, CSV y YAML, "actualizado al 2019". El propio README dice que INEI solo había actualizado hasta 2016. Tiene la mayor popularidad, pero no tiene licencia y está desactualizado. — [repo](https://github.com/ernestorivero/Ubigeo-Peru)
- `CONCYTEC/ubigeo-peru` | datos | NOASSERTION | 2021-05-25 | 48 | Concordancia INEI–RENIEC–SUNAT en CSV/JSON con esquema SQL sugerido. Los códigos SUNAT vienen de un Excel publicado por SUNAT. Es el único de la lista que cruza las tres codificaciones. — [README](https://github.com/CONCYTEC/ubigeo-peru)
- `MichaelSuarez0/ubigeos_peru` | Python (PyPI `ubigeos-peru`) | MIT | push 2026-12-08 | 10 | Librería para pasar de código a nombre y viceversa, normalizar nombres oficiales, consultar macrorregiones y coordenadas. Se integra con pandas/polars. Según su descripción está "actualizada al 2025 para INEI y …". Es el único activo. — [README](https://github.com/MichaelSuarez0/ubigeos_peru)
- `RitchieRD/ubigeos-peru-data` | datos SQL/JSON/CSV | CC0-1.0 | 2024-06-11 | 13 | La descripción dice "actualizada al 2026", pero el último push es de 2024, así que es una inconsistencia que conviene verificar. — [repo](https://github.com/RitchieRD/ubigeos-peru-data)
- `joseluisq/ubigeos-peru` | PHP | MIT | 2015-11-12 | 40 | Obsoleto. — [repo](https://github.com/joseluisq/ubigeos-peru)
- Odoo 19 core (`odoo/odoo`, addons/l10n_pe) trae `data/l10n_pe.res.city.district.csv` y `res.city.csv` (ubigeo de distritos), además de los tipos de documento e identificación de LATAM. La licencia del core es LGPL-3. — [odoo/odoo l10n_pe 19.0](https://github.com/odoo/odoo/tree/19.0/addons/l10n_pe)

**Catálogos SUNAT**
- `jldamians/sunat-catalogs` | JavaScript (npm `sunat-catalogs`) | sin licencia | 2019-10-21 | 6 | Anexo N° 8, catálogo de códigos de comprobantes electrónicos (UBL 2.1). Cada catálogo expone metadatos (`numeroCat`, `tituloCat`, `agenciaCat`, `uriCat`). Está desactualizado frente a las versiones posteriores del Anexo 8. — [README](https://github.com/jldamians/sunat-catalogs)

**Tipo de cambio**
- `marizaga/tipo-cambio-sunat` | Python (Scrapy) | sin licencia | 2019-08-18 | 3 | Scraper de la página antigua de SUNAT. Obsoleto. — [repo](https://github.com/marizaga/tipo-cambio-sunat)
- Hay wrappers de APIs de terceros (apis.net.pe con token, allratestoday con key, npm `sunat-exchange-rate`) y el paquete PyPI `pe-sunat`. Ninguno es fuente oficial. — [gist erajuan](https://gist.github.com/erajuan/1d43b275290ee3962a8a2f07e80f48c3); [allratestoday](https://allratestoday.com/tax-authority-rates-api/sunat/); [pe-sunat PyPI](https://pypi.org/project/pe-sunat/1.3.0/)
- Odoo Apps tiene `l10n_pe_currency` (18.0) y `bo_popup_sunat_exchange_rate` (12.0) para el TC SUNAT. No revisé su licencia ni su fuente. — [l10n_pe_currency](https://apps.odoo.com/apps/modules/18.0/l10n_pe_currency)

**ERPNext / Frappe**
- `frappe/hrms` (GPL-3.0, 9.221 estrellas, activo al 2026-12-08) en `hrms/regional` solo tiene `india` y `united_arab_emirates`. No incluye localización Perú. — [gh api repos/frappe/hrms/contents/hrms/regional](https://github.com/frappe/hrms/tree/develop/hrms/regional)
- `liberorbis/erpnext-peru` (Python, GPL-2.0, último push 2015-03-02), `liberorbis/erpnext_peru_base` (2015), `Blaiberg-Desarrollador/ERPNextPeru` (GPL-3.0, 2019) y `nandoliberorbis/ERPNext` (2017) están abandonados. — [búsqueda "erpnext peru"](https://github.com/liberorbis/erpnext-peru)

**OCA**
- `OCA/l10n-peru` (AGPL-3.0, 18 estrellas) tiene ramas de la 7.0 a la 20.0, pero las ramas 16.0 a 20.0 solo contienen `.github` (y `setup` en 16.0). El único commit reciente visible es "Initial commit" del 2025-09-30. Hoy no hay módulos de planilla ni de datos de Perú en OCA. — [OCA/l10n-peru](https://github.com/OCA/l10n-peru)

### Inferences
- Para el padrón, `joelibaceta/static-padron-ruc` (MIT, 2026) es la mejor referencia de pipeline: descarga, parseo en una pasada, shards y detección de cambios. `yersey20037/consulta-ruc-dni` (MIT) es la mejor referencia de réplica local en SQLite con recarga nocturna. Los demás repos de padrón carecen de licencia o están abandonados.
- Para ubigeo, la combinación más sólida sería la concordancia CONCYTEC (INEI/RENIEC/SUNAT) más los atributos de `ubigeo-peru-aumentado` (MIT), validados contra el CSV de distritos del core de Odoo 19 (LGPL-3). `ubigeos_peru` (MIT) es la única librería mantenida.
- Los repos sin licencia (ernestorivero, fnaquira, jldamians, jorgechavez) no se pueden copiar legalmente: solo sirven de referencia de diseño. El código GPL/AGPL (enlinea777, ERPNext/HRMS, OCA) obliga a liberar el código derivado (AGPL incluso si se usa como servicio en red), así que se trata como referencia, no como código a incorporar en un producto cerrado. LGPL-3 (core de Odoo) permite enlazar, pero las modificaciones al módulo deben quedar en LGPL.

### Gaps
- La búsqueda en GitHub se cortó por el límite de tasa (HTTP 403) en las consultas "tipo de cambio sunat", "tipo cambio sbs", "bcrp", "catalogos sunat", "l10n_pe", "planillas peru odoo", "liberorbis" y otras. Puede haber repos de catálogos SUNAT o de TC más recientes que no aparecen aquí. No busqué en GitLab, npm ni PyPI de forma sistemática.
- No revisé si los repos tienen tests, salvo lo que dicen sus README. Ninguno los menciona explícitamente.
- No verifiqué con una fuente el algoritmo del dígito verificador del RUC (módulo 11 con pesos 5,4,3,2,7,6,5,4,3,2) ni el código de enlinea777.
- No verifiqué en el archivo si el ubigeo de RitchieRD está realmente "al 2026".

## ¿Existe un motor open source confiable de planilla peruana? ¿Refleja las reglas de 2026?

### Takeaway
No. No encontré ningún motor de planilla peruana open source, mantenido y confiable. Lo que existe y está al día son módulos comerciales de Odoo con licencia propietaria OPL-1. En GitHub solo aparecen calculadoras web (CTS, gratificación, neto) y prototipos sin licencia, con 0 estrellas. Ninguno cubre de forma verificable los archivos PLAME/T-Registro/AFPnet.

### Cited Findings
- Odoo 19 core: `addons/l10n_pe` solo trae datos contables y de identificación (distritos, bancos, tipos de documento); no trae planilla. Los únicos módulos `l10n_pe*` en addons 19.0 son `l10n_pe` y `l10n_pe_pos`. — [odoo/odoo 19.0 addons](https://github.com/odoo/odoo/tree/19.0/addons)
- La documentación oficial de Odoo 19 para Perú cubre contabilidad, facturación electrónica y reportes, sin un módulo de planilla. — [Odoo docs Perú](https://www.odoo.com/documentation/19.0/applications/finance/fiscal_localizations/peru.html)
- OCA `l10n-peru`: vacío, ver la sección anterior. — [OCA/l10n-peru](https://github.com/OCA/l10n-peru)
- Pokutsoft `l10n_pe_plame_payroll`:
  - Licencia OPL-1 (propietaria), USD 132,10, versiones 18/19/20.
  - Última actualización 2026-12-03, v19.0.1.0.9, unas 1.034 LOC. Depende de `hr` y `mail`, sin Enterprise.
  - Cubre EsSalud 9%, ONP 13%, AFP/SPP y quinta categoría (escala 8–30%, deducción de 7 UIT), además del archivo PLAME PDT 0601 v4.5 con checksum y validación de RUC, la liquidación anual y el registro de planilla.
  - Declara RMV de S/ 1.230 desde octubre de 2026 (DS 015-2026-TR), editable por periodo.
  - No menciona CTS, gratificación, vacaciones, liquidación, boleta, AFPnet, Ley 32123 ni las extensiones .rem/.jor/.snl.
  — [Odoo Apps](https://apps.odoo.com/apps/modules/19.0/l10n_pe_plame_payroll)
- Develogers `dvl_l10n_pe_hr_payroll` (y variantes `_mype` y `_micro`):
  - Licencia OPL-1, versiones 16/17/18. Paquetes Micro USD 399, Mype USD 699 y Completo USD 999 sin IGV. Unas 41.013 LOC. Depende de `hr_contract`, `hr_holidays`, `hr`, `mail` y `calendar`, sin `hr_payroll` Enterprise.
  - Cubre planilla mensual y quincenal, vacaciones, CTS, gratificación, liquidación, utilidades, comisiones y bonos, archivos PLAME, archivos T-Registro, AFP.Net XLS, pagos masivos (BCP Telecrédito), boleta en PDF, quinta categoría, tabla de ausencias PLAME, feriados e integración ZKTeco.
  - No menciona Ley 32123, RMV ni 2026.
  — [Odoo Apps](https://apps.odoo.com/apps/modules/18.0/dvl_l10n_pe_hr_payroll)
- Hibou tuvo un merge request "WIP: new/13.0/l10n_pe_hr_payroll" en GitLab (2022). No confirmé su estado. — [GitLab hibou-odoo/suite MR 1388](https://gitlab.com/hibou-io/hibou-odoo/suite/-/merge_requests/1388)
- Los resultados de GitHub para "planilla peru" son prototipos con 0 estrellas y en su mayoría sin licencia: `adrianmaq/planilla-peru-prototype` (MIT, 2026-10-20), `trabajorequisitos4-source/planillafacil-peru` (TS, 2026-12-05), `gabrielnanezpozo-wq/app-planilla-peru` (Python, 2026-10-26), `creativosLibres01/PlanillaPeruana` (2025). — [búsqueda GitHub](https://github.com/search?q=planilla+peru&type=repositories)
- Calculadoras laborales para CTS, gratificación, vacaciones, liquidación y renta de 5ta, todas de 2026 y con 0 estrellas: `edumilla1994/calcula-pe` (Astro, MIT), `catrroberrrt/mikelvra` (HTML), `Niurka77/calculadoras-laborales-peru`, `amarmurmu001/calculadoras-peru`, `sandroqq711-eng/simulador-liquidacion-dl728`, `santabuilds/simulador-renta-sunat` (TS, 2024). Son del front y no tienen tests ni archivos SUNAT. — [búsqueda GitHub "cts gratificacion"](https://github.com/search?q=cts+gratificacion&type=repositories)
- La búsqueda "afpnet" en GitHub solo devolvió `rafaelf939/afpnet-mvp` (un rediseño HTML, no un generador del archivo). "PLAME" no devolvió nada pertinente. — [búsqueda GitHub](https://github.com/search?q=afpnet&type=repositories)
- La RMV de S/ 1.230 desde el 1-10-2026 está fijada por el DS 015-2026-TR, publicado en edición extraordinaria del 28-09-2026. Es el primer tramo de dos; el segundo tramo, hasta S/ 1.300, requiere otro decreto en el primer semestre de 2027. — [El Peruano](https://elperuano.pe/noticia/305675-gobierno-oficializa-aumento-del-sueldo-minimo-vital-subira-a-s1230-a-partir-del-1-de-octubre); [El Peruano (vigencia)](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales); [Texto oficial](https://busquedas.elperuano.pe/dispositivo/EX/2559163-1)
- Ley 32123 (modernización previsional): tiene reglamento aprobado por DS 189-2025-EF. Según El Peruano, la Ley 32445 y el DS 061-2026-EF hicieron voluntario el aporte de los independientes, que estaba previsto como obligatorio desde 2028. Hay un proyecto en el Congreso para derogar la 32123 sin confirmación de que se haya aprobado. — [El Peruano (independientes voluntario)](https://elperuano.pe/noticia/293687-mef-aporte-de-trabajadores-independientes-al-sistema-previsional-seguira-siendo-voluntario); [Ley 32123 PDF](https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ley_32123.pdf); [Reglamento MEF](https://www.congreso.gob.pe/Docs/comisiones2025/economia/files/mef-reglamento_ley_32123.pdf)

### Inferences
- No hay base open source sobre la cual construir un motor de planilla peruana. Habría que implementarlo propio, usando como referencia funcional el alcance de Develogers, que es la cobertura más completa: CTS, gratificación, vacaciones, liquidación, PLAME, T-Registro, AFPnet y boleta. Su código es OPL-1, así que no se puede redistribuir.
- Solo Pokutsoft muestra en su ficha parámetros de 2026 (RMV 1.230). Que la RMV y la UIT sean "editables por periodo" es el patrón a imitar: parámetros legales versionados por fecha, no constantes.
- Ningún módulo menciona la Ley 32123, así que el impacto de la reforma AFP sobre la planilla dependiente no está reflejado de forma visible en ninguna implementación.

### Gaps
- No verifiqué el contenido técnico de los módulos comerciales (son de pago): ni el layout de los archivos .rem/.jor/.snl/.tox/.ide, ni las tasas AFP vigentes, ni el tratamiento de quinta con la UIT 2026.
- No encontré un repo open source que genere los archivos PLAME 0601 o AFPnet. La búsqueda se cortó por el límite de tasa, así que puede haber repos no indexados o en GitLab.
- No confirmé el valor de la UIT 2026 ni el detalle de qué cambia la Ley 32123 en las retenciones de los trabajadores dependientes.

## Mejor fuente oficial/estable de tipo de cambio y cómo la consumen los proyectos

### Takeaway
Para tributación y contabilidad, la fuente con mejor relación entre lo oficial y lo práctico es el TXT diario de SUNAT, que respondió sin bloqueo el 2026-12-08. Para series históricas, la API del BCRP (que expone el TC SBS, series PD04637PD/PD04638PD/PD04640PD) es la referencia oficial documentada. Hoy bloquea clientes automatizados con Incapsula (HTTP 403), lo que complica integrarla sin navegador.

### Cited Findings
- SUNAT `https://www.sunat.gob.pe/a/txt/tipoCambio.txt` respondió HTTP 200 con `08/12/2026|3.467|3.472|`, es decir fecha|compra|venta del día. — [tipoCambio.txt](https://www.sunat.gob.pe/a/txt/tipoCambio.txt)
- SUNAT `https://e-consulta.sunat.gob.pe/cl-at-ittipcam/tcS01Alias` (la consulta mensual web) respondió HTTP 200. No probé su endpoint de listado. — [e-consulta SUNAT](https://e-consulta.sunat.gob.pe/cl-at-ittipcam/tcS01Alias)
- BCRP API: el patrón es `https://estadisticas.bcrp.gob.pe/estadisticas/series/api/[códigos]/[formato]/[inicio]/[fin]/[idioma]`, con formatos json/jsonp/etc. e idioma `esp` o `ing`. PD04640PD es "TC Sistema bancario SBS (S/ por US$) – Venta", con datos desde el 02-01-1997. — [guía API BCRP (PDF)](https://estadisticas.bcrp.gob.pe/estadisticas/series/documentos/bcrpdataapi.pdf); [serie PD04640PD](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/PD04640PD)
- Prueba directa el 2026-12-08 con `curl` a `.../series/api/PD04637PD-PD04638PD/json/2026-11-01/2026-12-08`: devolvió una página de bloqueo Incapsula ("Request unsuccessful. Incapsula incident ID…"). WebFetch a la página de ayuda y al PDF de la API devolvió HTTP 403. — [ayuda API BCRP](https://estadisticas.bcrp.gob.pe/estadisticas/series/ayuda/api)
- No encontré un paquete Python oficial ni de terceros mantenido para la API del BCRP en esta búsqueda. — [búsqueda](https://estadisticas.bcrp.gob.pe/estadisticas/series/ayuda/api)
- Los proyectos existentes consumen el TC de tres formas:
  - scraping de la página antigua de SUNAT (`marizaga/tipo-cambio-sunat`, 2019, obsoleto);
  - una consulta propia dentro de un servidor (`fnaquira/ruc-peru`, 2020);
  - APIs de terceros con token (apis.net.pe, allratestoday).
  — [marizaga](https://github.com/marizaga/tipo-cambio-sunat); [fnaquira](https://github.com/fnaquira/ruc-peru); [gist apis.net.pe](https://gist.github.com/erajuan/1d43b275290ee3962a8a2f07e80f48c3); [allratestoday](https://allratestoday.com/tax-authority-rates-api/sunat/)

### Inferences
- Lo recomendable es leer `tipoCambio.txt` de SUNAT en un job diario, guardarlo en una tabla propia versionada por fecha y usar la API del BCRP (si se resuelve el bloqueo, por ejemplo con cabeceras de navegador o desde un IP no marcado) solo para el backfill histórico y la conciliación. No conviene depender de APIs de terceros con token como fuente primaria.
- El TXT de SUNAT solo trae el día actual, así que los días no hábiles y el histórico requieren la consulta mensual de e-consulta o la serie del BCRP.

### Gaps
- No pude confirmar si el bloqueo de Incapsula del BCRP es general o depende del IP o del user-agent, ni ver la documentación vigente de la API (el PDF dio 403).
- No probé la publicación del TC en la web de la SBS ni en datosabiertos.gob.pe (no hubo tiempo).
- No confirmé qué devuelve el TXT de SUNAT en fines de semana o feriados.
