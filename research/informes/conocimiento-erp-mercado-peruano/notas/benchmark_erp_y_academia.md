# Benchmark de ERP con presencia en Perú e inventario académico peruano sobre implementación de ERP (a diciembre de 2026)

Niveles de evidencia: A = oficial (SUNAT, INEI, documentación del Estado); B = documentación oficial del ERP o proveedor (manuales, documentación técnica); C = repositorio maduro (repositorios universitarios, ALICIA); D = especialistas o usuarios (tesis de casos, foros, reseñas); E = fuente secundaria o marketing (blogs del proveedor, notas de prensa, agregadores). Las páginas de precios del propio proveedor se marcan como B y E: son oficiales, pero son material comercial que puede cambiar.

Método y límites: unas 20 consultas (búsquedas y lecturas web) el 2026-12-04. cpe.sunat.gob.pe devolvió HTTP 403 y gob.pe/INEI devolvió HTTP 418, así que no se pudo leer en línea el padrón vigente de OSE ni el informe TIC 2023 del INEI. Los resúmenes de búsqueda de ALICIA y de los repositorios no siempre dejan claro qué URL corresponde a qué título; esas correspondencias se marcan como "no verificadas".

## 1. Benchmark funcional de ERP con presencia en Perú

### Takeaway
El mercado peruano de ERP para pymes y medianas empresas lo dominan suites locales con origen contable (CONCAR de Real Systems, Starsoft), suites regionales (Softland/Ofisis de origen chileno, Defontana, Siigo) y Odoo con localización oficial. Todas compiten por el cumplimiento local: PLE, SIRE, CPE vía OSE/PSE y planillas según la ley laboral peruana. Solo Siigo y Softland publican precios. La documentación funcional pública más rica es la de Odoo (localización l10n_pe). La de los proveedores locales se limita a temarios de cursos y páginas comerciales.

### Cited Findings

**CONCAR – Real Systems (propiedad confirmada)**
- CONCAR es producto de Real Systems (realsystems.com.pe), que publica temarios de cursos de "CONCAR CB Básico/Avanzado" y "CONCAR SQL Básico" en su propio dominio [B] — [Temario CONCAR CB Básico](https://realsystems.com.pe/wp-content/uploads/2021/07/1.TEMARIO-CONCAR-CB-BASICO.pdf); [Temario CONCAR SQL Básico](https://realsystems.com.pe/wp-content/uploads/2021/07/1.TEMARIO-CONCAR-SQL-BASICO.pdf); [Temario CONCAR CB Avanzado (2022)](https://realsystems.com.pe/wp-content/uploads/2022/05/TEMARIO-CONCAR®-CB-AVANZADO.pdf)
- Real Systems se presenta como software "100% peruano" con más de 31 años en el mercado y más de 30 módulos para declaraciones tributarias. Menciona ediciones CONCAR CB, CONCAR SQL y funcionalidad CONCAR SIRE, además de e-concar net, rs fina, e-placar (planillas), CRM, un ERP logístico y FACWEB, un facturador en la nube [E, notas patrocinadas en el medio de la CCL] — [CCL Conectados: ERP indispensables según Real Systems](https://lacamara.pe/por-que-los-sistemas-erp-se-han-vuelto-indispensables-para-el-crecimiento-empresarial-segun-real-systems/); [CCL: Real Systems en Tributa CCL 2025](https://lacamara.pe/real-systems-promueve-la-transformacion-digital-contable-en-el-seminario-nacional-de-tributacion-2025-tributa-ccl/); [CCL: CONCAR Day](https://lacamara.pe/real-systems-celebra-el-concar-day-en-homenaje-al-dia-del-contador-ccl/)
- Real Systems presentó nuevas soluciones en el ERP Summit Perú [E] — [Portal ERP](https://portalerp.com/pe/noticia/real-systems-presentara-nuevas-soluciones-en-el-erp-summit-peru)
- Hay tesis peruanas de caso que usan CONCAR (UWiener, UPSJB, UPN), lo que es un indicio de adopción en pymes y estudios contables [C/D] — [UWiener](https://repositorio.uwiener.edu.pe/bitstreams/69bb701f-73e7-4792-9ee6-bdeb113c2042/download); [UPSJB](https://repositorio.upsjb.edu.pe/backend/api/core/bitstreams/3ba3abe8-cb6d-41af-9175-7a0b9f5c09b3/content); [UPN](https://repositorio.upn.edu.pe/backend/api/core/bitstreams/95111f26-0d33-4b46-8021-d59fcd3631b5/content)

**Starsoft (Lima, fundada en 1998)**
- Sitio oficial: STARSOFT Gold Edition (compras, inventario, ventas, contabilidad, planillas, activo fijo, Factron, cuentas por cobrar, e-commerce); STARSOFT PYMES; módulos de Contabilidad (libros, EEFF, archivos PLE), Planillas (ley laboral peruana) y Costos (industriales y exportadores); apps y portales web; Factron (CPE: facturas, retenciones y percepciones). Anuncia un "Gestor Electrónico SIRE con IA" y un "Validador de CPE con la SUNAT". No publica precios (solo cotización). No precisa si el despliegue es en la nube o local, aunque usa el lema "Tu empresa desde la nube" [B/E] — [starsoft.com.pe](https://www.starsoft.com.pe/)
- Logos de clientes publicados (23), entre ellos Alinorte, Amrop, BPZ Energy, Costamar, Cotecna, Furukawa, Intcomex, Lab Nutrition, Multident y Silcar Autos [E: logos sin caso documentado] — [starsoft.com.pe](https://www.starsoft.com.pe/)
- Fundación en 1998 y sede en San Miguel, Lima, según un perfil de marca [E] — [Brandfetch](https://brandfetch.com/starsoft.com.pe.md)
- Tesis peruanas de implementación de Starsoft en estudios contables (UPN, UWiener), una de ellas con conciliación bancaria automatizada [C/D] — [UPN](https://repositorio.upn.edu.pe/backend/api/core/bitstreams/99768746-7624-4308-bcc9-5e7bb873c13f/content); [UWiener](https://repositorio.uwiener.edu.pe/bitstreams/4fba33c5-0692-4dd1-97ec-bc7c34411bd5/download)

**Softland / Ofisis (Grupo Softland, de origen chileno)**
- Ofisis ERP: Finanzas y Contabilidad, Clientes y Facturación, Compras, Inventario y Proyectos, Producción y MRP. Ofisis Personas: Planillas, Capital Humano y Control de Asistencia (en la nube). También Softland CRM, BPO, Ecommerce, "Softland Pedidos IA" y Marketplace [B/E] — [Softland Perú](https://softland.com/pe/?p=29804); [Ofisis ERP](https://softland.com/pe/productos/ofisis-erp/)
- Clientes peruanos citados en testimonios y casos: Intercorp, Cipsa, Cabify, Bitel, Megacentro, Inmobiliaria Morada, ETNA, Volvo, Pa Perú y Qorikallpa [E] — [Softland Perú](https://softland.com/pe/?p=29804)
- Tres modalidades de licencia: suscripción en la nube, on-premise y alquiler on-premise. Un buscador mostró un paquete "Core" de 4,840 USD de implementación (pago único), 8 semanas, 3 usuarios y 328 USD al mes. **No se confirmó**: al leer la página no apareció la tabla [E, sin verificar] — [Softland ERP Perú](https://softland.com/pe/?p=31376)
- Ofisis GO es la oferta para pequeñas empresas. Softland ERP Web se lanzó en 2024 empezando por el módulo de Nómina [E] — [Softland blog](https://softland.com/pe/software-erp-gestion-empresarial/); [Perú Retail](https://www.peru-retail.com/?p=180804)

**Defontana (chileno, 100% en la nube)**
- Precios en UF (unidad chilena) y diferentes por país. Para Perú los planes Gold, Platinum y Black figuran como "precio a consultar" [E, agregador] — [Guía de Software](https://www.guiadesoftware.com/software/defontana); [Capterra](https://www.capterra.com/p/196372/Defontana-ERP/)
- En 2024 lanzó en Perú "Defontana Contadores", conectado con SUNAT y SIRE [E] — [Portal ERP](https://portalerp.com/pe/noticia/defontana-introduce-solucion-contable)

**Siigo Perú (colombiano, en la nube)**
- Precios públicos en USD al año, sin IGV: Nube Facturador 200; Nube Emprendedor 420; Nube Premium 1,200; Nube Contador 500 (libros oficiales y reportes SIRE, empresas ilimitadas). POS: Esencial 250, Inicio 400, Avanzado 600 (5,000, 8,000 y 10,000 SKU). Incluye sincronización con SUNAT, CPE, conciliación bancaria y multimoneda PEN/USD [B/E] — [Siigo Perú: planes y precios](https://www.siigo.com/pe/precios-siigo/)

**Odoo (localización oficial para Perú)**
- `l10n_pe` contiene el plan contable, los impuestos y los tipos de documento. `l10n_pe_edi` contiene los CPE de SUNAT. Hay tres vías de firma y envío: el servicio IAP de Odoo (incluye el certificado), **Digiflow como OSE** o SUNAT directo (las dos últimas requieren un certificado .pfx). Se exige el código de establecimiento anexo de SUNAT ("0000" por defecto). Hay documentación para las versiones 14 a 20 [B] — [Odoo 19.0 Perú](https://www.odoo.com/documentation/19.0/es/applications/finance/fiscal_localizations/peru.html); [Odoo 17.0](https://www.odoo.com/documentation/17.0/es/applications/finance/fiscal_localizations/peru.html); [Odoo 20.0](https://www.odoo.com/documentation/20.0/applications/finance/fiscal_localizations/peru.html)
- Módulo comunitario `l10n_pe_edi_odoofact`: emite a través de Nubefact (requiere cuenta pagada) facturas, boletas, notas y comprobantes de retención y percepción [D] — [Odoo Apps v18](https://apps.odoo.com/apps/modules/18.0/l10n_pe_edi_odoofact)
- Partners peruanos en el directorio de Odoo: AdaptaPro EIRL, SIM EIRL, Ganemo [E] — [AdaptaPro](https://www.odoo.com/es/partners/adaptapro-eirl-4504859); [SIM EIRL](https://www.odoo.com/es/partners/sim-eirl-26008310); [Ganemo](https://www.odoo.com/customers/ganemo-2996254)

**SAP Business One (mediante partners)**
- Sin datos de partners peruanos verificados en esta pasada. Sí hay evidencia académica de implementaciones en Perú: una empresa pública en 2025, Woden del Perú, una distribuidora farmacéutica, G4S Perú en la nube y un grupo de empresas (PUCP). Ver la sección 4 [C/D].

**Formatos de importación y exportación (transversal)**
- Starsoft (Contabilidad) y CONCAR (por sus temarios y su módulo SIRE) generan archivos PLE y SIRE. Siigo Nube Contador genera "libros oficiales y reportes SIRE" [B/E] — [Starsoft](https://www.starsoft.com.pe/); [Siigo](https://www.siigo.com/pe/precios-siigo/)

### Inferences
- El "núcleo duro" de cumplimiento que todo ERP peruano cubre es: plan contable (PCGE), PLE/SIRE, CPE (UBL 2.1 vía OSE/PSE o SUNAT), retenciones y percepciones, guías de remisión y planillas (PLAME). Es el mínimo funcional para cualquier producto de una software factory peruana.
- Los proveedores locales (CONCAR, Starsoft) nacieron contables y crecieron hacia ERP. Los regionales (Softland, Defontana, Siigo) llegan con nube y suscripción. Odoo es el único con documentación funcional pública detallada y reutilizable como referencia de diseño.
- Que Odoo nombre a Digiflow como OSE integrado de forma nativa sugiere que Digiflow es un actor relevante en la integración OSE para ERP extranjeros.

### Gaps
- CONCAR: no se halló lista oficial actual de módulos, precios ni manual de usuario público (solo temarios de 2021–2022, **datos antiguos**).
- SAP Business One: no se verificaron partners peruanos (p. ej., en el directorio de SAP), ni la localización ni el add-on de CPE que usan.
- Contasis y otros locales (p. ej., Sispla, Alegra Perú): no se investigaron por límite de consultas.
- Integraciones bancarias (formatos de pago masivo BCP, BBVA, Interbank) y formatos de importación concretos de cada ERP: no se halló documentación pública.
- Casos de clientes con métricas (no solo logos): ninguno verificable.

## 2. Proveedores de CPE / OSE / PSE: APIs, precios y padrón oficial

### Takeaway
SUNAT mantiene padrones oficiales de OSE y PSE en PDF, pero el portal cpe.sunat.gob.pe bloqueó la lectura automática y el PDF indexado ya no es vigente. Nubefact es la referencia más útil para el diseño de APIs: tiene precios públicos y una API REST JSON/TXT documentada, y está autorizada como OSE y PSE. El número de OSE autorizados ronda los 16 según el marketing de Sovos, una cifra sin fecha ni verificación oficial.

### Cited Findings
- Padrón oficial de OSE (PDF de SUNAT). Una versión indexada dice "Actualizado al 17/03/2025". En el PDF descargado solo se leyeron contactos de Sovos, eFact y Esconcorp [A, posiblemente desactualizado] — [Padrón OSE SUNAT](https://www.sunat.gob.pe/padronesnotificaciones/ose/ose-281217.pdf)
- Según los fragmentos de búsqueda, ese padrón lista a Bizlinks (autorizado desde el 15/06/2018), Nubefact (desde el 02/04/2019), Efact, Digiflow y Sovos [A vía resumen de búsqueda, no leído íntegramente] — [Padrón OSE SUNAT](https://www.sunat.gob.pe/padronesnotificaciones/ose/ose-281217.pdf)
- Lista oficial de OSE sancionados (actualizada al 08/05/2025) [A] — [OSE sancionados](https://www.sunat.gob.pe/padronesnotificaciones/ose/ose-sancionados.pdf)
- Padrón de PSE [A] — [PSE SUNAT](https://www.sunat.gob.pe/orientacion/padrones/pse/ProveedoresServiciosElectronicos-PSE.pdf); portal de aliados: [OSE](https://cpe.sunat.gob.pe/aliados/ose), [PSE](https://cpe.sunat.gob.pe/aliados/pse) (HTTP 403 al leerlos)
- Manual técnico de operatividad OSE v5.1: incluye padrones públicos de contribuyentes y asociados por OSE [A] — [Manual técnico OSE v5.1](https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual%20tecnico%20de%20operatividad%20OSE%20v5.1.docx%20update%20%281%29.docx); [Manual de homologación OSE (2017, antiguo)](https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual%20de%20homologaci%C3%B3n%20OSE%20noviembre_2017%20ajuste_0%20%281%29.pdf)
- Nuevos obligados a usar SEE-OSE desde el 01.07.2026 (Resolución de Superintendencia 000048-2026) [A] — [RS 000048-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000048-2026.pdf)
- Sovos dice haber sido el primer OSE certificado y forma parte de "16 operadores certificados" (sin fecha) [E] — [Sovos OSE Perú](https://sovos.com/pe/iva/productos/sovos-ose/)
- En 2018 había 6 OSE autorizados (**dato antiguo**) [E] — [Andina](https://andina.pe/ingles/noticia-factura-conoce-los-beneficios-contar-un-operador-servicios-electronicos-705757.aspx)
- **Nubefact**, autorizada como OSE y PSE. Precios con IGV: NubeFacT Online desde S/70 al mes o S/700 al año (500 documentos al mes, usuarios y locales ilimitados); integración TXT/JSON (API REST) desde S/70 al mes; validación XML OSE por WebService S/40 al mes o S/400 al año (500 documentos al mes); reseller PSE y OSE bajo cotización (mínimo S/40 al mes). Ejemplos de código en PHP, C#, Java, Python, Ruby, VFP, PowerBuilder, etc. Cubre facturas, boletas, NC/ND, retenciones, percepciones y guías de remisión del remitente [B/E] — [Nubefact precios](https://www.nubefact.com/precios); [Nubefact integración](https://www.nubefact.com/integracion); [Validación XML OSE](https://www.nubefact.com/ose-validacion-xml)
- Hay un wrapper .NET de terceros para la API de Nubefact (NuGet NubeFactDotNet) [D] — [NuGet](https://packages.nuget.org/packages/NubeFactDotNet)
- Bizlinks publica un brochure OSE (2024) [E] — [Bizlinks brochure OSE](https://bizlinks.com.pe/wp-content/uploads/2024/04/Brochure-OSE-corta-V1-min.pdf)

### Inferences
- Para diseñar una API de CPE, el modelo de Nubefact (un solo endpoint REST con JSON o TXT plano, sin que el cliente maneje UBL ni firma) es el patrón de referencia del mercado pyme. La validación OSE separada (XML por WebService) es el patrón para quien genera su propio UBL.
- La obligación SEE-OSE desde julio de 2026 para nuevos obligados amplía el mercado de integraciones OSE.

### Gaps
- Lista vigente y completa de OSE/PSE a diciembre de 2026: no se pudo leer (403 y PDF no extraíble). Hay que descargarla a mano desde cpe.sunat.gob.pe/listado-de-contribuyentes.
- APIs públicas y precios de Efact, Digiflow y Bizlinks: no verificados en esta pasada.
- Validex: sin evidencia de que esté autorizado.

## 3. Evidencia de cuota de mercado o adopción de ERP en Perú

### Takeaway
Se confirma lo que ya se sabía: **no hay ningún estudio independiente y verificable de cuota de mercado de ERP por proveedor en Perú**. Las cifras que circulan (65% de medianas y grandes empresas con ERP, 55% que planea invertir) vienen de blogs de proveedores que citan a la CCL o a IDC sin enlace al original, y se contradicen entre sí. El INEI publica "Tecnologías de Información y Comunicación en las Empresas" (módulo TIC de la Encuesta Económica Anual), que tiene un capítulo de "uso de software", pero no se pudo verificar si desagrega ERP.

### Cited Findings
- Serie INEI "Perú: Tecnologías de Información y Comunicación en las Empresas", edición 2023, basada en el módulo TIC de la EEA. Cubre empresas con ventas mayores a 150 UIT e incluye un capítulo de "Uso de software" por actividad [A, el contenido ERP no se verificó] — [gob.pe INEI TIC Empresas 2023](https://www.gob.pe/es/institucion/inei/informes-publicaciones/7820458-peru-information-and-communication-technologies-in-companies-2023); ediciones anteriores: [Lib1815](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1815/libro.pdf), [Lib1906](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1906/libro.pdf), [Lib2011](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib2011/libro.pdf)
- EEA 2014: 92.4% de empresas usaban computadora, 88.7% internet, 13.3% intranet y 4.6% extranet (**dato antiguo**, sin ERP) [A vía resumen] — [INEI](https://www.inei.gob.pe/media/MenuRecursivo/publicaciones_digitales/Est/Lib1348/Libro.pdf)
- Softland atribuye a la CCL (2023) que "el 65% de las medianas y grandes empresas peruanas utilizan algún ERP". Otros posts de la misma fuente citan cifras distintas del mismo "estudio" [E, no verificable] — [Softland: proveedores ERP Perú](https://softland.com/pe/proveedores-erp-peru/); [Softland: guía ERP](https://softland.com/pe/guia-software-erp-negocios-peruanos/)
- Citas de "IDC Perú/Latinoamérica" (62% en transformación digital; 55% planea aumentar su inversión en ERP), sin enlace al informe original [E, no verificable] — [sites.google.com (sitio SEO)](https://sites.google.com/view/software-erp-impulsa-negocio/inicio)
- Gestión: "Perú en el top 5 de países con mayor demanda de ERP en América Latina" (nota antigua, fecha no verificada) [E] — [Gestión](https://gestion.pe/tecnologia/peru-top-5-paises-mayor-demanda-erp-america-latina-129566-noticia/)
- Statista Market Insights estima ingresos de software ERP en Perú (modelo propietario, de pago) [E/D] — [Statista ERP Perú](https://statista.com/outlook/tmo/software/enterprise-software/enterprise-resource-planning-software/peru)
- NTT DATA: estudio regional de ERP inteligente con 47 líderes de seis países, Perú incluido, sin desagregación por país [E] — [NTT DATA](https://dam.nttdata.com/api/public/content/erp-inteligente-y-su-adopcion-para-la-transformacion-digital-en-america-latina)
- La tesis PUCP CENTRUM de Tello (2011) analiza la industria peruana de ERP, pero no da cuotas de mercado [C, **antigua**] — [Plan estratégico para el Software ERP en el Perú](http://hdl.handle.net/20.500.12404/29365)

### Inferences
- Como aproximación de adopción, las tesis de caso indican qué productos se usan en pymes: CONCAR y Starsoft aparecen repetidamente en tesis de contabilidad, y SAP B1 en tesis de ingeniería y gestión. Es un indicio cualitativo, no una cuota.
- El proxy oficial más sólido sería el capítulo "Uso de software" del INEI TIC Empresas, si desagrega "software de gestión/ERP". Conviene revisarlo a mano.

### Gaps
- No hay estudios de IDC, Gartner, COMEX ni PRODUCE con cuota por proveedor en Perú.
- El PDF del INEI TIC Empresas 2023 no se pudo leer (HTTP 418).

## 4. Tesis y estudios peruanos sobre implementación de ERP

### Takeaway
Hay abundante producción en repositorios peruanos, sobre todo tesis de caso (pymes, SAP B1, Starsoft, CONCAR, Oracle EBS) y algunos trabajos de factores críticos de éxito (FCE) en UDEP, UNI, ESAN y USAT. Un hallazgo cuantitativo destacable: en una microempresa de Arequipa solo se cumplió el 31% de los FCE (UNI, 2023). La resistencia de los usuarios aparece como causa recurrente de fracaso (USAT, 2017).

### Cited Findings
Inventario (año / universidad / aporte). [C] salvo indicación. "URL no verificada" significa que la correspondencia título–URL viene del resumen de búsqueda y no se abrió el documento.

1. **Farro Orrego, M., "Sistemas ERP en el Perú" (orientado a pymes)**, UDEP, año no verificado. Aporte: proceso de selección entre las opciones del mercado local, metodología y FCE — [PIRHUA ING_454](https://pirhua.udep.edu.pe/bitstream/handle/11042/1220/ING_454.pdf)
2. **Flores-Chamba, E., "Alternativas de implementación de un sistema ERP en una pyme agroindustrial peruana"**, UDEP, 2014. Aporte: metodología para pymes, FCE y casos de éxito — [PIRHUA ING_541](https://pirhua.udep.edu.pe/bitstream/handle/11042/2043/ING_541.pdf) (URL no verificada)
3. **"ERP: adquisición, metodología de implementación, factores críticos de éxito, experiencia peruana"**, UNI, año no visible. Aporte: FCE y metodología en contexto peruano — [UNI handle 2147](https://repositorio.uni.edu.pe/handle/20.500.14076/2147)
4. **FCE en una microempresa de Arequipa**, UNI, 2023. Aporte: solo se cumplió el 31% de los FCE — [UNI ticlavilca_al.pdf](https://repositorio.uni.edu.pe/bitstream/20.500.14076/28673/1/ticlavilca_al.pdf) (URL no verificada)
5. **Factores organizacionales críticos del ERP en una ferretería de Chiclayo**, USAT, 2017. Aporte: por qué los usuarios no aceptan el sistema (resistencia al cambio) — [USAT](https://repositorio.usat.edu.pe/bitstreams/bef7b0b1-99a0-4908-afaa-12b595ab6a7f/download)
6. **"El impacto de los factores críticos de éxito en la implementación de sistemas integrados de ERP"**, ESAN, año no visible. Aporte: FCE en pymes — [ALICIA ESAN](https://alicia.concytec.gob.pe/vufind/Record/ESAN_da38868eab1239e23991dfdeb05a282c)
7. **Tello Canchapoma, Y., "Plan estratégico para el Software ERP en el Perú"**, PUCP CENTRUM, 2011 (antigua). Aporte: diagnóstico de la industria ERP peruana, SaaS frente a producto y estrategias (ERP verticales, certificación de consultores) — [handle 20.500.12404/29365](http://hdl.handle.net/20.500.12404/29365)
8. **Propuesta de implementación de un ERP para ventas e inventarios**, PUCP, año no visible. Aporte: levantamiento de procesos de ventas e inventario y estudio económico — [PUCP](https://repositorio.pucp.edu.pe/items/62637d7a-a568-4980-9bd4-27b84b98b270/full)
9. **Salida a producción de SAP Business One en un grupo de empresas**, PUCP, año no visible. Aporte: go-live multiempresa — [PUCP handle 24330](https://tesis.pucp.edu.pe/repositorio/handle/20.500.12404/24330) (URL no verificada)
10. **Implementación de un sistema ERP en Italpet S.A.C.**, Universidad de Lima, 2022. Aporte: caso de pyme industrial — [ALICIA RULI](https://alicia.concytec.gob.pe/vufind/Record/RULI_bb7e3d2f7ea7ad008ce80998b379dee6) (URL no verificada)
11. **"Implementación SAP R/3 PSP Brasil"**, Universidad de Lima, 2018 (suficiencia profesional). Aporte: experiencia de consultor peruano en un proyecto SAP — [handle 20.500.12724/8395](https://hdl.handle.net/20.500.12724/8395)
12. **Reimplementación de Oracle EBS R12 para la solución financiera y contable de una empresa comercial mayorista**, UTP, 2021. Aporte: lecciones de una reimplementación (segunda vuelta tras una primera implementación) — [ALICIA UTP](https://alicia.concytec.gob.pe/vufind/Record/UTPD_680afcc6dadd816477cd140612fe18c3/Details) (URL no verificada)
13. **Implementación de SAP Business One en una empresa pública peruana**, UPN, Lima, 2025 (experiencia profesional) [C/D] — [UPN](https://repositorio.upn.edu.pe/backend/api/core/bitstreams/64db86f2-220b-42e5-b6ae-9047186ab114/content) (URL no verificada)
14. **SAP Business One y el proceso de compras en Woden del Perú S.A.C.**, 2022 (suficiencia profesional, indexada en el agregador de la U. de Chile) [C/D] — [Repositorios Latinoamericanos](https://repositorioslatinoamericanos.uchile.cl/handle/2250/6473934) (URL no verificada)
15. **SAP Business One en una distribuidora farmacéutica y en G4S Perú (nube)**, UCSM, Arequipa [C/D] — [UCSM 1](https://repositorio.ucsm.edu.pe/bitstreams/a7237716-86a2-4d08-9303-d901a4fc3872/download); [UCSM 2](https://repositorio.ucsm.edu.pe/bitstreams/2705b324-209c-4c32-a376-9fc894c1dc10/download) (correspondencia no verificada)
16. **Implementación de Starsoft en un estudio contable**, UPN. Aporte: módulo financiero y conciliación bancaria — [UPN](https://repositorio.upn.edu.pe/backend/api/core/bitstreams/99768746-7624-4308-bcc9-5e7bb873c13f/content)
17. **Tesis con CONCAR (UWiener / UPSJB)**: uso de CONCAR en procesos contables de pymes [C/D] — [UWiener](https://repositorio.uwiener.edu.pe/bitstreams/69bb701f-73e7-4792-9ee6-bdeb113c2042/download); [UPSJB](https://repositorio.upsjb.edu.pe/backend/api/core/bitstreams/3ba3abe8-cb6d-41af-9175-7a0b9f5c09b3/content)
18. **SAP Business One en los procesos contables de Inversiones Indaura (Chorrillos)**, 2019 [C/D] — referencia del resumen de búsqueda, sin URL individual verificada.

### Inferences
- Patrones recurrentes de fracaso o dificultad: resistencia de los usuarios y aceptación (USAT), cumplimiento parcial de los FCE en micro y pequeñas empresas (UNI 2023: 31%) y reimplementaciones (UTP, Oracle EBS). Coinciden con la literatura internacional de FCE: apoyo de la gerencia, gestión del cambio, capacitación y reingeniería de procesos.
- Las tesis de caso son útiles como "levantamiento de procesos" peruanos reales (compras, ventas e inventario, conciliación bancaria, planillas, contabilidad con PLE). Las tesis de ingeniería de PUCP y UDEP son las más detalladas metodológicamente.

### Gaps
- No se hallaron en esta pasada tesis con modelos de datos explícitos de ERP peruano.
- UPC, UNMSM y RENATI no se consultaron directamente (límite de consultas). ALICIA cubre parte de ese contenido.
- Varios años y autores siguen sin verificar. Antes de citarlos formalmente hay que abrir cada registro.
