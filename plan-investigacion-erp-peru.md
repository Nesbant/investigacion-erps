# Plan de investigación: ERP Engineering Perú — TWNSTUDIOS

> Versión 0.3 · 4 de diciembre de 2026 · Borrador para revisión de Sagar
> Base: propuesta inicial (v0.1) + primera ronda de investigación (v0.2) + investigación profunda por dominio (v0.3).
> Detalle y fuentes de la segunda ronda: [`research/informes/conocimiento-erp-mercado-peruano/informe.md`](research/informes/conocimiento-erp-mercado-peruano/informe.md); notas en `research/informes/conocimiento-erp-mercado-peruano/notas/`.
> Ningún hallazgo de este documento está validado por un contador o especialista tributario.

---

## 0. Resumen

> **Entregable consolidado:** [`ruta-erp-peru.md`](ruta-erp-peru.md) — ruta para construir un ERP en Perú, con 26 fichas en `knowledge/` (2026-12-04).

El objetivo se mantiene: construir conocimiento institucional para diseñar, construir y mantener ERP para empresas peruanas, independiente de cliente, lenguaje o framework.

La primera ronda de investigación cambia tres cosas del plan inicial:

1. **La normativa peruana cambia cada pocas semanas.** Solo en 2026 SUNAT aplazó el SIRE, la GRE y las nuevas reglas de CPE con varias resoluciones sucesivas. La base de conocimiento necesita un proceso de **vigilancia normativa** y fichas con fecha de vigencia y fecha de verificación. Sin eso, el conocimiento envejece en meses.
2. **Todo parámetro tributario tiene vigencia temporal.** UIT, tasas, umbrales y catálogos cambian por año o por resolución, y a veces la norma usa la UIT de un año anterior. Esto es un requisito de arquitectura (datos con vigencia, *effective dating*), no un detalle.
3. **El benchmark de ERP comerciales necesita depuración.** Ofisis es un producto de Softland, así que el plan inicial los contaba como dos ERP distintos. Además, no hay estudios independientes de cuota de mercado en Perú, así que la selección debe justificarse de otra forma.

La segunda ronda (v0.3) refuerza la conclusión: **el riesgo de un ERP peruano no está en la lógica contable, que es estable, sino en la cadena de suministro de datos regulatorios** (tasas, padrones, catálogos y layouts) que llegan por canales heterogéneos (PDF, Excel tras Cloudflare, TXT en zip, portales sin API, especificaciones bancarias bajo contrato) y cambian varias veces al año. Casi la mitad de los parámetros operativos solo tiene fuente secundaria, así que el siguiente ciclo prioriza leer textos oficiales antes de escribir más fichas.

---

## 1. Ajustes al plan inicial

| # | Plan inicial | Ajuste propuesto | Motivo |
|---|---|---|---|
| 1 | 12 dominios con el mismo peso | Primera iteración solo con P0, y empezar por **3 fichas piloto** (detracciones, CPE factura, SIRE ventas) para probar el formato | Validar la plantilla antes de escalar |
| 2 | Ficha con "vigencia normativa" como un campo | Ficha con `vigente_desde`, `vigente_hasta`, `normas` (número exacto), `fecha_verificacion`, `nivel_evidencia`, `validado_por` | La volatilidad normativa observada (sección 2) |
| 3 | No existía | Nueva línea **G. Vigilancia normativa** (sección 4) | Ídem |
| 4 | Benchmark: STARSOFT, CONCAR, Ofisis, Odoo, SAP B1, Softland | Fusionar Ofisis/Softland; agregar **Defontana** (citado entre los más usados) y un proveedor de facturación/OSE (p. ej. Nubefact o Digiflow) | Ofisis es de Softland; falta la capa CPE |
| 5 | Metas: 150 fichas, 200 casos en 12 semanas | Metas por calidad: % de fichas P0 con validación profesional | Con un practicante y sin contador asignado, 150 fichas sin validar valen poco |
| 6 | Validación con contadores (nivel D) sin responsable | Definir **un contador colegiado aliado** y presupuesto de horas | Sin esto, nada pasa de "pendiente de revisión" |
| 7 | Enlaces con `utm_source=chatgpt.com` | Enlaces limpios a fuente oficial | Trazabilidad |
| 8 | Casos de prueba sin regla de datos | Casos de prueba solo con **datos sintéticos**; nunca datos de clientes | Ley 29733 y su reglamento (sección 2.9) |

---

## 2. Hallazgos de la primera ronda de investigación

Nivel de evidencia según la tabla del plan: **A** norma oficial · **B** documentación de ERP adoptado · **C** repositorio maduro · **D** especialistas, usuarios y tesis de caso · **E** fuente secundaria. **[NV]** = no verificado.
Fecha de verificación de todo lo siguiente: 2026-12-04.

### 2.1 Contabilidad — PCGE 2026 (A)

- Aprobado por **Resolución N.º 002-2026-EF/30** del Consejo Normativo de Contabilidad (1 sep 2026, publicada el 4 sep 2026).
- Aplicación obligatoria desde el **1 de enero de 2028**; se permite adopción anticipada. Deroga el PCGE 2019 cuando entre en vigencia.
- Mantiene la estructura del PCGE 2019, homologado con NIIF y NIIF para PYMES; cambios relevantes en instrumentos financieros y cuentas por cobrar (según prensa especializada, nivel E).
- **Implicancia de diseño:** el catálogo de cuentas debe versionarse y el ERP debe soportar la migración PCGE 2019 → 2026 con tabla de equivalencias. Entregable nuevo: `reference-data/pcge/equivalencias-2019-2026`.

Fuentes: [El Peruano — norma](https://busquedas.elperuano.pe/dispositivo/NL/2550786-1) · [MEF — nota](https://www.gob.pe/institucion/mef/noticias/1440086-mef-actualiza-el-plan-contable-general-empresarial-para-alinearlo-con-las-normas-internacionales-vigentes) · [MEF — PCGE](https://www.gob.pe/92758-ministerio-de-economia-y-finanzas-pcge)

### 2.2 Parámetros tributarios — UIT (A)

- UIT 2026: **S/ 5 500** (D.S. N.º 301-2025-EF). UIT 2025: S/ 5 350.
- El SIRE usa la UIT **vigente al cierre de 2024** para clasificar obligados, no la del año en curso.
- **Implicancia de diseño:** tabla `parametros_tributarios(codigo, valor, vigente_desde, vigente_hasta, norma)` y reglas que indiquen qué año de UIT usan.

Fuentes: [El Peruano — D.S. 301-2025-EF](https://busquedas.elperuano.pe/dispositivo/NL/2469116-1) · [RS 000392-2025/SUNAT](https://www.sunat.gob.pe/legislacion/superin/2025/000392-2025.pdf)

### 2.3 SIRE — Registro de Ventas y de Compras (A)

- Base: RS N.º 112-2021/SUNAT y modificatorias.
- RS **000392-2025/SUNAT** fijó junio de 2026 para principales contribuyentes con ingresos > 2 300 UIT; la RS **000125-2026/SUNAT** (30 jun 2026) lo aplazó a **octubre de 2026**.
- Los principales contribuyentes con ingresos de hasta 2 300 UIT estaban obligados desde enero de 2026.
- El sistema anterior (SLE-PLE) podía usarse hasta el período septiembre de 2026 bajo condiciones.
- SUNAT publica manuales de la API SIRE con versiones frecuentes (Ventas v32 y Compras v29 en octubre de 2026).
- **Pendiente:** confirmar la situación de los obligados no principales y si hubo normas posteriores a julio de 2026.

Fuentes: [RS 000125-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000125-2026.pdf) · [Manual API SIRE Ventas v32](https://cpe.sunat.gob.pe/sites/default/files/2026-10/Manual%20de%20servicios%20Web%20Api%20-%20SIRE_Ventas%20v32.pdf) · [Manual API SIRE Compras v29](https://cpe.sunat.gob.pe/sites/default/files/2026-10/Manual%20de%20servicios%20Web%20Api%20-%20SIRE_Compras%20v29.pdf)

### 2.4 Comprobantes de pago electrónicos (A)

- La RS **000048-2026/SUNAT** incorpora nuevos documentos electrónicos, designa nuevos emisores, restringe comprobantes físicos y trae nuevas validaciones y cambios de catálogos.
- La RS **000143-2026/SUNAT** (29 jul 2026) **posterga** su vigencia a 2027; la designación de nuevos emisores pasa al **1 de abril de 2027**.
- Desde el 1 de junio de 2026, los contribuyentes son designados emisores electrónicos desde su inscripción en el RUC (según SUNAT).
- **Implicancia:** el roadmap técnico de CPE de 2027 depende de anexos que aún pueden cambiar. Hay que leer los anexos de la RS 000048-2026 completos antes de diseñar el módulo.
- **Conflicto resuelto (v0.3):** una fuente de benchmark afirma "nuevos obligados SEE-OSE desde 01.07.2026" por la RS 000048-2026. Prevalece la postergación de la RS 000143-2026 (nuevos emisores al 1-abr-2027); no se halló evidencia en contra.
- **Catálogos (C):** la versión operativa está en los Excel de reglas de validación: CPE del 26-08-2026 (41 catálogos, 2 077 códigos de retorno) y GRE del 06-11-2026, según `greenter/sunat-catalog`. Siguen siendo el Anexo 8 de la RS 097-2012/SUNAT. No hay JSON oficial y cpe.sunat.gob.pe bloquea la descarga automatizada.

Fuentes: [RS 000048-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000048-2026.pdf) · [RS 000143-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000143-2026.pdf) · [El Peruano — postergación](https://www.elperuano.pe/noticia/301487-sunat-amplia-plazos-para-implementar-nuevas-reglas-de-emision-electronica-conoce-las-nuevas-fechas) · [SUNAT — designación desde el RUC](https://www.gob.pe/institucion/sunat/noticias/1398485-contribuyentes-seran-designados-como-emisores-electronicos-desde-que-se-inscriban-en-el-ruc)

### 2.5 Guía de remisión electrónica (A / C)

- RS **000108-2026/SUNAT** (29 may 2026): modifica obligados a emitir GRE remitente, agrega un documento para traslado de mercancía extranjera y nuevos supuestos de GRE por evento.
- RS 000124-2026/SUNAT aplazó al 31 oct 2026 ciertos traslados de mercancía extranjera (según Edicom, nivel E; verificar).
- El envío de GRE es por **API REST asíncrona con ticket** hasta obtener el CDR, a diferencia del SOAP de la factura (manual oficial y módulo de Odoo).

Fuentes: [RS 000108-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000108-2026.pdf) · [Manual Servicios GRE](https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual_Servicios_GRE%20(1).pdf)

### 2.6 Integraciones SUNAT verificadas (A)

| Servicio | Mecanismo | Nota |
|---|---|---|
| Consulta integrada de validez de CPE | API REST, OAuth2 en `api-seguridad.sunat.gob.pe`; credenciales creadas en el menú SOL | Útil en compras para validar facturas recibidas |
| SIRE | API REST con OAuth2 | Manuales versionados con frecuencia |
| GRE | API REST asíncrona (ticket → CDR) | |
| Factura, boleta y notas | SOAP (directo o vía OSE/PSE) | UBL 2.1 |
| Tipo de cambio SBS | **API REST pública del BCRP**: `estadisticas.bcrp.gob.pe/estadisticas/series/api/{serie}/{formato}/{inicio}/{fin}/{idioma}`; series PD04639PD (compra) y PD04640PD (venta) | Art. 34 Reglamento LIR usa el TC promedio ponderado SBS; SUNAT solo lo republica y no tiene API |
| Detracciones (depósito masivo) | TXT por SUNAT Operaciones en Línea; sin API | Layout del instructivo v3 pendiente de extraer |
| Padrón reducido RUC | Zip diario (~396 MB) | Sin CIIU ni régimen |
| Padrones de agentes de retención y buenos contribuyentes | TXT en zip | Ruta del padrón de percepción no confirmada |
| Factura negociable | Aplicativo web de CAVALI | Sin API pública |
| DNI | Convenio con RENIEC con tarifa | Proveedores privados hacen scraping: riesgo legal |

Fuente: [Manual de Consulta Integrada de CPE v2.0](https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual-de-Consulta-Integrada-de-Comprobante-de-Pago-por-ServicioWEB_v2_0.pdf)

### 2.7 Retenciones y detracciones (A / E)

- **Retenciones del IGV:** tasa 3% desde el 1 mar 2014 (RS 033-2014/SUNAT); régimen base RS 037-2002/SUNAT. El padrón de agentes cambia por resolución (RS 000229-2024, RS 000367-2025): **hay que consultar el padrón, no tenerlo fijo en el código.**
- **Detracciones (SPOT):** norma base RS 183-2004/SUNAT; tasas en anexos que cambian por resolución. No se encontró cambio de tasas publicado en 2026.
- **Riesgo abierto:** el 11 sep 2026 el superintendente anunció ante el Congreso la actualización de tasas, servicios y agentes de detracciones y retenciones. Al 4-dic-2026 no hay norma. Es el primer tema para la vigilancia normativa.
- **Publicado en 2026 (v0.3):** D. Leg. 1713 (SUNAT puede ingresar como recaudación los fondos de la cuenta de detracciones si hay deuda exigible); D. Leg. 1716 (delito por constancias de depósito falsas, E); RS 000024 y 000047-2026/SUNAT (Formulario 617 desde el 1-may-2026). Liberación de fondos con el Formulario Virtual 1697, hasta tres veces al año (enero, mayo, septiembre).

Fuentes: [SUNAT — orientación retenciones](https://orientacion.sunat.gob.pe/07-regimen-de-retenciones-informacion-general) · [RS 000367-2025](https://www.sunat.gob.pe/legislacion/superin/2025/000367-2025.pdf) · [El Peruano — anuncio](https://elperuano.pe/noticia/304544-sunat-anuncia-cambios-en-detracciones-y-retenciones-para-fortalecer-el-pago-de-impuestos)

### 2.8 Planillas y pensiones (A / E)

- **Ley 32123** de Modernización del Sistema Previsional (sep 2024); reglamento **D.S. 189-2025-EF** (5 sep 2025); modificado por **D.S. 061-2026-EF** (16 abr 2026) para adecuarlo a la **Ley 32445**, que eliminó el aporte obligatorio de los independientes previsto desde 2028.
- El reglamento asigna responsabilidades a los empleadores como agentes de retención; el aporte por consumo con boletas electrónicas se computa desde el 1 ene 2027.
- **La reforma no cambia las tasas de los dependientes** (ONP 13 %, AFP 10 % + comisión + prima, EsSalud 9 %). El D.S. 061-2026-EF eliminó la retención de aportes de independientes. Desde el 6-sep-2025 el empleador pide la constancia de afiliación al contratar (E).
- **RMV S/ 1 230 desde el 1-oct-2026** (D.S. 015-2026-TR, A); de ella derivan asignación familiar (S/ 123), aporte mínimo EsSalud (S/ 110,70) y otros.
- **PDT PLAME 4.7** (RS 000213-2026/SUNAT, A): obligatoria desde el 30-oct-2026; tres versiones en 13 meses.
- Ley 32322 (retiro 100 % CTS hasta 31-12-2026) y Ley 32563 (gratificación y CTS para CAS) (E). Sin inscripción en REMYPE aplica el régimen general (SUNAFIL, A).
- Tasas AFP de oct-2026 (prima 1,37 %) y RMA solo con fuente E: confirmar en la SBS.

Fuentes: [Reglamento — Congreso (PDF MEF)](https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_189-2025-ef.pdf) · [EY — implicancias laborales](https://www.ey.com/es_pe/technical/tax-alert/modernizacion-sistema-previsional-principales-implicancias-laborales)

### 2.9 Protección de datos personales (A / E)

- Nuevo reglamento de la Ley 29733: **D.S. 016-2024-JUS**, vigente desde fines de marzo de 2025.
- Oficial de Datos Personales con cronograma por tamaño de empresa (grandes: 30 nov 2025; las demás por tramos posteriores; verificar art. 37).
- Notificación de incidentes a la autoridad en 48 horas (según fuente secundaria; verificar).
- **Implicancia:** un ERP con planillas trata datos sensibles. El diseño debe incluir registro de accesos, minimización, retención y exportación de datos.

Fuentes: [ANPD — D.S. 016-2024-JUS](https://www.gob.pe/institucion/anpd/normas-legales/6554453-16-2024-jus) · [CMS — ODP](https://cms.law/en/per/publication/designacion-del-oficial-de-proteccion-de-datos-obligacion-inicia-el-30-de-noviembre-del-2025)

### 2.10 Bancos (B)

- BCP Telecrédito: pagos masivos (haberes, proveedores, CTS) por archivo **txt o xml**; transferencias y Confirming en txt; existe Host-to-Host.
- **Las estructuras de archivo no son públicas**: se obtienen como cliente del banco. Plan: pedir las especificaciones a través del primer cliente que tenga cuenta empresarial y guardarlas en `specifications/integrations/bancos/`, si el contrato lo permite.

Fuente: [BCP — Host to Host](https://www.viabcp.com/empresas/cobranzas-y-pagos/telecredito/host-to-host)

### 2.11 Referencias técnicas (B / C)

| Referencia | Qué aporta | Nivel | Observación |
|---|---|---|---|
| Odoo `l10n_pe`, `l10n_pe_pos` (Community, LGPL-3) | Plan contable, ubigeo (1 875 distritos), tipos de documento, POS | B/C | Únicos `l10n_pe*` en el repositorio Community 19.0 |
| Odoo `l10n_pe_edi`, `l10n_pe_reports`, `l10n_pe_edi_stock`, `l10n_pe_reports_stock` (**Enterprise**) | CPE, PLE, GRE, kardex | B | Referencia funcional por documentación; código no auditable. El kardex estándar no guarda tabla 12 ni documento real |
| OCA/l10n-peru (AGPL-3.0) | — | Descartado | **Inactivo de hecho**: módulos solo en 7.0/8.0/12.0, último PR de 2020 |
| Greenter (PHP, MIT) | XML UBL 2.1, firma, SOAP, CDR, PDF | C | v5.5.0 (27-nov-2026), ~21 contribuidores, PHPStan/Psalm/SonarCloud; `UPGRADE-6.0.md` anuncia v6 solo UBL 2.1 y GRE 2022; `greenter/xmldsig` v6.0.0 (~1 M descargas) |
| Lycet (MIT) | API REST sobre Greenter | C | v1.4.0; para stacks no PHP |
| greenter/sunat-catalog, ubl-validator | Catálogos versionados y validación XSD | C | Fuente práctica de fechas de catálogos |
| Project OpenUBL xhandler-java / xhandler-rust (Apache-2.0) | Generación y firma UBL en JVM/Rust/WASM | C | Release 5.1.1 en GitHub; Maven Central en 5.0.2 (2024) |
| Librerías PLE/SIRE fuera de PHP | — | E | Ninguna supera 40★: construir en casa |

Fuentes: [Odoo 19 — Perú](https://www.odoo.com/documentation/19.0/es/applications/finance/fiscal_localizations/peru.html) · [OCA/l10n-peru](https://github.com/OCA/l10n-peru) · [Greenter](https://github.com/thegreenter) · [greenter/xml](https://packagist.org/packages/greenter/xml)

### 2.12 Mercado de ERP en Perú (E)

- No se encontró estudio independiente de cuota de mercado. Las cifras que circulan provienen de contenido comercial (Softland) que cita IDC, Gartner o Statista sin enlace al informe.
- Defontana, SAP Business One y Odoo aparecen como muy usados; Softland atribuye a Ofisis más de 35 000 empresas (sin verificar).
- **Implicancia:** elegir los ERP del benchmark por **acceso a material** (manuales, demos, formatos de importación) y no por una cuota de mercado que no podemos sustentar.
- **v0.3:** CONCAR es de Real Systems (B). Siigo es el único con precios públicos (USD 200–1 200/año sin IGV). En la capa CPE, Nubefact (OSE y PSE, desde S/ 70/mes, API REST JSON/TXT) es el patrón de referencia y Digiflow es el OSE nativo de Odoo. Proxy oficial por revisar: INEI "TIC en las Empresas 2023" (capítulo de uso de software).
- **Academia (C/D):** 18 tesis inventariadas (UDEP, UNI, USAT, ESAN, PUCP, ULima, UTP, UPN, UCSM, UWiener/UPSJB); aportan casos y levantamientos de procesos, no modelos de datos. La resistencia de usuarios es causa recurrente de fracaso.

Fuente: [Softland — proveedores ERP Perú](https://softland.com/pe/proveedores-erp-peru/)

### 2.13 Dominios cubiertos en la segunda ronda (resumen)

Detalle, evidencia y fuentes en el informe de v0.3.

| Dominio | Hallazgo clave | Evidencia |
|---|---|---|
| Regímenes | NRUS (no factura), RER 1,5 % con tope S/ 525 000 **en soles**, RMT hasta 1 700 UIT (10 %/29,5 %), RG 29,5 %; sin cambios 2025-2026 | E |
| Libros por tramo | Escala 300/500/1 700 UIT (E); inventario en unidades entre 500 y 1 500 UIT y costos + valorizado sobre 1 500 UIT (Informe SUNAT 135-2015, A) | A/E |
| IGV | 18 % general; MYPE restaurantes/hoteles 10,5 % en 2026 y 15 % en 2027 (SUNAT; Ley 32219 sin leer) | A, [NV] parcial |
| Bancarización | S/ 2 000 o US$ 500; sin medio de pago se pierden gasto y crédito fiscal | A |
| ICBPER / ISC | S/ 0,50 por bolsa (código 7152); ISC con tres sistemas, montos 2026 sin obtener | A / [NV] |
| Percepciones | Venta interna 2 %/0,5 %/1 %; importación 3,5/5/10 % ampliada por D. Leg. 1714 y montos mínimos por D.S. 104-2026-EF | A/E |
| Tesorería | ITF 0,005 %; CCI de 20 dígitos sin algoritmo de control publicado; BBVA hasta 2 000 proveedores por archivo | A |
| Inventarios | Formatos 12.1/13.1 por establecimiento y almacén con tablas 5/6/10/12; desmedros con aviso de 2 días hábiles (RS 237-2023) | A |
| Importaciones | Ad valorem 0/6/11 %, IGV + IPM, ISC, percepción; LGA modificada por D. Leg. 1711 y D.S. 076-2026-EF | A |
| Activos fijos | Tasas máximas 5/10/20/25 % (E); DL 1488 y Ley 31652 sin altas nuevas; doble libro NIC 16 / tributario | A/E |
| Datos de referencia | Ubigeo INEI (catálogo 13); CIIU Rev. 4 (1 principal + 2 secundarias); tablas PLE solo en PDF | A |

---

## 3. Principios de diseño que salen de la investigación

Son candidatos a reglas del `AGENTS.md` del repositorio de conocimiento:

1. **Todo parámetro regulatorio tiene vigencia.** Nada de tasas, UIT ni umbrales fijos en el código.
2. **Toda regla cita su norma** con número exacto y fecha de verificación.
3. **Los padrones se consultan, no se copian** (agentes de retención, buenos contribuyentes, etc.).
4. **Los catálogos SUNAT se versionan** junto con la versión del manual técnico.
5. **Las integraciones distinguen el mecanismo**: SOAP, REST síncrono, REST asíncrono con ticket, archivo bancario o proceso manual.
6. **El catálogo de cuentas es versionado y migrable** (PCGE 2019 → 2026).
7. **Datos sintéticos en todas las pruebas.**
8. **Los conceptos derivados se calculan, no se guardan**: asignación familiar, aporte mínimo EsSalud y topes salen de RMV o UIT con vigencia.
9. **Los catálogos se versionan por fuente** (CPE frente a GRE) y por fecha del Excel, no como tabla global.
10. **El documento de sustento real viaja con cada movimiento de inventario** (tipo, serie y número, código de tabla 12), nunca la secuencia interna.
11. **Las dependencias no oficiales son opcionales y reemplazables** (consultas DNI o TC por scraping, módulos de pago de Odoo).
12. **Las licencias se evalúan antes de reutilizar**: MIT, BSD y Apache se aceptan; AGPL y GPL requieren decisión explícita de Sagar.

---

## 4. Nueva línea G — Vigilancia normativa

| Elemento | Propuesta |
|---|---|
| Fuentes | [SUNAT — Resoluciones de Superintendencia](https://www.sunat.gob.pe/legislacion/superin/) · [El Peruano — Normas legales](https://busquedas.elperuano.pe/) · [CPE — guías y manuales](https://cpe.sunat.gob.pe/guias-y-manuales) · [MEF — CNC](https://www.gob.pe/institucion/mef/colecciones/4824-resoluciones-del-consejo-normativo-de-contabilidad) |
| Cadencia | Revisión semanal (30 min) |
| Registro | `regulations/changelog.md`: fecha, norma, resumen, fichas afectadas |
| Disparador | Cada norma nueva marca las fichas afectadas como "por revisar" |
| Temas abiertos | Ver tabla siguiente |

| Tema | Qué vigilar | Fuente |
|---|---|---|
| Reforma SPOT y retenciones | RS que modifiquen anexos de la RS 183-2004 o designen agentes | SUNAT Superintendencia, El Peruano |
| CPE 2027 | Anexos de la RS 000048-2026 y nuevas postergaciones antes del 1-abr-2027 | SUNAT, cpe.sunat.gob.pe |
| Catálogos | Nuevas versiones de los Excel de validación CPE y GRE | cpe.sunat.gob.pe (manual), releases de greenter/sunat-catalog |
| RMV segundo tramo | D.S. del primer semestre de 2027 y nueva versión de PLAME | El Peruano, SUNAT PDT |
| AFP | Comisiones, prima y RMA por devengue | SBS |
| IGV MYPE restaurantes | Prórroga o cambio después de 2027 | Congreso, El Peruano |
| Percepciones | Lista trimestral de exceptuados y montos fijos por subpartida | El Peruano (D.S. del MEF), SUNAT Aduanas |
| SIRE | Cronograma para no principales y versiones de la API | SUNAT, cpe.sunat.gob.pe |
| Aduanas | Nueva Ley General de Aduanas en proyecto | Congreso, SUNAT |
| Padrones | Fecha de modificación de agentes de retención y buenos contribuyentes | sunat.gob.pe/descarga |

---

## 5. Plantilla de ficha (v0.2)

```markdown
---
id: PE-TAX-001
titulo: Detracciones (SPOT)
dominio: tributacion
modulos: [compras, ventas, tesoreria, contabilidad]
normas:
  - RS 183-2004/SUNAT y modificatorias
vigente_desde: 2004-xx-xx
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador        # borrador | revisado-interno | validado-especialista | obsoleta
validado_por: null
---

## Definición funcional
## Ámbito y condiciones
## Excepciones
## Fórmulas y parámetros (con vigencia)
## Entidades y estados
## Integraciones (mecanismo)
## Impacto contable (cuentas PCGE 2019 / 2026)
## Casos de prueba (datos sintéticos)
## Preguntas abiertas para el especialista
```

---

## 5.1 Fichas candidatas

> **Histórico.** El estado actual de las fichas, escritas y planificadas, está en `docs/registro-fichas.md`. Esta tabla no se actualiza.

Además de las tres piloto (detracciones, CPE factura, SIRE ventas):

| ID | Ficha | Prioridad |
|---|---|---|
| PE-TAX-010 | Régimen tributario con vigencia y fórmula de pago a cuenta | P0 |
| PE-TAX-011 | Tasa IGV por año y contribuyente (MYPE restaurantes/hoteles) | P0 |
| PE-TAX-012 | Percepciones en venta interna (2 %/0,5 %/1 %, cargos 51-53, comprobante 40) | P0 |
| PE-TAX-013 | Percepción en importación (D. Leg. 1714, D.S. 104-2026-EF) | P1 |
| PE-TAX-014 | Bancarización y medio de pago en cuentas por pagar | P0 |
| PE-TAX-015 | ICBPER | P1 |
| PE-TAX-016 | ISC (tres sistemas, base del IGV) | P1 |
| PE-TRE-001 | Tipo de cambio SBS desde la API BCRP | P0 |
| PE-TRE-002 | Cuenta de detracciones BN: TXT masivo, constancia, liberación y recaudación | P0 |
| PE-TRE-003 | Adaptador de pagos masivos por banco | P0 |
| PE-TRE-004 | Validación de CCI | P1 |
| PE-TRE-005 | Factura negociable y factoring (CAVALI) | P1 |
| PE-LAB-001 | Tabla RMV y conceptos derivados | P1 |
| PE-LAB-002 | Exportación PLAME por versión | P1 |
| PE-LAB-003 | Aportes AFP/ONP/EsSalud con tasas por devengue y RMA | P1 |
| PE-LAB-004 | Régimen laboral (general, REMYPE, agrario, CAS) | P1 |
| PE-INV-001 | Kardex 12.1/13.1 por almacén con tablas 5/6/10/12 | P1 |
| PE-INV-002 | Desmedros (RS 237-2023, tope 10 UIT) | P1 |
| PE-IMP-001 | Expediente de importación y costeo de DAM | P1 |
| PE-AF-001 | Doble libro de activos y regímenes de depreciación | P1 |
| PE-REF-001 | Catálogos CPE/GRE versionados por fecha de Excel | P0 |
| PE-REF-002 | Réplica local del padrón reducido RUC | P0 |
| PE-REF-003 | Ubigeo INEI versionado | P1 |

## 5.2 Pendientes priorizados

| # | Pendiente | Por qué | Prioridad |
|---|---|---|---|
| 1 | ~~Extraer el layout oficial del instructivo de pago masivo de detracciones v3~~ Hecho: `knowledge/treasury/PE-TRE-002` (instructivo de 2015; tablas de códigos desactualizadas) | Bloquea PE-TRE-002 | P0 |
| 2 | ~~Leer los anexos de la RS 000048-2026 y la RS 000143-2026~~ Hecho: `knowledge/electronic-invoicing/PE-CPE-001` (vigencia 1-ene-2027; designaciones 1-abr-2027) | Define el roadmap CPE 2027 | P0 |
| 3 | Descargar a mano los Excel de validación CPE/GRE y el padrón OSE/PSE vigente | Cloudflare bloquea la automatización | P0 |
| 4 | ~~Confirmar con norma el art. 65 LIR, la RS 234-2006 consolidada y el cronograma SIRE de no principales~~ Hecho: `knowledge/accounting/PE-ACC-001` (escala 300/500/1 700 UIT; no principales en SIRE desde enero de 2025; todos desde octubre de 2026) | Matriz de obligaciones (fase 1) | P0 |
| 5 | ~~Leer la Ley 32219 y verificar el D.S. 205-2026-EF en El Peruano~~ Hecho: `knowledge/taxation/PE-TAX-011` (IGV 8 % + IPM = 10,5 % en 2026; 12 % + IPM = 15 % en 2027) y `PE-TAX-012` (listado de entidades exceptuadas desde 1-oct-2026; anexo del MEF por bajar) | Tasa IGV MYPE y exceptuados de percepción | P0 |
| 6 | ~~Revisar RS SUNAT posteriores a septiembre de 2026~~ Hecho: `regulations/changelog.md` (hasta RS 000233-2026; reforma SPOT y retenciones sin norma al 4-dic-2026) | Detectar la reforma SPOT y retenciones | P0 |
| 7 | ~~Obtener el Anexo 3 de PLAME 4.7, tablas 21/22 y layout de AFPnet~~ Hecho: `knowledge/payroll/PE-LAB-002` (4.7 no cambia estructuras; 37 tablas paramétricas al 30-11-2026; AFPnet de 141 posiciones; "NV Unión Vida" es código histórico, fusionada con Prima en 2006) | Bloquea el motor de planillas | P1 |
| 8 | ~~Confirmar tasas AFP y RMA de diciembre de 2026 en la SBS~~ Parcial: `knowledge/payroll/PE-LAB-003` (tabla SBS de agosto de 2026; la web de la SBS bloquea clientes automáticos; diciembre por confirmar a mano) | Hoy solo fuente E | P1 |
| 9 | ~~Leer arts. 21, 22, 35 y 62 del Reglamento LIR y LIR~~ Hecho: `knowledge/fixed-assets/PE-AF-001`, `knowledge/inventory/PE-INV-002` y `PE-ACC-001` actualizada (art. 35: ingresos del ejercicio anterior con UIT del ejercicio en curso) | Kardex, valuación y activos | P1 |
| 10 | Pedir a la CCE o a un banco el algoritmo del CCI y, vía primer cliente, los layouts bancarios | Validación y pagos | P1 |
| 11 | ~~Revisar INEI TIC 2023 (uso de software) y abrir cada tesis citada~~ Hecho: `research/casos-industria/inei-tic-empresas-2023-uso-erp.md` (9,6 % de empresas con ERP) y `research/academico/tesis-erp-peru.md` (17 de 22 verificadas + 5 nuevas; ninguna con modelo E-R) | Benchmark y academia | P2 |
| 12 | ~~Documentar Odoo Enterprise `l10n_pe_edi` y partners SAP B1 en Perú~~ Hecho: `research/casos-industria/benchmark-odoo-enterprise-y-sap-b1-peru.md` (Odoo 19 no documenta retenciones, percepciones ni SIRE por API; SAP B1 depende de add-ons) | Benchmark | P2 |

---

## 5.3 Fe de erratas del informe de investigación

El informe `research/informes/conocimiento-erp-mercado-peruano/informe.md` se conserva como estaba; estas correcciones prevalecen:

| Dato del informe | Corrección | Fuente |
|---|---|---|
| "UNI 2023: una microempresa cumplió el 31 % de los FCE" | La URL citada es otra tesis (UNI 2025, TIC en una minera). El 31 % viene de una tesis de la U. La Salle (Arequipa, 2023), aún sin abrir | `research/academico/tesis-erp-peru.md` |
| Tesis de ESAN | Es un artículo de 2008, no una tesis | ídem |
| Tasas de depreciación "solo con fuente E" | Confirmadas en el art. 22 del Reglamento LIR | PE-AF-001 |
| "IGV MYPE: 10,5 % vs. 8 %, sin resolver" | Las dos cifras son correctas: 8 % es solo IGV; 10,5 % incluye el IPM | PE-TAX-011 |
| "D.S. 205-2026-EF: lista de exceptuados, solo blog" | Confirmado en El Peruano; son entidades, no bienes | PE-TAX-012 |
| "Ingresos del ejercicio anterior o en curso (art. 35)" | Ejercicio precedente, con UIT del ejercicio en curso | PE-ACC-001 |
| "No hay cuota de mercado de ERP" | Sigue sin cuota por proveedor, pero el INEI mide adopción: 9,6 % de empresas con ventas ≥ 50 UIT | `research/casos-industria/` |

---

## 6. Plan de ejecución ajustado

| Fase | Semanas | Alcance | Salida |
|---|---|---|---|
| 0 | 1 | Crear repo, plantilla, vigilancia normativa, 3 fichas piloto | Plantilla validada con Sagar |
| 1 | 2–3 | Caracterización empresarial (regímenes, umbrales en UIT, obligaciones por régimen) | Matriz de obligaciones |
| 2 | 4–6 | P0: CPE, SIRE, retenciones/detracciones/percepciones, PCGE | Fichas P0 + catálogos en `reference-data/` |
| 3 | 7–8 | P0: tesorería, compras, ventas (flujos con excepciones) | Diagramas de flujo + casos de prueba |
| 4 | 9 | Validación con contador aliado | Fichas P0 en estado "validado-especialista" |
| 5 | 10–12 | Benchmark (Odoo, Starsoft, CONCAR, Softland/Ofisis, Defontana, Siigo, SAP B1; capa CPE: Nubefact, Digiflow) y P1 según el primer cliente | Informe de benchmark + prioridades P1 |

Sigue siendo referencial. P1 (inventarios, importaciones, planillas, producción, activos) se prioriza según los clientes que lleguen.

---

## 7. Decisiones pendientes (para Sagar)

1. ¿Se aprueba crear el repositorio `erp-engineering-peru` y dónde se aloja?
2. ¿Hay presupuesto o un contador aliado para la validación (fase 4)?
3. ¿Cuántas horas semanales se asignan a esta investigación?
4. ¿Qué cliente o industria actual define las prioridades P1?
