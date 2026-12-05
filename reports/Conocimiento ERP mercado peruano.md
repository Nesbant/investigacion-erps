# Construir ERP peruanos exige parametrizar todo

Para diseñar, construir y mantener ERP para empresas peruanas a diciembre de 2026, un equipo que construye ERP necesita menos conocimiento "estático" y más **capacidad de seguir cambios con fecha**. En 2026 cambiaron la RMV (S/ 1 130 → S/ 1 230 desde el 1-oct-2026), la versión de la PLAME (4.7), la tasa del IGV para MYPE de restaurantes y hoteles (10,5 % en 2026 según SUNAT), el régimen de percepciones en importación (D. Leg. 1714 y D.S. 104-2026-EF), la cuenta de detracciones (D. Leg. 1713), el calendario del SIRE y el de los nuevos CPE (postergados a abril de 2027), y los catálogos SUNAT se reeditaron al menos dos veces. El núcleo funcional que cualquier ERP peruano debe cubrir es estable: PCGE, PLE y SIRE, CPE en UBL 2.1 vía SUNAT u OSE, guías de remisión, retenciones, percepciones y detracciones, kardex por almacén, activos con doble depreciación y planillas con PLAME y AFPnet. Lo que cambia son los parámetros, los padrones, los catálogos y los layouts. Casi todas las integraciones críticas son por archivo o por portal (detracciones por TXT vía SOL, pagos masivos por TXT propietario de cada banco, CAVALI por aplicativo web), y la única API oficial útil para tesorería es la del BCRP para el tipo de cambio SBS. En open source, Greenter (PHP, MIT) y Project OpenUBL (Java/Rust, Apache-2.0) son las bases maduras para CPE; OCA/l10n-peru está inactivo y el EDI peruano de Odoo es Enterprise. Ningún hallazgo de este informe está validado por un contador colegiado: el nivel de evidencia de cada dato se indica entre corchetes (A norma u oficial, B documentación de ERP, C repositorio maduro, D especialistas o tesis de caso, E fuente secundaria) y lo no verificado se marca **[NV]**.

> Fecha de corte: 4 de diciembre de 2026. Base: plan v0.2 y seis notas de investigación del mismo día. Varias fuentes oficiales (cpe.sunat.gob.pe, emprender.sunat.gob.pe, la ayuda de la API del BCRP, la página de comisiones de la SBS, el informe TIC del INEI) bloquearon la lectura automatizada o entregaron PDF sin texto; esos puntos quedan como pendientes.

## El régimen tributario decide libros, pagos a cuenta y comprobantes

Los cuatro regímenes de renta (NRUS, RER, RMT y Régimen General) siguen vigentes en 2026 y no se encontró norma de 2025-2026 que cambie sus tasas o umbrales [E] ([Contabuz Pro](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)). SUNAT reportó en febrero de 2026 un alza de 21,2 % en los pagos a cuenta del RG y el RMT y de 3,9 % en el RER, lo que confirma que los tres operan [A] ([SUNAT, NP 008-2026](https://www.sunat.gob.pe/salaprensa/2026/febrero/NotaPrensaN0082026.docx)). Las cifras operativas solo se confirmaron con fuentes secundarias porque el portal Emprender de SUNAT devolvió 403: el **NRUS** tiene dos categorías (hasta S/ 5 000 mensuales con cuota de S/ 20 y hasta S/ 8 000 con cuota de S/ 50) y **no puede emitir facturas**; el **RER** paga 1,5 % definitivo mensual con tope de **S/ 525 000 anuales, fijado en soles y no en UIT**; el **RMT** (D. Leg. 1269) tiene tope de 1 700 UIT (S/ 9 350 000 en 2026), renta de 10 % hasta 15 UIT y 29,5 % sobre el exceso, y pagos a cuenta de 1 % hasta 300 UIT acumuladas; el **RG** paga 29,5 % con pagos a cuenta del mayor entre 1,5 % y el coeficiente [E] ([Contabuz Pro](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)). Una fuente bancaria atribuye al NRUS un pago de 1,5 % que en realidad corresponde al RER, y debe descartarse [E] ([BBVA Perú](https://www.bbva.com/es/pe/empresas/regimenes-tributarios-sunat-cual-elegir-obligaciones-y-beneficios-de-cada-uno/)).

La consecuencia de diseño es que el régimen es un **atributo con vigencia por periodo**, porque un contribuyente puede migrar durante el año, y de él dependen la fórmula del pago a cuenta, la existencia de DJ anual y los tipos de comprobante habilitados. Los umbrales en UIT se resuelven con la UIT del año que indique cada norma (UIT 2026 = S/ 5 500 por D.S. 301-2025-EF [A]); el tope del RER no.

### La escala de libros depende de umbrales en UIT que aún no se leyeron en norma

Las fuentes secundarias coinciden en una escala para RMT y RG: hasta 300 UIT, Registro de Ventas, Registro de Compras y Diario Simplificado; de 300 a 500 UIT se suma el Mayor; de 500 a 1 700 UIT, Inventarios y Balances; sobre 1 700 UIT, contabilidad completa con Caja y Bancos [E] ([GCF Contadores](https://gcfcontadores.com/libros-contables-obligatorios-2025-guia-esencial-segun-tu-regimen-y-nivel-de-ingresos/); [PeruContable](https://www.perucontable.com/contabilidad/libros-contables-obligatorios-de-acuerdo-al-regimen-tributario/)). Una de ellas se contradice al poner Caja y Bancos en el tramo de 300 a 500 UIT, y además afirma que el RG usa un "PCGE 2020", un error: el vigente es el PCGE 2019 y el PCGE 2026 será obligatorio desde el 1-ene-2028 [A] ([Contabuz Pro](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026); [El Peruano, Res. 002-2026-EF/30](https://busquedas.elperuano.pe/dispositivo/NL/2550786-1)). El RER solo lleva los registros de Compras y Ventas y el NRUS no lleva libros [E]. En 2026 **conviven SIRE y PLE**: el SIRE cubre RVIE y RCE, y Diario, Mayor, Caja, Inventarios, Activos Fijos y kardex siguen en el PLE [E] ([PeruGestiona](https://perugestiona.pe/tramites-sunat/libros-contables-electronicos/)). La lectura literal del art. 65 de la LIR y de la RS 234-2006/SUNAT sigue pendiente **[NV]**.

Para inventarios y costos la evidencia es más fuerte. Según el art. 35 del Reglamento de la LIR, interpretado por SUNAT, con ingresos brutos **mayores a 1 500 UIT** se exige sistema de contabilidad de costos (Registro de Costos, Inventario Permanente en Unidades Físicas e Inventario Permanente Valorizado), y **entre 500 y 1 500 UIT** solo el registro en unidades físicas [A] ([Informe SUNAT 135-2015](https://www.sunat.gob.pe/legislacion/oficios/2015/informe-oficios/i135-2015.pdf); [Directiva 002-2000/SUNAT](https://www.sunat.gob.pe/legislacion/direc/2000/00200.htm)). Queda una ambigüedad sobre si los ingresos son del ejercicio precedente o del ejercicio en curso. Esto corrige un dato de conocimiento previo de la nota de regímenes, que ubicaba el registro en unidades físicas desde 300 UIT.

## La tasa del IGV ya no es una constante y las percepciones dependen del riesgo del importador

La tasa general sigue en **18 % (16 % IGV + 2 % IPM)** y ninguna fuente reporta cambios en 2025-2026. La excepción relevante es la tasa especial para micro y pequeñas empresas de restaurantes, hoteles y alojamientos turísticos: la orientación oficial de SUNAT fija **10,5 % en 2026 y 15 % en 2027**, con retorno al 18 % al perder los requisitos (actividad principal, ventas de hasta 1 700 UIT, al menos 70 % de ingresos de esas actividades y sin vinculación económica) [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/node/1981)). La prensa de diciembre de 2024 describió la misma ampliación (Ley 32219) como "8 % hasta 2026" [E] ([La República](https://larepublica.pe/economia/2024/12/14/congreso-aprobo-ampliar-la-reduccion-del-igv-para-hoteles-y-restaurantes-hasta-el-2027-559182)). **Se prefiere la cifra oficial de SUNAT**, pero no se leyó el texto de la Ley 32219 ni el consolidado de la Ley 31556, así que la composición del 10,5 % y la posible prórroga discutida en 2026 quedan **[NV]**. En el XML sigue siendo el tributo IGV (código 1000) con otro porcentaje, lo que obliga a resolver la tasa por año, por contribuyente y por línea.

La **bancarización** se mantiene en **S/ 2 000 o US$ 500** desde el 1-abr-2022, y la RS 000047-2026/SUNAT repite el monto; sin medio de pago se pierden el gasto o costo para renta y el crédito fiscal [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion); [RS 000047-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000047-2026.pdf)). Cuentas por pagar debe registrar medio de pago y número de operación, y alertar pagos en efectivo de comprobantes sobre el umbral. El **ICBPER** es de **S/ 0,50 por bolsa** desde 2023 "y años subsiguientes", con código de tributo 7152 y fuera de la base del IGV [A] ([MEF](https://www.mef.gob.pe/contenidos/tributos/doc/Analisis_rendimiento_tributos_2023.pdf); [Anexos RS 150-2019](https://ww3.sunat.gob.pe/legislacion/superin/2019/anexos-150-2019.pdf)). El **ISC** conserva sus tres sistemas (al valor, específico y al valor según PVP) en el Apéndice IV [A] ([SUNAT, Apéndice IV](https://www.sunat.gob.pe/legislacion/igv/ley/apendiceIV-d.pdf)), pero los montos vigentes a diciembre de 2026 no se obtuvieron y cambian varias veces al año por D.S. del MEF **[NV]**.

### Percepciones: tres normas de 2026 y un padrón que cambia cada trimestre

En venta interna rigen **2 % general, 0,5 % si el cliente también es agente de percepción y 1 % para combustibles**; en importación, **3,5 %, 5 % y 10 %** [A/E] ([SUNAT, pagos de importación](https://www.sunat.gob.pe/orientacionaduanera/despsimpimportacion/pagos.html); [Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)). Si el cobro es simultáneo, la percepción va en la factura con tipo de operación 2001 y cargos 51-53 solo al contado; usarlo en ventas a crédito provoca el rechazo 3330; si es posterior, se emite comprobante de percepción tipo 40 [E] ([Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)). El **D. Leg. 1714** (publicado el 4-feb-2026, vigente desde el 2-mar-2026) amplió los supuestos del 10 % en importación: omisiones de declaración en 2 periodos de los 12 previos, sujeto sin capacidad operativa, primera importación (ahora todos los despachos de un manifiesto) o RUC no consignado en la DAM [A/E] ([D. Leg. 1714](https://img.lpderecho.pe/wp-content/uploads/2026/02/Decreto-Legislativo-1714-LPDerecho.pdf); [Infobae](https://www.infobae.com/peru/2026/02/04/atencion-importadores-sunat-retendra-10-adicional-de-igv-en-los-productos-que-pasan-por-aduanas-en-que-casos/)). El **D.S. 104-2026-EF** fijó montos mínimos por unidad para **54 subpartidas sensibles al fraude**: la percepción es el mayor entre la tasa y el monto fijo [E] ([La Cámara](https://lacamara.pe/?p=95985)). Un **D.S. 205-2026-EF** habría renovado desde el 1-oct-2026 la lista trimestral de exceptuados; solo lo reporta un blog **[E, NV]** ([Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)).

### Detracciones y retenciones: reforma anunciada, sin norma publicada al 4-dic-2026

El 11-sep-2026 el jefe de SUNAT anunció ante la Comisión Bicameral de Presupuesto que actualizará tasas de detracciones y retenciones, incorporará servicios y designará agentes, sin cifras ni norma [A] ([El Peruano](https://elperuano.pe/noticia/304544-sunat-anuncia-cambios-en-detracciones-y-retenciones-para-fortalecer-el-pago-de-impuestos)). Hasta el corte no se encontró RS ni D.S. que lo concrete. Lo que sí se publicó: el **D. Leg. 1713**, que permite ingresar como recaudación los fondos de la cuenta de detracciones del titular con **deuda tributaria exigible** [A/E] ([Infobae](https://www.infobae.com/peru/2026/02/04/sunat-embargara-fondos-de-cuentas-de-detracciones-a-personas-naturales-y-empresas-con-deudas-tributarias-exigibles/)); el **D. Leg. 1716**, que crea un delito de 5 a 8 años por constancias de depósito falsas [E] ([Legalcor](https://legalcor.pe/noticias/decreto-legislativo-n-o-1716-actualiza-la-ley-penal-tributaria-y-se-incorpora-un-nuevo-delito-ligado-a-detracciones-spot/)); y las RS 000024-2026 y 000047-2026/SUNAT, que modificaron el formulario **Declara Fácil 617**, señalado como único medio para declarar retenciones desde el 1-may-2026 (no queda claro si incluye la retención del IGV) [A/E] ([RS 000024-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000024-2026.pdf)). La retención del IGV sigue en 3 %. La reforma probablemente llegue por RS que modifiquen los anexos de la RS 183-2004/SUNAT, sin pasar por el Congreso, así que tasas por código de bien o servicio y padrones de agentes deben ser **tablas con vigencia, actualizables sin desplegar código**.

## La tesorería peruana se integra por archivo, salvo el tipo de cambio

| Integración | Mecanismo verificado | Evidencia |
|---|---|---|
| Tipo de cambio SBS (compra/venta) | **API REST pública del BCRP**, series PD04639PD y PD04640PD | A |
| Tipo de cambio "SUNAT" | Consulta web; sin API oficial; los ERP usan intermediarios privados con token o scraping | A/C |
| Depósito masivo de detracciones | TXT por SUNAT Operaciones en Línea (SOL); sin API | A (layout no extraído) |
| Pagos masivos BBVA, BCP, Interbank, Scotiabank, BanBif | TXT propietario por banco vía banca empresas; host-to-host bajo contrato | A (solo BBVA y BCP) |
| Extractos y conciliación | TXT o Excel propietario; MT940/camt.053 sin evidencia | A (BBVA) |
| Factura negociable | Aplicativo web de CAVALI; sin API pública encontrada | A |
| ITF | Lo retiene el banco; se concilia desde el extracto | A |

El **art. 34 del Reglamento de la LIR** (D.S. 258-2012-EF) remite al tipo de cambio promedio ponderado publicado por la **SBS**: compra para ingresos, venta para saldos de pasivos y activos al cierre [A] ([SUNAT, Reglamento LIR cap. IX](https://www.sunat.gob.pe/legislacion/renta/regla/cap9.pdf); [Informe SUNAT 039-2017](https://www.sunat.gob.pe/legislacion/oficios/2017/informe-oficios/i039-2017-7T0000.pdf)). El BCRP expone esas series con el patrón `estadisticas.bcrp.gob.pe/estadisticas/series/api/{código}/{formato}/{inicio}/{fin}/{idioma}`, con salida JSON, CSV o HTML; en septiembre de 2026 rondaban S/ 3,36-3,37 por dólar [A] ([BCRP, PD04639PD-PD04640PD](https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/resultados/PD04639PD-PD04640PD/html/2026-09-04/2026-09-07/)). Esto **resuelve el pendiente del plan v0.2**: la fuente programática oficial es el BCRP, con los mismos datos SBS que SUNAT republica al día siguiente. La documentación de Odoo se contradice entre versiones (la v14 dice BCRP, la v17 dice SUNAT) [B] ([Odoo 17](https://www.odoo.com/documentation/17.0/es/applications/finance/fiscal_localizations/peru.html)); las apps que "leen SUNAT" con token, como `l10n_pe_currency`, dependen de intermediarios privados [C] ([Odoo Apps](https://apps.odoo.com/apps/modules/18.0/l10n_pe_currency)). La regla para feriados y discrepancias de inciso entre SUNAT y MEF quedan **[NV]**.

El **ITF sigue en 0,005 %** (Ley 28194, TUO D.S. 150-2007-EF) [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/07-la-tasa-del-impuesto-itf-empresas)). El **CCI tiene 20 dígitos** (3 de entidad, 3 de oficina, 12 de cuenta y 2 de control) [A] ([BBVA Perú](https://www.bbva.pe/personas/productos/cuentas/servicios/interbancario-cci-codigo-swift.html)), pero **el algoritmo de los dígitos de control no está publicado**: el ERP debe validar solo longitud, código de entidad y moneda hasta confirmarlo con la CCE. Las transferencias inmediatas operan 24x7 bajo la Circular 0021-2024-BCRP, y la interoperabilidad Yape-Plin (abril de 2023) superó 131 millones de transacciones en junio de 2025, pero no es un canal de pago masivo B2B [A] ([BCRP, estrategia de interoperabilidad](https://www.bcrp.gob.pe/docs/Sistema-Pagos/articulos/estrategia-de-interoperabilidad-2025-1.pdf)). BBVA admite **hasta 2 000 proveedores por archivo**, y la carga por archivo y la conciliación avanzada solo vienen en su plan superior de Net Cash [A] ([BBVA](https://www.bbva.pe/empresas/productos/cobros-y-pagos/proveedores.html)). El patrón resultante es un **adaptador de layout por banco** con carga manual y aprobación por firmas en la web del banco.

En **detracciones**, la cuenta del Banco de la Nación es del proveedor y solo sirve para pagar deudas tributarias. La liberación de fondos se pide con el **Formulario Virtual 1697** hasta tres veces al año, en los primeros 5 días hábiles de enero, mayo y septiembre [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/3148-02-procedimientos-liberacion-de-fondos-empresas)). SUNAT publica un instructivo de pago masivo v3 cuyo layout no se pudo extraer [A] ([instructivo v3](https://www.sunat.gob.pe/orientacion/Detracciones/InstructivoPagoMasivonuevaversionv3.pdf)); un tercero describe lotes de 6 dígitos, tipos PROV_CLIE/CLIE_PROV e importes sin punto decimal [E] ([Noticiero Contable](https://noticierocontable.com/sunat-pago-masivo-de-detracciones)). Con el D. Leg. 1713, la "cuenta BN de detracciones" del ERP debe admitir salidas por recaudación de SUNAT. En **factoring**, la factura negociable se anota en CAVALI, que la valida contra SUNAT, y el adquirente tiene **8 días** para dar su conformidad [A/E] ([Res. CAVALI 045-2016](https://cdn.www.gob.pe/uploads/document/file/4191886/045-2016.pdf); [CMS](https://cms.law/en/per/publication/como-cobrar-una-factura-negociable)); el ERP debe marcar la factura como cedida y redirigir el cobro al factor.

## Las planillas cambiaron de RMV y de PLAME, pero no de tasas previsionales

La **RMV es S/ 1 230 desde el 1-oct-2026** (D.S. 015-2026-TR); un segundo tramo a S/ 1 300 requiere otro D.S. en el primer semestre de 2027 [A] ([El Peruano](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales); [D.S. 015-2026-TR](https://img.lpderecho.pe/wp-content/uploads/2026/09/DS-015-2026-TR-LPDerecho.pdf)). De ella se derivan la asignación familiar (S/ 123), la mínima nocturna (S/ 1 660,50), el aporte mínimo a EsSalud (S/ 110,70), la remuneración diaria agraria (S/ 41) y la BETA (S/ 369) [A]. La CTS de mayo de 2026 usó asignación familiar de S/ 113 y la de noviembre S/ 123, así que **todo concepto derivado se calcula desde una tabla RMV con vigencia**. La **PLAME vigente es la 4.7** (RS 000213-2026/SUNAT), obligatoria desde el 30-oct-2026 para periodos desde octubre de 2026 y usada también para rectificar periodos desde noviembre de 2011 [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/pdt-plame); [RS 000213-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000213-2026.pdf)). Hubo tres versiones en 13 meses (4.5, 4.6, 4.7), y la tabla de descargas de SUNAT seguía mostrando la 4.6: el exportador debe versionarse por versión del PDT y poder regenerar periodos pasados con el layout vigente. El layout de los archivos .rem, .jor, .snl, .toc y demás y las tablas paramétricas 21 y 22 no se obtuvieron **[NV]**.

La reforma previsional (Ley 32123, D.S. 189-2025-EF, modificado por el **D.S. 061-2026-EF** del 16-abr-2026) **no cambia las tasas de los dependientes**: ONP 13 %, AFP 10 % más comisión y prima, EsSalud 9 % [A/E] ([MEF, D.S. 061-2026-EF](https://www.gob.pe/institucion/mef/normas-legales/8058441-061-2026-ef); [Buk](https://www.buk.pe/blog/ley-de-afp)). El D.S. 061-2026-EF derogó la retención y declaración de aportes de independientes, alineado con la Ley 32445 [A] ([El Peruano](https://elperuano.pe/noticia/293687-mef-aporte-de-trabajadores-independientes-al-sistema-previsional-seguira-siendo-voluntario)). Desde el 6-sep-2025 el empleador debe **pedir la constancia de afiliación previsional** al contratar, y el aporte por consumo (1 % de boletas con DNI) se computa desde el 1-ene-2027 sin pasar por planilla [E] ([PerúContable](https://www.perucontable.com/laboral/los-10-cambios-laborales-2026-principales-modificaciones-que-empleadores-y-trabajadores-deben-conocer/)). Las tasas AFP del devengue de octubre de 2026 (prima **1,37 %**; comisión sobre flujo de 1,47 % a 1,69 %) y la RMA del cuarto trimestre (S/ 12 732,70) vienen de Buk, que las atribuye a la SBS; la página de la SBS no abrió y las fuentes discrepan sobre por qué la prima bajó de 1,84 % [E] ([Buk](https://www.buk.pe/blog/tasas-afp); [SBS](https://www.sbs.gob.pe/app/spp/empleadores/comisiones_spp/Paginas/comision_prima.aspx)). La 5ta categoría mantiene la deducción de 7 UIT (S/ 38 500) y la escala de 8 % a 30 % [E] ([PerúGestiona](https://perugestiona.pe/tramites-sunat/renta-quinta-categoria-calculo/)); algunos blogs aún usan la UIT 2025, lo que muestra el riesgo de copiar parámetros de fuentes E.

En beneficios, la CTS se deposita hasta el 15 de mayo y el 15 de noviembre, con base que incluye 1/6 de la gratificación [A] ([El Peruano, CTS](https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito)); la **Ley 32322** permite disponer del 100 % hasta el 31-dic-2026 [E] ([EY](https://www.ey.com/es_pe/newsroom/2026/04/deposito-retiro-cts-2026)); y la **Ley 32563** (23-mar-2026) dio gratificación y CTS a los CAS sin la bonificación de la Ley 30334 [E] ([El Peruano](https://elperuano.pe/noticia/300846-trabaja-bajo-el-regimen-cas-conozca-como-se-pagaran-las-gratificaciones-y-la-cts)). SUNAFIL confirma que **sin inscripción en el REMYPE se aplica el régimen general** [A] ([SUNAFIL](https://www.gob.pe/institucion/sunafil/noticias/1389500-pequenas-empresas-que-no-esten-inscritas-en-el-remype-tienen-que-pagar-cts-completa)), así que el régimen laboral se resuelve por empleador, fecha de inscripción y trabajador. Gratificaciones, vacaciones, utilidades, liquidación, horas extras, SCTR, Vida Ley, EsSalud agrario 2026 y el layout de AFPnet quedan como conocimiento previo **[NV]**.

## El kardex, la DAM y los activos piden datos que Odoo estándar no guarda

El kardex legal (formatos **12.1** en unidades y **13.1** valorizado de la RS 234-2006/SUNAT) se lleva **por establecimiento, almacén y existencia**, y cada movimiento identifica tipo de existencia (tabla 5), unidad (tabla 6), tipo de documento (tabla 10), serie y número del documento de sustento, y tipo de operación (tabla 12); el 13.1 declara además el método de valuación [A] ([RS 234-2006](https://www.sunat.gob.pe/legislacion/superin/2006/234.htm)). Odoo genera el PLE 12.1 y 13.1 con `l10n_pe_reports_stock` [B] ([Odoo 17.4](https://www.odoo.com/documentation/saas-17.4/applications/finance/fiscal_localizations/peru.html)), pero el estándar no guarda el código de la tabla 12 ni el documento real: módulos de pago de terceros cubren ese hueco [C] ([l10n_pe_stock_operation_type](https://apps.odoo.com/apps/modules/19.0/l10n_pe_stock_operation_type); [l10n_pe_reports_stock_transfer_document](https://apps.odoo.com/apps/modules/19.0/l10n_pe_reports_stock_transfer_document)). Es un requisito concreto que un ERP propio puede resolver desde el modelo de datos. Para **desmedros**, la RS 000237-2023/SUNAT redujo la comunicación previa a **2 días hábiles** por SUNAT Virtual, con código de producto de Naciones Unidas [A] ([RS 237-2023](https://ww3.sunat.gob.pe/legislacion/superin/2023/000237-2023.pdf)); el acta notarial se presenta en 10 días hábiles, y hay una vía sin notario si el costo destruido acumulado del año no pasa de **10 UIT** [E] ([La Cámara](https://lacamara.pe/destruccion-de-existencias-como-pueden-las-empresas-deducir-los-gastos-ante-sunat/?print=pdf)). Los métodos de valuación admitidos (art. 62 LIR) y los códigos exactos de la tabla 12 quedan **[NV]**.

En **importaciones**, SUNAT lista ad valorem de **0 %, 6 % u 11 %**, IGV 16 % + IPM 2 %, ISC, antidumping, compensatorios y percepción [A] ([SUNAT Orientación Aduanera](https://www.sunat.gob.pe/orientacionaduanera/despsimpimportacion/pagos.html)). La Ley General de Aduanas tuvo cambios en 2026 por el **D. Leg. 1711** y el **D.S. 076-2026-EF** [A] ([SUNAT, D. Leg. 1711](https://www.sunat.gob.pe/legislacion/procedim/normasadua/gja-03/ctrlCambios/anexos/DLeg1711.pdf); [MEF, D.S. 076-2026-EF](https://www.mef.gob.pe/en/por-instrumento/decreto-supremo/35311-decreto-supremo-n-076-2026-ef/file)). El módulo necesita un expediente de importación con DAM, régimen, Incoterm y tipo de cambio de la DAM, prorrateo de ad valorem, flete, seguro y gastos como costo, y el IGV, el IPM y la percepción como crédito. Los costos que llegan después del ingreso exigen ajustes de valor que también deben salir en el 13.1. Los servicios de integración de SUNAT Aduanas, la dinámica de la cuenta 28 y el tratamiento de la diferencia de cambio no se investigaron **[NV]**.

En **activos fijos**, las tasas máximas tributarias son 5 % para edificaciones, 25 % para equipos de procesamiento de datos, 20 % para vehículos terrestres y 10 % para maquinaria y otros bienes [E] ([PeruContable](https://www.perucontable.com/tributaria/cuales-son-las-tasas-de-depreciacion-aceptadas-por-la-sunat-guia-esencial/)). Los regímenes acelerados del D. Leg. 1488 y la **Ley 31652** (edificios hasta 33,33 %, vehículos eléctricos hasta 50 %, D.S. 156-2023-EF) ya no admiten altas nuevas, pero siguen corriendo para activos de 2020-2024 [A/E] ([D.S. 156-2023-EF](https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_156-2023-ef.pdf)). Por eso cada activo guarda su régimen tributario y el ERP lleva **doble libro** (NIC 16 contable y tributario) con conciliación hacia NIC 12. El Registro de Activos Fijos tiene los formatos 7.1 a 7.4 y el Registro de Costos los formatos 10.1 a 10.3 [A] ([RS 234-2006](https://www.sunat.gob.pe/legislacion/superin/2006/234.htm)).

## Greenter y OpenUBL lideran un ecosistema donde OCA ya no cuenta

Los catálogos de CPE siguen siendo el **Anexo 8 de la RS 097-2012/SUNAT**, y las resoluciones de 2026 los citan por número [A] ([Anexo RS 000048-2026](https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf)). La versión operativa vive en los **Excel de reglas de validación**: según `greenter/sunat-catalog`, la vigente es la del **26-ago-2026 para CPE** (41 catálogos, 2 077 códigos de retorno) y la del **6-nov-2026 para GRE** (14 catálogos, 2 040 códigos), y un mismo catálogo puede diferir entre ambas fuentes [C] ([thegreenter/sunat-catalog](https://github.com/thegreenter/sunat-catalog)). No hay JSON oficial y cpe.sunat.gob.pe responde 403 con un desafío de Cloudflare a la descarga automatizada, así que la sincronización de catálogos será semimanual y versionada por fecha del Excel y por fuente (CPE/GRE). El **ubigeo exigido es el del INEI** (catálogo 13) [A] ([Anexo D RS 357-2015](https://www.sunat.gob.pe/legislacion/superin/2015/anexoD-357-2015.pdf)); Odoo 19 trae 1 875 distritos en CSV como punto de partida [B] ([odoo/odoo l10n_pe](https://github.com/odoo/odoo/tree/19.0/addons/l10n_pe)). El RUC usa **CIIU Rev. 4** con una actividad principal y hasta dos secundarias [A] ([SUNAT Orientación](https://orientacion.sunat.gob.pe/3-actualizacion-de-actividad-economica)). Las tablas del PLE solo existen en PDF dentro de resoluciones y cambian de numeración entre PLE y SIRE (tabla 10 frente a tabla 3) [A] ([Anexo RS 112-2021](https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf)).

Para validar terceros, el **padrón reducido del RUC** se publica gratis y a diario: el 4-dic-2026 pesaba **396 MB comprimido** y traía estado, condición, ubigeo y domicilio, pero no CIIU ni régimen [A] ([SUNAT, padrón reducido](http://www.sunat.gob.pe/descargaPRR/mrc137_padron_reducido.html)). Los padrones de agentes de retención y buenos contribuyentes se descargan como TXT zip; la ruta del padrón de percepción probada dio 404 [A, prueba propia]. Para el DNI, la única vía oficial es un **convenio con RENIEC con tarifas** [A] ([gob.pe/13543](https://www.gob.pe/13543)), y proveedores como Decolecta/apis.net.pe declaran hacer scraping de fuentes oficiales [E] ([decolecta.com](https://decolecta.com)), un riesgo de continuidad y de datos personales bajo la Ley 29733.

| Componente | Licencia | Estado a dic-2026 | Uso recomendado |
|---|---|---|---|
| [Greenter](https://github.com/thegreenter/greenter) | MIT | v5.5.0 (27-nov-2026), ~21 contribuidores, PHPStan/Psalm/SonarCloud; `UPGRADE-6.0.md` anuncia v6 solo UBL 2.1 y GRE 2022 | Núcleo CPE en PHP; fijar versión |
| [greenter/xmldsig](https://github.com/thegreenter/xmldsig) | BSD-3 | v6.0.0, ~1 M descargas | Firma XMLDSig |
| [Lycet](https://github.com/giansalex/lycet) | MIT | v1.4.0 (nov-2026) | Microservicio REST para stacks no PHP |
| [xhandler-java](https://github.com/project-openubl/xhandler-java) / [xhandler-rust](https://github.com/project-openubl/xhandler-rust) | Apache-2.0 | Activos; Maven Central en 5.0.2 (2024) frente a release 5.1.1 en GitHub | Alternativa JVM/Rust/WASM |
| [OCA/l10n-peru](https://github.com/OCA/l10n-peru) | AGPL-3.0 | **Inactivo de hecho**: módulos solo en 7.0, 8.0 y 12.0; último PR de 2020 | Descartar como referencia |
| Odoo `l10n_pe`, `l10n_pe_pos` | LGPL-3 | Únicos `l10n_pe*` en Community 19.0 | Plan contable, ubigeo, tipos de documento |
| Odoo `l10n_pe_edi` y reportes | Enterprise | Documentados por Odoo, ausentes del repositorio Community | Referencia funcional, no de código |

La conclusión de licencias es directa: MIT, BSD y Apache permiten construir producto comercial y SaaS, mientras AGPL y GPL imponen obligaciones. Fuera de PHP, ningún componente de PLE, SIRE o catálogos tiene adopción (el más visible, `contaperu`, tiene 7 estrellas) [C/E], así que esos datos conviene construirlos en casa.

## Nadie mide la cuota de mercado, pero el núcleo de cumplimiento es común

El benchmark confirma que **no existe estudio independiente de cuota de mercado de ERP en Perú**; las cifras de "65 % de medianas y grandes empresas con ERP" vienen de blogs de proveedores sin enlace al original [E] ([Softland](https://softland.com/pe/proveedores-erp-peru/)). El proxy oficial más prometedor, el capítulo "Uso de software" del INEI TIC Empresas 2023, no se pudo leer [A] ([INEI](https://www.gob.pe/es/institucion/inei/informes-publicaciones/7820458-peru-information-and-communication-technologies-in-companies-2023)). El mercado pyme y mediano lo ocupan suites locales nacidas contables (**CONCAR** de Real Systems, **Starsoft** desde 1998), regionales en la nube (**Softland/Ofisis**, **Defontana**, **Siigo**) y **Odoo** con localización oficial [B/E] ([Starsoft](https://www.starsoft.com.pe/); [Softland Perú](https://softland.com/pe/productos/ofisis-erp/); [Odoo 19 Perú](https://www.odoo.com/documentation/19.0/es/applications/finance/fiscal_localizations/peru.html)). Solo Siigo publica precios: desde **USD 200 al año** (facturador) hasta USD 1 200 (Premium), sin IGV [B/E] ([Siigo](https://www.siigo.com/pe/precios-siigo/)). En la capa CPE, **Nubefact** (OSE y PSE) cobra desde **S/ 70 al mes** por 500 documentos, con API REST JSON/TXT que oculta UBL y firma: es el patrón de referencia para la API de facturación de un ERP pyme [B/E] ([Nubefact](https://www.nubefact.com/precios)). Odoo nombra a **Digiflow** como OSE integrado de forma nativa [B]. El padrón oficial de OSE indexado data de marzo de 2025 y la lista vigente debe bajarse a mano [A].

La nota de benchmark afirmó que la RS 000048-2026/SUNAT obliga a nuevos emisores a usar SEE-OSE "desde el 01.07.2026". **Ese conflicto se resuelve a favor de la postergación**: la RS 000143-2026/SUNAT (29-jul-2026) pospuso la vigencia de la RS 000048-2026 y movió la designación de nuevos emisores al **1-abr-2027** [A] ([RS 000143-2026](https://www.sunat.gob.pe/legislacion/superin/2026/000143-2026.pdf); [El Peruano](https://www.elperuano.pe/noticia/301487-sunat-amplia-plazos-para-implementar-nuevas-reglas-de-emision-electronica-conoce-las-nuevas-fechas)). No se encontró evidencia en contra. El mercado de integraciones OSE crecerá en 2027, no en 2026.

La academia peruana aporta casos más que modelos. Hay tesis de implementación de CONCAR, Starsoft, SAP Business One y Oracle EBS en UPN, UWiener, UPSJB, PUCP, UCSM y UTP [C/D], útiles como levantamientos de procesos reales. Los trabajos de factores críticos de éxito señalan la **resistencia de los usuarios** como causa recurrente (USAT, 2017) [C] ([USAT](https://repositorio.usat.edu.pe/bitstreams/bef7b0b1-99a0-4908-afaa-12b595ab6a7f/download)), y una tesis de la UNI de 2023 reporta que una microempresa de Arequipa cumplió solo el 31 % de los FCE, aunque la correspondencia entre título y URL no se verificó [C, NV] ([UNI](https://repositorio.uni.edu.pe/bitstream/20.500.14076/28673/1/ticlavilca_al.pdf)). No se halló ninguna tesis con modelos de datos explícitos de ERP peruano.

## Mapa de evidencia: qué está verificado y qué no

| Dominio | Verificado (A o B) | Solo con fuente E o C | Pendiente o [NV] |
|---|---|---|---|
| Regímenes y libros | UIT 2026; PCGE 2026 desde 2028; umbrales 500/1 500 UIT de inventarios y costos | Tasas y topes NRUS/RER/RMT; escala de libros por tramo | Texto del art. 65 LIR y RS 234-2006 consolidada; cronograma SIRE de no principales; umbral PLE |
| Impuestos indirectos | IGV 18 %; tasa MYPE 10,5 %/15 %; bancarización; ICBPER; anuncio de reforma SPOT | D.S. 104-2026-EF; D. Leg. 1713/1716; reglas de cargo 51-53 | Ley 32219; D.S. 205-2026-EF; montos ISC 2026; norma de la reforma |
| Tesorería | API BCRP y series SBS; art. 34 RLIR; ITF; CCI de 20 dígitos; CAVALI; FV 1697 | Plazo de 8 días; layout de detracciones de tercero | Dígito de control CCI; layouts de bancos; MT940/camt.053; layout oficial de detracciones |
| Planillas | RMV y derivados; PLAME 4.7; D.S. 061-2026-EF; CTS; REMYPE | Tasas AFP y RMA; 5ta; Ley 32322; Ley 32563 | Layouts PLAME y AFPnet; tablas 21/22; gratificaciones, vacaciones, utilidades, SCTR, EsSalud agrario |
| Inventarios, importaciones y activos | Formatos 12.1/13.1/7.x/10.x; RS 237-2023; tributos de importación; D. Leg. 1711 | D. Leg. 1714 en detalle; tasas de depreciación; vía de 10 UIT | Art. 62 LIR; tabla 12; cuenta 28; servicios de Aduanas; NIC 12/16 en Perú |
| Datos de referencia | Anexo 8; ubigeo INEI; CIIU Rev. 4; padrón reducido; RENIEC | Fechas de los Excel de catálogos (vía Greenter) | URL y nombre de los Excel; tablas PLE vigentes; padrón de percepción |
| Benchmark y academia | Localización Odoo; postergación CPE a 2027 | Precios Siigo/Nubefact; tesis de caso | Padrón OSE/PSE vigente; INEI TIC; partners SAP B1; Odoo Enterprise |

## Conclusión

La investigación cambia la naturaleza del problema: el riesgo principal de un ERP peruano no está en la lógica contable, que es estable y está bien documentada, sino en **la cadena de suministro de datos regulatorios**. Tasas, padrones, catálogos y layouts llegan por canales heterogéneos (RS en PDF, Excel detrás de Cloudflare, TXT en zip, portales sin API, especificaciones bancarias bajo contrato) y cambian varias veces al año. La ventaja de un ERP local frente a CONCAR, Starsoft u Odoo no será saber más normas, sino tener un repositorio de datos de referencia versionados, con fuente y fecha, que alimente varios ERP y detecte el cambio antes que el cliente. Los huecos que hoy cubren módulos de pago en Odoo (tabla 12, documento real en el kardex, EDI fuera de Enterprise) son también la oportunidad de diferenciación.

La segunda implicación es de método. Casi la mitad de los parámetros operativos solo tiene respaldo de blogs, y uno de ellos ya usa la UIT equivocada para 2026. Sin un contador aliado y sin lectura directa de las normas, la base de conocimiento repetiría errores ajenos. El siguiente ciclo debería priorizar extraer los textos oficiales que se bloquearon (layouts de detracciones y PLAME, art. 35, 62 y 65 de la LIR, Ley 32219) antes de escribir más fichas.

## Actualizaciones al plan v0.2

### Correcciones a la sección 2 del plan

| Sección | Cambio concreto |
|---|---|
| 2.4 CPE | Mantener la postergación (RS 000143-2026, emisores nuevos al 1-abr-2027) y registrar como **conflicto resuelto** la afirmación "SEE-OSE desde 01.07.2026" de la nota de benchmark. Agregar la RS 000108-2026 y los Excel de validación (CPE 26-08-2026, GRE 06-11-2026) como insumos del módulo. |
| 2.6 Integraciones | Reemplazar "Tipo de cambio: no se encontró API" por: **API REST BCRP, series PD04639PD (compra) y PD04640PD (venta)**, nivel A; SUNAT solo republica el TC SBS. Agregar filas: detracciones (TXT por SOL), CAVALI (aplicativo web), padrón reducido RUC (zip diario). |
| 2.7 Retenciones y detracciones | Agregar D. Leg. 1713 (recaudación de fondos con deuda exigible), D. Leg. 1716 (delito por constancias falsas), RS 000024 y 000047-2026 (Formulario 617) y liberación por FV 1697. |
| 2.8 Planillas | Agregar RMV S/ 1 230 (D.S. 015-2026-TR), PLAME 4.7 (RS 000213-2026), constancia de afiliación previsional, Ley 32322 (CTS) y Ley 32563 (CAS). Precisar que la reforma no cambia tasas de dependientes. |
| 2.11 Referencias técnicas | **Odoo:** separar `l10n_pe` y `l10n_pe_pos` (Community, LGPL-3, B/C) de `l10n_pe_edi`, `l10n_pe_reports`, `l10n_pe_edi_stock` y `l10n_pe_reports_stock` (**Enterprise**: referencia funcional por documentación, código no auditable). **OCA/l10n-peru:** cambiar "C (por evaluar)" por "**inactivo de hecho** (módulos solo 7.0/8.0/12.0, último PR 2020, AGPL); no usar". **Greenter:** actualizar a v5.5.0 (nov-2026), xmldsig v6.0.0 y v6 anunciada solo UBL 2.1/GRE 2022. Agregar Lycet, greenter/sunat-catalog, ubl-validator y Project OpenUBL (Apache-2.0). |
| 2.12 Mercado | Agregar CONCAR (Real Systems) y Siigo al benchmark; Nubefact y Digiflow como capa CPE; INEI TIC Empresas 2023 como proxy oficial por revisar. |
| Niveles de evidencia | Incorporar **D** (especialistas, usuarios y tesis de caso), que ya usa la nota de benchmark. |

### Nuevas fichas candidatas

| ID propuesto | Ficha | Prioridad |
|---|---|---|
| PE-TAX-010 | Régimen tributario con vigencia y fórmula de pago a cuenta | P0 |
| PE-TAX-011 | Tasa IGV por año y contribuyente (MYPE restaurantes/hoteles) | P0 |
| PE-TAX-012 | Percepciones en venta interna (2 %/0,5 %/1 %, cargos 51-53, comprobante 40) | P0 |
| PE-TAX-013 | Percepción en importación (D. Leg. 1714, D.S. 104-2026-EF, "mayor de") | P1 |
| PE-TAX-014 | Bancarización y medio de pago en CxP | P0 |
| PE-TAX-015 | ICBPER | P1 |
| PE-TAX-016 | ISC (tres sistemas, base del IGV) | P1 |
| PE-TRE-001 | Tipo de cambio SBS desde la API BCRP | P0 |
| PE-TRE-002 | Cuenta de detracciones BN: TXT masivo, constancia, liberación y recaudación | P0 |
| PE-TRE-003 | Adaptador de pagos masivos por banco | P0 |
| PE-TRE-004 | Validación de CCI | P1 |
| PE-TRE-005 | Factura negociable y factoring (CAVALI) | P1 |
| PE-LAB-001 | Tabla RMV y conceptos derivados | P1 |
| PE-LAB-002 | Exportación PLAME por versión (4.5/4.6/4.7) | P1 |
| PE-LAB-003 | Aportes AFP/ONP/EsSalud con tasas por devengue y RMA | P1 |
| PE-LAB-004 | Régimen laboral (general, REMYPE, agrario, CAS) | P1 |
| PE-INV-001 | Kardex 12.1/13.1 por almacén con tablas 5/6/10/12 | P1 |
| PE-INV-002 | Desmedros (RS 237-2023, tope 10 UIT) | P1 |
| PE-IMP-001 | Expediente de importación y costeo de DAM | P1 |
| PE-AF-001 | Doble libro de activos y regímenes de depreciación | P1 |
| PE-REF-001 | Catálogos CPE/GRE versionados por fecha de Excel | P0 |
| PE-REF-002 | Réplica local del padrón reducido RUC | P0 |
| PE-REF-003 | Ubigeo INEI versionado | P1 |

### Principios de diseño que se agregan a la sección 3

Se proponen cinco principios nuevos. Octavo: **los conceptos derivados se calculan, no se guardan**; asignación familiar, aporte mínimo EsSalud y topes salen de RMV o UIT con vigencia. Noveno: **los catálogos se versionan por fuente** (CPE frente a GRE) y por fecha del Excel, no como tabla global. Décimo: **el documento de sustento real viaja con cada movimiento** de inventario (tipo, serie y número de comprobante o guía, código de tabla 12), nunca la secuencia interna. Undécimo: **las dependencias de terceros no oficiales son opcionales y reemplazables** (consultas DNI o TC por scraping, módulos de pago de Odoo). Duodécimo: **las licencias se evalúan antes de reutilizar**: se aceptan MIT, BSD y Apache; AGPL y GPL requieren decisión explícita del responsable del proyecto.

### Temas para la vigilancia normativa (sección 4)

| Tema | Qué vigilar | Fuente |
|---|---|---|
| Reforma SPOT y retenciones | RS que modifiquen anexos de la RS 183-2004 o designen agentes | SUNAT Superintendencia, El Peruano |
| CPE 2027 | Anexos de la RS 000048-2026 y nuevas postergaciones antes del 1-abr-2027 | SUNAT, cpe.sunat.gob.pe |
| Catálogos | Nuevas versiones de los Excel de validación CPE y GRE | cpe.sunat.gob.pe (manual) y releases de greenter/sunat-catalog |
| RMV segundo tramo | D.S. del primer semestre de 2027 y nueva versión de PLAME | El Peruano, SUNAT PDT |
| AFP | Comisiones, prima y RMA por devengue | SBS |
| IGV MYPE restaurantes | Prórroga o cambio después de 2027 | Congreso, El Peruano |
| Percepciones | Lista trimestral de exceptuados y montos fijos por subpartida | El Peruano (D.S. del MEF), SUNAT Aduanas |
| SIRE | Cronograma para no principales y versiones de la API | SUNAT, cpe.sunat.gob.pe |
| Aduanas | Nueva Ley General de Aduanas en proyecto | Congreso, SUNAT |
| Padrones | `Last-Modified` de agentes de retención y buenos contribuyentes | sunat.gob.pe/descarga |

### Pendientes priorizados

| # | Pendiente | Por qué primero | Prioridad |
|---|---|---|---|
| 1 | Extraer el layout oficial del instructivo de pago masivo de detracciones v3 (OCR o descarga manual) | Bloquea PE-TRE-002 | P0 |
| 2 | Leer los anexos de la RS 000048-2026 y la RS 000143-2026 completas | Define el roadmap CPE 2027 | P0 |
| 3 | Descargar a mano los Excel de validación CPE/GRE y el padrón OSE/PSE vigente | Cloudflare bloquea la automatización | P0 |
| 4 | Confirmar con norma el art. 65 LIR, la RS 234-2006 consolidada y el cronograma SIRE de no principales | Matriz de obligaciones de la fase 1 | P0 |
| 5 | Leer la Ley 32219 y verificar en El Peruano el D.S. 205-2026-EF | Tasa IGV MYPE y exceptuados de percepción | P0 |
| 6 | Revisar correlativos de RS SUNAT posteriores a septiembre de 2026 | Detectar la reforma SPOT y retenciones | P0 |
| 7 | Obtener el Anexo 3 de la PLAME 4.7, las tablas 21/22 y el layout de AFPnet | Bloquea el motor de planillas | P1 |
| 8 | Confirmar tasas AFP y RMA de diciembre de 2026 en la SBS | Hoy solo hay fuente E | P1 |
| 9 | Leer arts. 21, 22, 35 y 62 del Reglamento LIR y LIR | Kardex, valuación y activos | P1 |
| 10 | Pedir a la CCE o a un banco el algoritmo del CCI y, vía primer cliente, los layouts bancarios | Validación y pagos | P1 |
| 11 | Revisar el capítulo "Uso de software" del INEI TIC 2023 y abrir cada tesis citada | Benchmark y academia | P2 |
| 12 | Documentar Odoo Enterprise `l10n_pe_edi` y partners SAP B1 en Perú | Benchmark | P2 |

## Fuentes

**Normas y fuentes oficiales (A)**
- El Peruano, Res. 002-2026-EF/30 (PCGE 2026): https://busquedas.elperuano.pe/dispositivo/NL/2550786-1
- SUNAT, NP 008-2026: https://www.sunat.gob.pe/salaprensa/2026/febrero/NotaPrensaN0082026.docx
- SUNAT Orientación, tasa IGV restaurantes y hoteles: https://orientacion.sunat.gob.pe/node/1981
- SUNAT Orientación, bancarización: https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion
- RS 000047-2026/SUNAT: https://www.sunat.gob.pe/legislacion/superin/2026/000047-2026.pdf
- RS 000024-2026/SUNAT: https://www.sunat.gob.pe/legislacion/superin/2026/000024-2026.pdf
- RS 000048-2026/SUNAT: https://www.sunat.gob.pe/legislacion/superin/2026/000048-2026.pdf
- Anexo RS 000048-2026: https://www.sunat.gob.pe/legislacion/superin/2026/anexo-000048-2026.pdf
- RS 000143-2026/SUNAT: https://www.sunat.gob.pe/legislacion/superin/2026/000143-2026.pdf
- El Peruano, postergación CPE: https://www.elperuano.pe/noticia/301487-sunat-amplia-plazos-para-implementar-nuevas-reglas-de-emision-electronica-conoce-las-nuevas-fechas
- RS 000213-2026/SUNAT (PLAME 4.7): https://www.sunat.gob.pe/legislacion/superin/2026/000213-2026.pdf
- SUNAT Orientación, PDT PLAME: https://orientacion.sunat.gob.pe/pdt-plame
- MEF, análisis de tributos 2023 (ICBPER): https://www.mef.gob.pe/contenidos/tributos/doc/Analisis_rendimiento_tributos_2023.pdf
- Anexos RS 150-2019/SUNAT: https://ww3.sunat.gob.pe/legislacion/superin/2019/anexos-150-2019.pdf
- SUNAT, Apéndice IV ISC: https://www.sunat.gob.pe/legislacion/igv/ley/apendiceIV-d.pdf
- D. Leg. 1714 (copia LP): https://img.lpderecho.pe/wp-content/uploads/2026/02/Decreto-Legislativo-1714-LPDerecho.pdf
- El Peruano, anuncio de reforma SPOT: https://elperuano.pe/noticia/304544-sunat-anuncia-cambios-en-detracciones-y-retenciones-para-fortalecer-el-pago-de-impuestos
- SUNAT, Reglamento LIR cap. IX: https://www.sunat.gob.pe/legislacion/renta/regla/cap9.pdf
- SUNAT, Informe 039-2017: https://www.sunat.gob.pe/legislacion/oficios/2017/informe-oficios/i039-2017-7T0000.pdf
- BCRP, series SBS: https://estadisticas.bcrp.gob.pe/estadisticas/series/diarias/resultados/PD04639PD-PD04640PD/html/2026-09-04/2026-09-07/
- BCRP, API PD04640PD: https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PD04640PD
- BCRP, estrategia de interoperabilidad 2025: https://www.bcrp.gob.pe/docs/Sistema-Pagos/articulos/estrategia-de-interoperabilidad-2025-1.pdf
- SUNAT Orientación, ITF: https://orientacion.sunat.gob.pe/07-la-tasa-del-impuesto-itf-empresas
- BBVA Perú, CCI: https://www.bbva.pe/personas/productos/cuentas/servicios/interbancario-cci-codigo-swift.html
- BBVA, pago a proveedores: https://www.bbva.pe/empresas/productos/cobros-y-pagos/proveedores.html
- SUNAT, instructivo pago masivo detracciones v3: https://www.sunat.gob.pe/orientacion/Detracciones/InstructivoPagoMasivonuevaversionv3.pdf
- SUNAT Orientación, liberación de fondos: https://orientacion.sunat.gob.pe/3148-02-procedimientos-liberacion-de-fondos-empresas
- CAVALI, Res. 045-2016: https://cdn.www.gob.pe/uploads/document/file/4191886/045-2016.pdf
- El Peruano, RMV 2026: https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales
- D.S. 015-2026-TR (copia LP): https://img.lpderecho.pe/wp-content/uploads/2026/09/DS-015-2026-TR-LPDerecho.pdf
- MEF, D.S. 061-2026-EF: https://www.gob.pe/institucion/mef/normas-legales/8058441-061-2026-ef
- El Peruano, aporte voluntario de independientes: https://elperuano.pe/noticia/293687-mef-aporte-de-trabajadores-independientes-al-sistema-previsional-seguira-siendo-voluntario
- El Peruano, CTS: https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito
- El Peruano, CAS: https://elperuano.pe/noticia/300846-trabaja-bajo-el-regimen-cas-conozca-como-se-pagaran-las-gratificaciones-y-la-cts
- SUNAFIL, REMYPE: https://www.gob.pe/institucion/sunafil/noticias/1389500-pequenas-empresas-que-no-esten-inscritas-en-el-remype-tienen-que-pagar-cts-completa
- SBS, comisiones y primas: https://www.sbs.gob.pe/app/spp/empleadores/comisiones_spp/Paginas/comision_prima.aspx
- RS 234-2006/SUNAT: https://www.sunat.gob.pe/legislacion/superin/2006/234.htm
- SUNAT, Informe 135-2015: https://www.sunat.gob.pe/legislacion/oficios/2015/informe-oficios/i135-2015.pdf
- SUNAT, Directiva 002-2000: https://www.sunat.gob.pe/legislacion/direc/2000/00200.htm
- RS 000237-2023/SUNAT: https://ww3.sunat.gob.pe/legislacion/superin/2023/000237-2023.pdf
- SUNAT Orientación Aduanera, pagos: https://www.sunat.gob.pe/orientacionaduanera/despsimpimportacion/pagos.html
- SUNAT, D. Leg. 1711: https://www.sunat.gob.pe/legislacion/procedim/normasadua/gja-03/ctrlCambios/anexos/DLeg1711.pdf
- MEF, D.S. 076-2026-EF: https://www.mef.gob.pe/en/por-instrumento/decreto-supremo/35311-decreto-supremo-n-076-2026-ef/file
- D.S. 156-2023-EF: https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_156-2023-ef.pdf
- Anexo D RS 357-2015 (catálogo 13 y tabla 10): https://www.sunat.gob.pe/legislacion/superin/2015/anexoD-357-2015.pdf
- Anexo RS 112-2021: https://www.sunat.gob.pe/legislacion/superin/2021/anexo-112-2021.pdf
- SUNAT Orientación, CIIU: https://orientacion.sunat.gob.pe/3-actualizacion-de-actividad-economica
- SUNAT, padrón reducido RUC: http://www.sunat.gob.pe/descargaPRR/mrc137_padron_reducido.html
- RENIEC, convenios: https://www.gob.pe/13543
- INEI, TIC en las Empresas 2023: https://www.gob.pe/es/institucion/inei/informes-publicaciones/7820458-peru-information-and-communication-technologies-in-companies-2023

**Documentación de ERP y proveedores (B)**
- Odoo 19, localización Perú: https://www.odoo.com/documentation/19.0/es/applications/finance/fiscal_localizations/peru.html
- Odoo 17, localización Perú: https://www.odoo.com/documentation/17.0/es/applications/finance/fiscal_localizations/peru.html
- Odoo 17.4, reportes de stock: https://www.odoo.com/documentation/saas-17.4/applications/finance/fiscal_localizations/peru.html
- Starsoft: https://www.starsoft.com.pe/
- Softland, Ofisis ERP: https://softland.com/pe/productos/ofisis-erp/
- Siigo Perú, precios: https://www.siigo.com/pe/precios-siigo/
- Nubefact, precios: https://www.nubefact.com/precios

**Repositorios y módulos (C)**
- Greenter: https://github.com/thegreenter/greenter
- greenter/xmldsig: https://github.com/thegreenter/xmldsig
- greenter/sunat-catalog: https://github.com/thegreenter/sunat-catalog
- Lycet: https://github.com/giansalex/lycet
- OpenUBL xhandler-java: https://github.com/project-openubl/xhandler-java
- OpenUBL xhandler-rust: https://github.com/project-openubl/xhandler-rust
- OCA/l10n-peru: https://github.com/OCA/l10n-peru
- Odoo l10n_pe (Community 19.0): https://github.com/odoo/odoo/tree/19.0/addons/l10n_pe
- Odoo Apps, l10n_pe_currency: https://apps.odoo.com/apps/modules/18.0/l10n_pe_currency
- Odoo Apps, l10n_pe_stock_operation_type: https://apps.odoo.com/apps/modules/19.0/l10n_pe_stock_operation_type
- Odoo Apps, l10n_pe_reports_stock_transfer_document: https://apps.odoo.com/apps/modules/19.0/l10n_pe_reports_stock_transfer_document

**Academia y especialistas (C/D)**
- USAT, factores organizacionales ERP: https://repositorio.usat.edu.pe/bitstreams/bef7b0b1-99a0-4908-afaa-12b595ab6a7f/download
- UNI, FCE en microempresa de Arequipa (correspondencia NV): https://repositorio.uni.edu.pe/bitstream/20.500.14076/28673/1/ticlavilca_al.pdf
- CMS, factura negociable: https://cms.law/en/per/publication/como-cobrar-una-factura-negociable

**Fuentes secundarias (E)**
- Contabuz Pro, regímenes 2026: https://contabuzpro.com/blog/regimenes-tributarios-peru-2026
- BBVA, regímenes tributarios: https://www.bbva.com/es/pe/empresas/regimenes-tributarios-sunat-cual-elegir-obligaciones-y-beneficios-de-cada-uno/
- GCF Contadores, libros 2025: https://gcfcontadores.com/libros-contables-obligatorios-2025-guia-esencial-segun-tu-regimen-y-nivel-de-ingresos/
- PeruContable, libros por régimen: https://www.perucontable.com/contabilidad/libros-contables-obligatorios-de-acuerdo-al-regimen-tributario/
- PeruGestiona, libros electrónicos: https://perugestiona.pe/tramites-sunat/libros-contables-electronicos/
- La República, IGV restaurantes: https://larepublica.pe/economia/2024/12/14/congreso-aprobo-ampliar-la-reduccion-del-igv-para-hoteles-y-restaurantes-hasta-el-2027-559182
- Verifac, detracciones, retenciones y percepciones: https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/
- La Cámara, D.S. 104-2026-EF: https://lacamara.pe/?p=95985
- Infobae, D. Leg. 1714: https://www.infobae.com/peru/2026/02/04/atencion-importadores-sunat-retendra-10-adicional-de-igv-en-los-productos-que-pasan-por-aduanas-en-que-casos/
- Infobae, D. Leg. 1713: https://www.infobae.com/peru/2026/02/04/sunat-embargara-fondos-de-cuentas-de-detracciones-a-personas-naturales-y-empresas-con-deudas-tributarias-exigibles/
- Legalcor, D. Leg. 1716: https://legalcor.pe/noticias/decreto-legislativo-n-o-1716-actualiza-la-ley-penal-tributaria-y-se-incorpora-un-nuevo-delito-ligado-a-detracciones-spot/
- Noticiero Contable, pago masivo de detracciones: https://noticierocontable.com/sunat-pago-masivo-de-detracciones
- Buk, tasas AFP: https://www.buk.pe/blog/tasas-afp
- Buk, Ley de AFP: https://www.buk.pe/blog/ley-de-afp
- PerúContable, cambios laborales 2026: https://www.perucontable.com/laboral/los-10-cambios-laborales-2026-principales-modificaciones-que-empleadores-y-trabajadores-deben-conocer/
- PerúGestiona, 5ta categoría: https://perugestiona.pe/tramites-sunat/renta-quinta-categoria-calculo/
- EY, CTS 2026: https://www.ey.com/es_pe/newsroom/2026/04/deposito-retiro-cts-2026
- La Cámara, destrucción de existencias: https://lacamara.pe/destruccion-de-existencias-como-pueden-las-empresas-deducir-los-gastos-ante-sunat/?print=pdf
- PeruContable, tasas de depreciación: https://www.perucontable.com/tributaria/cuales-son-las-tasas-de-depreciacion-aceptadas-por-la-sunat-guia-esencial/
- Decolecta: https://decolecta.com
- Softland, proveedores ERP Perú: https://softland.com/pe/proveedores-erp-peru/
