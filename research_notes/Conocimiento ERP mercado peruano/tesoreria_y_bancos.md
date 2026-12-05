# Tesorería empresarial en Perú desde la integración de un ERP (vigencia a dic-2026)

Niveles de evidencia: **A** norma o fuente oficial (SUNAT, BCRP, SBS, BN, banco emisor), **B** documentación de ERP adoptado, **C** repositorio o app madura, **E** secundaria (blogs o prensa). "NV" = no verificado en esta sesión.

Investigación hecha el 2026-12-04 con unas 16 llamadas. Varias fuentes primarias (PDF de SUNAT, ayuda de la API del BCRP) no se pudieron leer completas: dieron 403 o el PDF no tenía texto extraíble. Esos puntos están en Gaps.

Resumen del tipo de integración disponible:

| Integración | API oficial | Archivo | Servicio privado | Manual |
|---|---|---|---|---|
| Tipo de cambio BCRP (SBS e interbancario) | **Sí**: API REST pública de series del BCRP (A) | CSV/XLS/JSON desde la misma API | — | — |
| Tipo de cambio SUNAT | **No encontrada** (consulta web) | — | Sí: apps Odoo con token de terceros o scraping (C) | Consulta web |
| Detracciones: pago masivo SUNAT | No | **Sí**: TXT por SOL (A, layout no extraído) | Macros Excel (E) | Formulario BN |
| Pagos masivos bancarios (BBVA, Interbank, Scotiabank, BCP, BanBif) | No encontré APIs públicas de pagos | **Sí**: TXT propietario por banco, specs bajo contrato | Conectores de ERP o integradores | Carga web en banca empresas |
| Extractos y conciliación | No encontradas públicas | TXT (BBVA confirmado); MT940/camt.053 NV | — | Descarga Excel |
| Factura negociable / CAVALI | No encontré API pública | Aplicativo web CAVALI (A) | Plataformas de factoring (E) | Sí |
| ITF | n/a: lo retiene el banco | Aparece en el extracto | — | Registro contable |

## ITF: tasa vigente 2026, norma, operaciones exoneradas, tratamiento contable

### Takeaway
La tasa del ITF sigue en **0,005 %** sobre cada operación gravada. La regula la Ley 28194, con TUO en el D.S. 150-2007-EF. No encontré cambios de tasa en 2026. Las exoneraciones están en el Apéndice de la ley. Para el ERP basta un cargo bancario que se concilia desde el extracto y se registra como gasto.

### Cited Findings
- Tasa de 0,005 % aplicada al valor de cada operación gravada (A). Fuentes: [SUNAT orientación: tasa ITF empresas](https://orientacion.sunat.gob.pe/07-la-tasa-del-impuesto-itf-empresas); [gob.pe ITF](https://www.gob.pe/7960-impuesto-a-las-transacciones-financieras-itf); [SUNAT orientación: tasa](https://orientacion.sunat.gob.pe/03-tasa-del-impuesto-las-transacciones-financieras).
- Norma: Ley 28194, "Ley para la Lucha contra la Evasión y para la Formalización de la Economía", y su TUO, el D.S. 150-2007-EF, actualizado al 22.12.2012 por la Ley 29972 (A). Fuentes: [SUNAT legislación Ley 28194](https://www.sunat.gob.pe/legislacion/itf/l28194.htm); [TUO D.S. 150-2007-EF](https://www.sunat.gob.pe/legislacion/itf/ds150_07.htm); [PDF TUO](https://www.sunat.gob.pe/legislacion/itf/ds150_07.pdf).
- El D.S. 099-2026-EF, de 2026, cita el TUO de la Ley 28194 como ley del ITF. No encontré modificación de tasa en 2026 (A, revisado solo por título). Fuente: [D.S. 099-2026-EF](https://www3.congreso.gob.pe/Docs/DGP/DIDP/files/ds_099-2026-ef.pdf).
- Entre las operaciones exoneradas están los abonos de remuneraciones y pensiones, las cuentas CTS y las operaciones de fondos de pensiones. Lista completa en el Apéndice del TUO (E, artículo de 2014). Fuente: [Noticiero Contable](https://noticierocontable.com/cuanto-se-paga-por-impuesto-a-las-transacciones-financieras/).
- Hay comentarios de 2026 sobre el ITF, incluido el redondeo, pero son fuente secundaria y no verifiqué el redondeo contra la norma (E). Fuente: [perugestiona.pe](https://perugestiona.pe/tramites-sunat/itf-peru/).

### Inferences
- En el ERP, el ITF lo retiene y paga el banco como agente de retención. No se genera desde el ERP: se reconoce al conciliar la línea del extracto y conviene una regla automática de conciliación por glosa "ITF".
- Las exoneraciones por tipo de cuenta (CTS, sueldos) son atributos de la cuenta en el banco. No hace falta lógica de cálculo en el ERP salvo para provisionar.

### Gaps
- Tratamiento contable: no obtuve fuente en esta sesión. Mi entendimiento (NV) es que se registra como gasto, normalmente en la cuenta 64 "Gastos por tributos" del PCGE, y que es deducible para el Impuesto a la Renta según el art. 18 del TUO. Hay que confirmarlo en el TUO.
- No pude leer el Apéndice de exoneraciones vigente ni la regla de redondeo oficial.
- Sobre la vigencia a dic-2026: no hay evidencia de cambio, pero no revisé normas publicadas después de octubre de 2026.

## CCI: estructura y validación; transferencias CCE; pagos instantáneos e interoperabilidad

### Takeaway
El CCI tiene **20 dígitos**: 3 de entidad, 3 de oficina, 12 de cuenta y 2 de control. **No encontré publicado el algoritmo de los dígitos de control**. Las transferencias inmediatas por la CCE funcionan 24x7 bajo la Circular 0021-2024-BCRP. La interoperabilidad Yape–Plin y la de billeteras y apps se hacen por el servicio de transferencias inmediatas de la CCE.

### Cited Findings
- Estructura del CCI según BBVA Perú: 3 dígitos de entidad, 3 de oficina, 12 de cuenta y 2 de control (A, banco emisor; vía snippet). Fuente: [BBVA Perú CCI](https://www.bbva.pe/personas/productos/cuentas/servicios/interbancario-cci-codigo-swift.html).
- El Banco de la Nación publicó en 2026 una nota explicativa sobre el CCI (A, no leída completa). Fuente: [BN 20-02-2026](https://www.bn.com.pe/noticias/2026/20022026-que-es-cci-porque-conocerlo.asp).
- Las fuentes secundarias dicen que los dígitos de control salen de "un algoritmo matemático", pero no dan la fórmula. Algunas confunden el CCI con el CCC/IBAN español (E). Fuentes: [Global66](https://www.global66.com/blog/cci/); [CaixaBank (CCC España, no aplicable)](https://www.caixabank.es/particular/cuentas-bancarias/digito-control-cuenta-bancaria-p.html).
- Hay un listado de códigos de entidad (los primeros 3 dígitos del CCI) publicado por BBVA (A/E, no leído). Fuente: [BBVA: códigos de entidades bancarias en el Perú](https://www.bbva.com/es/pe/salud-financiera/los-codigos-de-las-entidades-bancarias-en-el-peru/).
- Marco normativo (A):
  - Reglamento del Servicio de Compensación de Transferencias Inmediatas: Circular 0021-2024-BCRP. Fuente: [BCRP Moneda 202](https://www.bcrp.gob.pe/docs/Publicaciones/Revista-Moneda/moneda-202/moneda-202-04.pdf).
  - Reglamento de interoperabilidad: Circular 0024-2022-BCRP, cuyos niveles de servicio modifica la Circular 0005-2025-BCRP. Fuente: [Circular 0005-2025-BCRP](https://www.bcrp.gob.pe/docs/Transparencia/Normas-Legales/Circulares/2025/circular-0005-2025-bcrp.pdf).
  - El Reglamento General del Sistema Nacional de Pagos (Circular 0022-2025-BCRP) define el "Servicio de Ejecución de Transferencias de Fondos", que incluye los "Pagos Inmediatos con Alias". Fuente: [BCRP estrategia de interoperabilidad 2025](https://www.bcrp.gob.pe/docs/Sistema-Pagos/articulos/estrategia-de-interoperabilidad-2025-1.pdf).
- El BCRP describe las transferencias inmediatas CCE con disponibilidad 24x7 e identificación del beneficiario (A). Fuente: [BCRP Informe Sistema de Pagos y Fintech 2025-1](https://www.bcrp.gob.pe/docs/sistema-de-pagos/reportes/2025/informe-sistema-de-pagos-y-fintech-2025-1.pdf).
- Interoperabilidad por fases (A): Fase 1, Yape–Plin, desde abril de 2023; Fase 2, billeteras, apps bancarias y QR, desde septiembre de 2023, ambas por el servicio de transferencias inmediatas de la CCE. La Fase 1 superó los 131 millones de transacciones en junio de 2025. Fuentes: [BCRP estrategia 2025](https://www.bcrp.gob.pe/docs/Sistema-Pagos/articulos/estrategia-de-interoperabilidad-2025-1.pdf); [BCRP RSPF marzo 2025](https://www.bcrp.gob.pe/docs/Publicaciones/reporte-del-sistema-nacional-de-pagos/2025/marzo/rspf-marzo-2025-recuadro-1.pdf).
- Límites de billetera según una tabla del BCRP (A, fecha de la tabla no precisada): Yape S/ 2 000 diarios y S/ 500 por operación; Plin S/ 1 500 diarios. Son límites de cada billetera, no de la CCE. Fuente: [BCRP Moneda 202](https://www.bcrp.gob.pe/docs/Publicaciones/Revista-Moneda/moneda-202/moneda-202-04.pdf).

### Inferences
- Validación en el ERP: lo seguro es validar formato (20 dígitos numéricos) y que el código de entidad pertenezca a un catálogo, y que la moneda coincida con la cuenta. Si se implementa un dígito de control, debe ser con un algoritmo confirmado por banco o CCE. Algunos ERP y librerías locales lo implementan, pero aquí no se verificó (ver Gaps).
- Para pagos a proveedores desde el ERP, la ruta normal sigue siendo el archivo masivo del banco, que el banco enruta por CCE diferida o inmediata. Yape y Plin no son un canal de pago masivo B2B para el ERP.

### Gaps
- **Algoritmo de dígitos de control del CCI**: no hallé fuente oficial pública (BCRP ni CCE). Un recuerdo NV sugiere un cálculo módulo 10 con pesos alternos 1-2 sobre "entidad+oficina" y sobre "cuenta". Hay que confirmarlo con la CCE o el banco antes de usarlo.
- Horarios y montos máximos de la CCE: no obtuve cifras de la Circular 0021-2024-BCRP ni del reglamento de la CCE.
  - Transferencias diferidas: ciclos de compensación.
  - Transferencias inmediatas: límite por operación.
  - Hay que leer las circulares y el sitio de la CCE (cce.com.pe).
- Códigos de entidad concretos (NV): BCP 002, Interbank 003, Scotiabank 009, BBVA 011, BN 018, BanBif 038. Hay que confirmarlos en el listado BBVA o CCE.

## Pagos masivos y conciliación en BBVA, Interbank, Scotiabank, BCP y BanBif

### Takeaway
Los cinco bancos operan pagos masivos por **archivo TXT propietario** que se sube por la banca empresas web. El host-to-host o SFTP se ofrece bajo contrato. En esta sesión no encontré **especificaciones públicas oficiales** de layout (salvo guías de BBVA), ni soporte público confirmado de ISO 20022, MT940 o camt.053, ni APIs públicas de pagos. BBVA confirma TXT para conciliación de recaudación por correo o SFTP.

### Cited Findings
- BBVA Net Cash, recaudación (A):
  - Archivo de conciliación de salida en texto plano (TXT), con un convertidor en Excel.
  - Reportes diarios por correo o SFTP.
  - Fuente: [BBVA kit bienvenida recaudación](https://www.bbva.pe/content/dam/public-web/peru/documents/empresas/cobros-y-pagos/recaudacion/kit-bienvenida.pdf).
- BBVA Net Cash por plan (A):
  - La "carga por archivo" para pagos masivos (haberes, CTS y proveedores) y el "reporte de conciliación avanzada de pagos masivos" solo están en el plan superior.
  - Fuente: [BBVA Net Cash: detalles de cada versión](https://www.bbva.pe/content/dam/public-web/peru/documents/empresas/servicios-digitales/net-cash/Detalles-de-cada-version.pdf.).
- BBVA, pago a proveedores (A):
  - Un archivo puede incluir hasta 2 000 proveedores.
  - Destinos: cuentas BBVA, otros bancos u órdenes de pago.
  - Fuente: [BBVA pago a proveedores](https://www.bbva.pe/empresas/productos/cobros-y-pagos/proveedores.html).
- BBVA, guía de contingencia (A):
  - Macro para convertir archivos de pagos masivos a la estructura "Pagos Masivos" BBVA.
  - Evidencia de que existe un layout TXT propio.
  - Fuente: [BBVA guía de contingencia abonos masivos](https://www.bbva.com.pe/content/dam/public-web/peru/documents/empresas/cobros-y-pagos/guia-operativa-para-procesos-contingencia-abonos-masivos.pdf).
- BBVA, layout no oficial (E, no verificado):
  - Hay un documento de Google Docs titulado "Diseño de registro del archivo, Pago a proveedores".
  - Fuente: [Google Docs](https://docs.google.com/document/d/1ltplEK3_s0biS5ASelRvCJTv9STUnxiW/export?format=pdf).
- BBVA, detracciones (A, no leído en detalle):
  - Ofrece un servicio de pago de detracciones desde la banca empresas.
  - Fuente: [BBVA detracciones](https://www.bbva.pe/empresas/productos/cobros-y-pagos/detracciones.html).

### Inferences
- Patrón para el ERP: un generador de archivos por banco, que es un adaptador de layout, más la carga manual en la web del banco con aprobación por firmas. El host-to-host es opcional, para clientes grandes, y requiere contrato y specs bajo NDA.
- Para la conciliación, lo realista es importar el TXT o Excel propietario de cada banco. El soporte MT940 o camt.053 en Perú debe confirmarse por banco: no se evidenció.

### Gaps
- Interbank (Interbank Empresas / pagos masivos), Scotiabank Perú y BanBif: no obtuve resultados sobre formatos, host-to-host ni APIs.
- Host-to-host y MT940/camt.053: sin evidencia pública en ningún banco.
- No verifiqué ERP ni apps que publiquen layouts bancarios peruanos (Odoo Apps, Defontana, Starsoft). Las búsquedas sobre Odoo solo dieron módulos de tipo de cambio.
- BCP Telecrédito: ya conocido (TXT/XML, specs no públicas). No se amplió.

## Detracciones (SPOT) en el Banco de la Nación

### Takeaway
La cuenta de detracciones del BN es del proveedor. Sus fondos solo pagan deudas tributarias administradas o recaudadas por SUNAT. El depósito masivo se hace con un **archivo TXT que se envía por SUNAT Operaciones en Línea con Clave SOL**: no hay API. La constancia se ve con SOL. La liberación es un trámite ante SUNAT en ventanas fijas. El BN ingresa fondos como recaudación en supuestos que define SUNAT.

### Cited Findings
- SUNAT publica un instructivo de pago masivo de detracciones de 28 páginas, versión v3. No pude extraer su layout porque el PDF no tenía texto extraíble (A). Fuente: [SUNAT instructivo pago masivo v3](https://www.sunat.gob.pe/orientacion/Detracciones/InstructivoPagoMasivonuevaversionv3.pdf).
- El archivo es texto plano y su estructura cambia según el depositante sea adquirente o proveedor (A/E, vía snippet). Fuentes: [SUNAT instructivo](https://www.sunat.gob.pe/orientacion/Detracciones/InstructivoPagoMasivonuevaversionv3.pdf); [SUNAT Emprender: detracciones masivo](https://emprender.sunat.gob.pe/sites/default/files/inline-files/detracciones_masivo.pdf).
- Campos y reglas que describe una macro de terceros (E):
  - Número de lote de 6 dígitos (ej. 260001 = año 26 + correlativo).
  - Tipo de operación PROV_CLIE (autodetracción) o CLIE_PROV (descuenta el cliente).
  - Proforma opcional "00" y tipo de comprobante "01" para factura.
  - Importes sin punto decimal.
  - Hay errores reportados de "Longitud incorrecta" de línea.
  - El envío es por SOL y luego se valida. La constancia se consulta con SOL.
  - Fuente: [Noticiero Contable: pago masivo detracciones](https://noticierocontable.com/sunat-pago-masivo-de-detracciones).
- SUNAT propone automáticamente la constancia de pago de detracciones (E, prensa oficial). Fuente: [El Peruano](https://elperuano.pe/noticia/130943-sunat-facilita-el-pago-de-detracciones-mediante-propuesta-automatica-de-constancia-de-pago).
- Hay una resolución de 2026 con anexo sobre la materia que no pude revisar (A, solo por título). Fuente: [Anexo R.S. 000049-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000049-2026.pdf).
- Apertura de cuenta (A, no leído en detalle). Fuente: [SUNAT orientación: apertura cuenta de detracciones](https://orientacion.sunat.gob.pe/opeartividad-detracciones).
- Titularidad y uso de fondos (A): la cuenta es del contribuyente y los fondos se destinan al pago de deudas tributarias. Una vez liberados, son de libre disposición. Fuentes: [SUNAT Emprender: SPOT](https://emprender.sunat.gob.pe/principales-impuestos/impuesto-general-las-ventas-igv/sistema-detracciones-igv); [SUNAT cartilla detracciones](https://orientacion.sunat.gob.pe/sites/default/files/inline-files/Cartilla_detracciones.pdf).
- Liberación de fondos (A):
  - Procede para saldos no agotados después de pagar deudas.
  - Solicitud hasta 3 veces al año, en los primeros 5 días hábiles de enero, mayo y septiembre (el texto truncado sugiere septiembre).
  - Se usa el Formulario Virtual 1697.
  - Las cuentas IVAP se tramitan por escrito en mesa de partes.
  - SUNAT comunica la aprobación al BN.
  - Fuentes: [SUNAT orientación liberación](https://orientacion.sunat.gob.pe/3148-02-procedimientos-liberacion-de-fondos-empresas); [SUNAT liberación de fondos](https://orientacion.sunat.gob.pe/liberacion-de-fondos-detracciones); [R.S. 304-2018/SUNAT](https://ww3.sunat.gob.pe/legislacion/superin/2018/304-2018.pdf).
- Embargos: el informe SUNAT I000100-2025 analiza el embargo de fondos ya liberados (A). Fuente: [SUNAT Informe 000100-2025](https://www.sunat.gob.pe/legislacion/oficios/2025/informe-oficios/i000100-2025-7T0000.pdf).
- Ingreso como recaudación: el BN ingresa como recaudación los montos depositados, según el procedimiento que establezca SUNAT, en ciertos supuestos (A). Fuente: [D.S. 035-2024-EF](https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_035-2024-ef.pdf).

### Inferences
- El ERP debe hacer cuatro cosas:
  - Calcular la detracción por línea o comprobante según el código de bien o servicio.
  - Generar el TXT masivo.
  - Registrar el número de constancia, ya sea importándolo o tecleándolo.
  - Mantener una "cuenta bancaria" BN de detracciones con uso restringido: solo pago de tributos y liberación.
- No hay API oficial de depósito ni de consulta de saldo BN-detracciones. Todo es archivo más SOL, o proceso manual.

### Gaps
- Layout oficial campo por campo: nombre del archivo, cabecera de 1 línea y detalle. El nombre "D" + RUC + lote es NV y no lo confirma ninguna fuente leída. Hay que extraer el texto del instructivo v3 en otra sesión.
- Supuestos concretos de ingreso como recaudación y plazos vigentes de liberación en 2026: no leídos.

## Tipo de cambio oficial: SBS frente a SUNAT, norma aplicable, API BCRP y endpoints

### Takeaway
La norma tributaria (art. 34 del Reglamento de la LIR, sustituido por el D.S. 258-2012-EF) remite al **tipo de cambio promedio ponderado publicado por la SBS**: compra o venta según la operación, al cierre del día. SUNAT republica ese valor para el día siguiente. El BCRP expone las series SBS mediante una **API pública** (PD04639PD compra, PD04640PD venta). No encontré endpoint oficial de SUNAT: los ERP usan servicios de terceros o scraping.

### Cited Findings
- Art. 34 del Reglamento LIR (A):
  - Las rentas se convierten al tipo promedio ponderado **compra** del cierre del día de devengo o percepción.
  - Los saldos de activos y pasivos en moneda extranjera al cierre del balance van al promedio ponderado **venta** publicado por la SBS.
  - Retenciones a no domiciliados: TC SBS al cierre del día del pago.
  - Fuentes: [SUNAT Informe 039-2017](https://www.sunat.gob.pe/legislacion/oficios/2017/informe-oficios/i039-2017-7T0000.pdf); [SUNAT Reglamento LIR cap. IX](https://www.sunat.gob.pe/legislacion/renta/regla/cap9.pdf).
- Las fuentes discrepan en el inciso aplicable a los saldos de balance: SUNAT lo atribuye al inciso b) y el MEF al d) (A). Fuente: [MEF: aplicación de tipos de cambio contables y tributarios](https://www.mef.gob.pe/en/documentacion-sp-9701/388-contabilidad-publica/documentacion/1846-aplicacion-de-los-tipos-de-cambio-para-efectos-contables-y-tributarios).
- El art. 34 fue sustituido por el D.S. 258-2012-EF, vigente desde el 1.1.2013 (A). Fuente: [SUNAT Reglamento LIR cap. IX](https://www.sunat.gob.pe/legislacion/renta/regla/cap9.pdf).
- SUNAT tiene una página de orientación sobre tipo de cambio (A, no leída en detalle). Fuente: [SUNAT orientación: tipo de cambio](https://orientacion.sunat.gob.pe/3009-06-tipo-de-cambio).
- API BCRP (A):
  - Patrón `https://estadisticas.bcrp.gob.pe/estadisticas/series/api/{codigo[-codigo]}/{formato}/{inicio}/{fin}/{idioma}`.
  - Ejemplo: `.../api/PD04638PD/json/2025-01-01/2025-12-31/ing`.
  - También hay salida `html`.
  - Fuentes: [API PD04640PD](https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PD04640PD); [ejemplo json PD04638PD](https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PD04638PD/json/2025-01-01/2025-12-31/ing).
- Códigos de serie diarios (A):
  - PD04639PD: TC sistema bancario SBS, compra.
  - PD04640PD: TC sistema bancario SBS, venta.
  - PD04638PD: interbancario venta.
  - Fuentes: [BCRP PD04639PD-PD04640PD, sep-2026](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/resultados/PD04639PD-PD04640PD/html/2026-09-04/2026-09-07/); [BCRP tipo de cambio nominal](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/tipo-de-cambio-nominal); [BCRP otras divisas](https://estadisticas.bcrp.gob.pe/estadisticas/series/daily/tc-otras-divisas).
- Valor de referencia puntual (A): SBS compra y venta en torno a 3,36–3,37 S/ por USD en septiembre de 2026. Fuente: [BCRP sep-2026](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/resultados/PD04639PD-PD04640PD/html/2026-09-04/2026-09-07/).
- La página de ayuda de la API del BCRP devolvió 403 a la consulta automatizada (dato de esta sesión). URL: https://estadisticas.bcrp.gob.pe/estadisticas/series/ayuda/api.
- Documentación de Odoo (B):
  - La v17 dice que el tipo oficial lo provee **SUNAT** y que Odoo se conecta a sus servicios.
  - La v14 decía que lo provee el **BCRP**.
  - Es una inconsistencia de la propia documentación.
  - Fuentes: [Odoo 17 Perú](https://www.odoo.com/documentation/17.0/es/applications/finance/fiscal_localizations/peru.html); [Odoo 14 Perú](https://www.odoo.com/documentation/14.0/es/applications/finance/fiscal_localizations/peru.html).
- Apps de terceros (C):
  - `l10n_pe_currency` (OPeru) actualiza desde SUNAT a las 9:00 con **token de API**; sin token no actualiza. Fuente: [Odoo Apps l10n_pe_currency](https://apps.odoo.com/apps/modules/18.0/l10n_pe_currency).
  - `pc_currency_rate_live` toma la venta USD de SUNAT y los tipos contables SBS para otras monedas, sin token. Fuente: [Odoo Apps pc_currency_rate_live](https://apps.odoo.com/apps/modules/19.0/pc_currency_rate_live).

### Inferences
- Para el ERP:
  - La fuente oficial programática es la API del BCRP con PD04639PD y PD04640PD, es decir, los mismos datos SBS.
  - El TC que muestra SUNAT es el SBS del cierre anterior. Para días sin publicación (feriados) se usa el último publicado (NV).
  - Conviene guardar compra y venta por fecha y aplicar compra para ventas o ingresos y venta para compras o pasivos, según el art. 34.
  - Que una app use token sugiere un intermediario privado (apis.net.pe u otro, NV): es un servicio privado, no API SUNAT.

### Gaps
- Endpoint oficial de SUNAT: no encontré ninguno. La consulta pública es web (NV: e-consulta.sunat.gob.pe, "tipo de cambio").
- Servicios web de la SBS para el TC: no investigados.
- Regla de feriados y fines de semana en norma: no verificada.
- Inciso exacto vigente del art. 34: hay discrepancia entre fuentes.

## Factoring y factura negociable (Ley 29623): CAVALI, plazos e impacto en el ERP

### Takeaway
La factura negociable se anota en cuenta en **CAVALI** mediante su Aplicativo Web. CAVALI valida el comprobante contra SUNAT. El adquirente tiene **8 días** para dar su conformidad (expresa o presunta) ante SUNAT, lo que da mérito ejecutivo. Para el ERP hay que registrar la cesión del cobro al factor y el estado de la factura. No encontré una API pública de CAVALI.

### Cited Findings
- Anotación en cuenta (A):
  - Participantes y Emisores con Cuenta de Emisor la tramitan en el Aplicativo Web de CAVALI (Reglamento interno, Cap. XVII).
  - CAVALI verifica el comprobante con SUNAT y solo anota comprobantes autorizados.
  - Fuentes: [SMV/CAVALI Res. 041-2015](https://cdn.www.gob.pe/uploads/document/file/4191759/041-2015.pdf); [Res. 045-2016](https://cdn.www.gob.pe/uploads/document/file/4191886/045-2016.pdf).
- Plazo del adquirente para acceder al Aplicativo Web de CAVALI: 2 días hábiles tras la comunicación en su domicilio fiscal (A, norma de 2016, vigencia NV). Fuente: [Res. 045-2016](https://cdn.www.gob.pe/uploads/document/file/4191886/045-2016.pdf).
- Plazo de 8 días para la conformidad o disconformidad del adquirente ante SUNAT, requisito para el mérito ejecutivo (E, firma legal). Fuente: [CMS: cómo cobrar una factura negociable](https://cms.law/en/per/publication/como-cobrar-una-factura-negociable).
- Pasos de cobranza de la factura electrónica negociable (E, prensa oficial). Fuente: [El Peruano](https://elperuano.pe/noticia/223368-factura-electronica-negociable-revisa-aqui-cuales-son-los-pasos-y-requisitos-para-su-cobranza).
- Norma modificatoria publicada en El Peruano, sin revisar (A). Fuente: [El Peruano NL 2025728-1](https://busquedas.elperuano.pe/dispositivo/NL/2025728-1).
- Relación entre CAVALI y factoring (E). Fuente: [Prestamype](https://www.prestamype.com/articulos/cavali-que-es).

### Inferences
- Impacto en el ERP:
  - Por el lado del proveedor: marcar la factura como "negociada" o "cedida".
  - Guardar el factor y la fecha de anotación.
  - Redirigir el cobro (la CxC pasa a ser contra el factor) y registrar el descuento financiero.
  - Por el lado del adquirente: alertar de la conformidad de 8 días y pagar al tenedor, no al emisor.
- La integración es manual o por plataforma: Aplicativo Web de CAVALI o plataforma del factor. No se evidenció API.

### Gaps
- Texto vigente de la Ley 29623 y sus modificaciones, ni su reglamento: no leídos en esta sesión.
- Plazo mínimo de vencimiento y plazo de anotación en días: no hallados.
- API o servicios web de CAVALI para ERP: no verificados.
