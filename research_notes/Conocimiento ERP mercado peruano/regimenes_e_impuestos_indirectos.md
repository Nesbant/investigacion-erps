# Regímenes tributarios peruanos e impuestos indirectos relevantes para el diseño de un ERP (vigencia a diciembre de 2026)

> Fecha de corte de la investigación: 04-dic-2026. Niveles de evidencia: **A** = norma o portal oficial (SUNAT, MEF, El Peruano, Congreso); **B** = documentación de un ERP adoptado; **C** = repositorio maduro; **E** = fuente secundaria (blog, prensa, estudio contable).
> Limitaciones: emprender.sunat.gob.pe respondió HTTP 403 a la descarga automática, y los PDF oficiales (texto consolidado de la Ley 31556, comunicado aduanero de percepciones) no se pudieron extraer como texto en el entorno. Varias cifras de base (tasas RMT, libros por tramo) solo se pudieron contrastar con fuentes **E**. Se marca "conocimiento previo, no reverificado" cuando un dato viene del conocimiento del investigador y no de una fuente leída en esta sesión.
> Contexto ya conocido, que no se repite aquí: UIT 2026 = S/ 5 500 (DS 301-2025-EF), retención del IGV al 3 %, base del SPOT en la RS 183-2004/SUNAT.

## 1. Regímenes NRUS, RER, RMT y Régimen General: umbrales, tasas, pagos a cuenta y comprobantes (2026)

### Takeaway
Siguen vigentes los cuatro regímenes. No se encontró ninguna norma de 2025-2026 que cambie sus tasas ni sus umbrales. Para el ERP, el régimen decide el cálculo del pago a cuenta, la declaración anual y los comprobantes que se pueden emitir: el NRUS solo emite boletas o tickets y no factura.

### Cited Findings
- **NRUS (E):** tiene dos categorías. Categoría 1: ingresos y compras de hasta S/ 5 000 al mes, cuota de S/ 20. Categoría 2: de S/ 5 001 a S/ 8 000, cuota de S/ 50. Solo emite "boletas de venta o tickets de máquina registradora" y no puede emitir facturas. No lleva libros, no paga el IGV por separado y no presenta DJ anual. La página no cita norma. — [Contabuz Pro, 2026](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **Inconsistencia en una fuente E sobre el NRUS:** BBVA describe el NRUS como cuota fija, pero en otro pasaje le atribuye un pago a cuenta de 1,5 %. Ese 1,5 % corresponde al RER, así que conviene descartarlo. — [BBVA Perú](https://www.bbva.com/es/pe/empresas/regimenes-tributarios-sunat-cual-elegir-obligaciones-y-beneficios-de-cada-uno/)
- **RER (E):** límite de ingresos netos o compras anuales "no mayores a S/ 525,000". Paga el 1,5 % de los ingresos netos mensuales como pago definitivo (PDT/Formulario 621), sin regularización anual. IGV del 18 %. Lleva solo el Registro de Compras y el Registro de Ventas, por PLE o SIRE. Emite facturas y boletas. Excluye construcción, transporte internacional de carga, espectáculos, casinos, cambio de moneda, entre otros. — [Contabuz Pro, 2026](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **RMT (E, con norma A citada):** creado por el D. Leg. 1269 (2016). Límite de 1 700 UIT, que en 2026 equivale a S/ 9 350 000. Impuesto a la renta anual: 10 % hasta 15 UIT (S/ 82 500) y 29,5 % sobre el exceso. Pagos a cuenta: 1 % de los ingresos netos mensuales mientras los ingresos acumulados no superen 300 UIT; después, 1,5 % o coeficiente, el que sea mayor. DJ anual en el Formulario Virtual 710. — [Contabuz Pro, 2026](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **Régimen General (E):** 29,5 % sobre la renta neta. Pagos a cuenta del 1,5 % o por coeficiente, el que resulte mayor. DJ anual en el FV 710. Sin límite de ingresos. Contabilidad completa con el PCGE 2020. La fuente agrega que aplican NIIF para PYMES entre 150 y 2 300 UIT y NIIF completas por encima de 2 300 UIT; ese corte depende de la regulación del Consejo Normativo de Contabilidad y no se verificó. — [Contabuz Pro, 2026](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **Recaudación 2026 (A):** SUNAT informó en febrero de 2026 un alza del 21,2 % en los pagos a cuenta de tercera categoría del RG y del RMT, y del 3,9 % en el RER. Es una cifra de recaudación, no una tasa, pero confirma que los tres regímenes siguen operando en 2026. — [SUNAT, Nota de Prensa 008-2026](https://www.sunat.gob.pe/salaprensa/2026/febrero/NotaPrensaN0082026.docx)
- **Inconsistencias señaladas por la propia fuente E:** sobre el paso del RMT al RG, dice en un lugar que es "en cualquier mes" y en otro que es "a partir del mes siguiente". En la tabla de libros del RMT, el corte de la contabilidad completa no coincide con el texto. — [Contabuz Pro, 2026](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)

### Inferences
- Para el modelo de datos del ERP, conviene que el régimen sea un atributo con vigencia por periodo, porque el contribuyente puede cambiar de régimen durante el año, del NRUS o el RER al RMT o al RG. Del régimen dependen:
  - la fórmula del pago a cuenta: cuota fija (NRUS), 1,5 % definitivo (RER), 1 % hasta 300 UIT acumuladas (RMT) o el mayor entre 1,5 % y coeficiente (RMT por encima de 300 UIT y RG);
  - si hay DJ anual;
  - los tipos de comprobante habilitados: el NRUS no puede emitir facturas.
- Los umbrales en UIT deben parametrizarse por año fiscal. En 2026, con la UIT de S/ 5 500: 15 UIT = S/ 82 500, 300 UIT = S/ 1 650 000 y 1 700 UIT = S/ 9 350 000.
- El tope del RER está fijado en soles (S/ 525 000), no en UIT, así que no debe derivarse de la UIT.
- **Conocimiento previo, no reverificado:**
  - Base legal del NRUS: D. Leg. 937. Base legal del RER: Capítulo XV de la Ley del Impuesto a la Renta. RMT: D. Leg. 1269. Pagos a cuenta del RG: art. 85 de la LIR.
  - Desde 2017 el NRUS tiene un tope anual de S/ 96 000.
  - En el RG y el RMT, el coeficiente se calcula como el impuesto calculado del año anterior dividido entre los ingresos netos de ese año. Puede suspenderse o modificarse en las condiciones del art. 85 de la LIR.

### Gaps
- No se pudo leer el texto oficial de SUNAT (emprender.sunat.gob.pe devolvió 403) para confirmar con evidencia A las tasas del RMT y el RER ni las categorías del NRUS en 2026.
- No se encontró norma de 2025-2026 que modifique las tasas del IR de estos regímenes. La ausencia de resultados no prueba que no exista.

## 2. Libros y registros contables obligatorios por régimen y tramo; PLE y SIRE

### Takeaway
La escala práctica para el RMT y el RG es esta: hasta 300 UIT, Registro de Ventas, Registro de Compras y Libro Diario de Formato Simplificado; de más de 300 hasta 500 UIT se suman el Mayor y otros libros; de 500 a 1 700 UIT se agrega Inventarios y Balances; por encima de 1 700 UIT, contabilidad completa. El RER lleva solo los registros de Compras y de Ventas, y el NRUS no lleva libros. Los registros de Ventas y Compras se llevan en el SIRE (RVIE/RCE) y el resto de libros electrónicos en el PLE. Los tramos solo se confirmaron con fuentes E.

### Cited Findings
- **RMT (E):** hasta 300 UIT, Registro de Ventas, Registro de Compras y Libro Diario de Formato Simplificado. De 300 a 500 UIT se agrega el Libro Mayor. De 500 a 1 700 UIT se agrega el Libro de Inventarios y Balances. El RG sigue la misma escala, y por encima de 1 700 UIT exige contabilidad completa, que incluye el Libro Caja y Bancos. — [GCF Contadores, 2025](https://gcfcontadores.com/libros-contables-obligatorios-2025-guia-esencial-segun-tu-regimen-y-nivel-de-ingresos/); [PeruContable](https://www.perucontable.com/contabilidad/libros-contables-obligatorios-de-acuerdo-al-regimen-tributario/); [Acepta, 2026](https://acepta.com/pe/blog/quienes-estan-obligados-a-llevar-libros-electronicos/)
- **RER (E):** solo el Registro de Ventas e Ingresos y el Registro de Compras. — [Mi Abogada en Casa, 2025](https://www.miabogadaencasa.com/2025/07/que-libros-contables-lleva-cada-regimen.html); [Contabuz Pro](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **Contradicción interna en una fuente E:** Contabuz Pro sitúa la contabilidad completa del RMT "sobre 500 UIT" y en otra tabla pone Caja y Bancos en el tramo de 300 a 500 UIT. Esto contradice la escala de 1 700 UIT de las otras fuentes. — [Contabuz Pro](https://contabuzpro.com/blog/regimenes-tributarios-peru-2026)
- **PLE frente a SIRE (E):** en 2026 conviven. El SIRE cubre los registros de ventas y compras (RVIE y RCE). Diario, Mayor, Caja, Inventarios, Activos Fijos y los demás libros siguen en el PLE. Según la fuente, en 2026 "prácticamente todos" los contribuyentes del RG, el RMT y el RER están obligados al SIRE. Hay fuentes que no coinciden en el cronograma: una dice que los contribuyentes de hasta 2 300 UIT lo aplican desde enero de 2026 y otra menciona a los de más de 2 300 UIT y a los PRICOS en junio de 2026. — [PeruGestiona](https://perugestiona.pe/tramites-sunat/libros-contables-electronicos/); [Contabuz Pro, PLE 2026](https://contabuzpro.com/blog/libros-electronicos-ple-sunat-2026); [TrámitesPerú](https://tramitesperu.com/sunat/libros-electronicos/)

### Inferences
- **Conocimiento previo, no reverificado en esta sesión:**
  - La norma base de libros y registros vinculados a asuntos tributarios es la RS 234-2006/SUNAT y sus modificatorias.
  - La escala de contabilidad del art. 65 de la LIR (modificado por el D. Leg. 1269) es: hasta 300 UIT, Registro de Ventas, Registro de Compras y Diario Simplificado; de más de 300 a 500 UIT, Ventas, Compras, Diario, Mayor e Inventarios y Balances; de más de 500 a 1 700 UIT, lo mismo más Caja y Bancos, que corresponde a la contabilidad completa del art. 65; por encima de 1 700 UIT, contabilidad completa.
  - El Registro de Inventario Permanente Valorizado (kardex valorizado) es obligatorio cuando los ingresos superan 1 500 UIT. Por encima de 300 y hasta 1 500 UIT corresponde el Registro de Inventario Permanente en Unidades Físicas. Fuente: RS 234-2006/SUNAT, art. 12 y Anexo 1.
  - El Registro de Activos Fijos acompaña la contabilidad completa.
  - La obligación de llevar libros electrónicos en el PLE (RS 286-2009/SUNAT y RS 379-2013/SUNAT) se activó en su momento por un umbral de ingresos de 75 UIT y por la designación como PRICO. El SIRE fue creado por la RS 112-2021/SUNAT.
  - Estos umbrales deben reverificarse en sunat.gob.pe/legislacion antes de codificarlos.
- **Para el ERP:** la contabilidad debe poder generar los archivos TXT del PLE (Diario 5.1/5.2 simplificado, Mayor 6.1, Caja y Bancos 1.1/1.2, Inventarios y Balances 3.x, Kardex 12.1/13.1, Activos Fijos 7.1). Ventas y compras deben conciliarse con la propuesta del SIRE (RVIE/RCE), lo que implica descargar la propuesta, compararla con los comprobantes y aceptarla o reemplazarla.

### Gaps
- No se obtuvo texto oficial (A) de la RS 234-2006/SUNAT consolidada ni del cronograma vigente de afiliación al SIRE en 2026.
- No se verificó el umbral de 75 UIT para la obligación del PLE en 2026.
- No se verificó el umbral del kardex valorizado (1 500 UIT). Las fuentes E consultadas no lo mencionan.

## 3. IGV: tasa 2026, tasa diferenciada para MYPE de restaurantes y hoteles, operaciones, crédito fiscal, IVAP y cambios 2025-2026

### Takeaway
La tasa general sigue en 18 % (16 % de IGV más 2 % de IPM). Para las MYPE de restaurantes y hoteles rige una tasa especial que, según la orientación oficial de SUNAT, es de 10,5 % en 2026 y 15 % en 2027, con retorno al 18 % después. La prensa de 2024 describió esa misma ley como "8 % hasta 2026", así que el ERP necesita parametrizar la tasa por año y por contribuyente. El crédito fiscal se pierde si una operación de S/ 2 000 o US$ 500 o más no se paga con un medio de pago bancario.

### Cited Findings
- **Tabla oficial de la tasa especial (A, orientación SUNAT):**

  | Año | IGV | IPM | Incremento | Tasa aplicable |
  |---|---|---|---|---|
  | 2026 | 8 % | 2,5 % | 0,5 % | 10,50 % |
  | 2027 | 12 % | 3,0 % | 1,0 % | 15 % |

  Si el contribuyente pierde los requisitos, aplica el 18 %. — [SUNAT Orientación, nodo 1981](https://orientacion.sunat.gob.pe/node/1981); [SUNAT Orientación, reducción del IGV para restaurantes y hoteles](https://orientacion.sunat.gob.pe/reduccion-del-igv-para-restaurantes-hoteles-y-alojamiento-turisticos-1)
- **Requisitos (A):**
  - Ser micro o pequeña empresa afecta al IGV, persona natural o jurídica.
  - Tener como actividad principal restaurantes, hoteles o alojamientos turísticos.
  - Ventas anuales de hasta 1 700 UIT (TUO de la Ley MYPE), medidas sobre los 12 meses precedentes o desde el inicio de actividades.
  - Que los ingresos de esas actividades sean al menos el 70 % de los ingresos totales.
  - No tener vinculación económica con otras empresas o grupos (art. 4 del D.S. 008-2008-TR).
  - Si incumple los límites, aplica el 18 % desde el mes siguiente. Puede recuperar la tasa especial desde el primer día del mes siguiente a una verificación favorable.
  - Se declara en el Formulario Virtual 621.

  — [SUNAT Orientación, nodo 1981](https://orientacion.sunat.gob.pe/node/1981)
- **Base legal (A/E):** la tasa especial fue creada por la Ley 31556 (2022). SUNAT cita la Ley 32219 como la norma que "amplía la vigencia e incrementa la tasa excepcional del IGV". — [Emprender SUNAT](https://emprender.sunat.gob.pe/principales-impuestos/imp-general-las-ventas-igv/reduccion-igv-para-restaurantes-hoteles) (acceso 403; dato tomado del fragmento del buscador); [Ley 31556, texto consolidado, Congreso](https://leyes.congreso.gob.pe/Documentos/2021_2026/ADLP/Texto_Consolidado/31556-TXM.pdf)
- **Conflicto con la prensa (E):** en diciembre de 2024 la prensa reportó que las MYPE "continuarán pagando el 8 % del IGV hasta el 31 de diciembre del 2026" y que la tasa sería del 12 % en 2027, con retorno al 18 % desde 2028. — [La República, 14-dic-2024](https://larepublica.pe/economia/2024/12/14/congreso-aprobo-ampliar-la-reduccion-del-igv-para-hoteles-y-restaurantes-hasta-el-2027-559182); [Perú Retail](https://www.peru-retail.com/congreso-aprobo-ampliar-la-reduccion-del-igv-a-restaurantes-y-hoteles-hasta-cuando-se-aplicara/)
- **Con la tasa original (E):** el cliente pagaba 10 % (8 % de IGV y 2 % de IPM). — [LP Derecho](https://lpderecho.pe/aspectos-aplicacion-tasa-8-igv-mypes-actividades-restaurante-hotel-alojamiento-turistico/)
- **Prórroga más allá de 2026:** hay una nota del Congreso sobre la ampliación de la tasa del 8 % y un titular de julio de 2026 sobre la oposición del MEF, pero no se confirmó que se haya publicado una ley nueva en 2026. — [Congreso, nota](https://comunicaciones.congreso.gob.pe/noticias/amplian-tasa-del-8-del-igv-para-pequenas-empresas-del-rubro-de-restaurantes-y-hoteleria)
- **Bancarización y crédito fiscal (A):** el umbral es S/ 2 000 o US$ 500, vigente desde el 1-abr-2022 (antes S/ 3 500 o US$ 1 000). Si una operación por encima del umbral no se paga con un medio de pago, no da derecho a deducir el gasto o costo en el impuesto a la renta ni a usar el crédito fiscal del IGV. Una RS de SUNAT de 2026 repite el mismo monto. — [SUNAT Orientación, monto de la operación](https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion); [RS 000047-2026/SUNAT](https://www.sunat.gob.pe/legislacion/superin/2026/000047-2026.pdf); [PeruGestiona, bancarización 2026](https://perugestiona.pe/tramites-sunat/bancarizacion-peru/)
- **ITF (E):** 0,005 % en 2026, sin cambios. — [PeruGestiona, ITF 2026](https://perugestiona.pe/tramites-sunat/itf-peru/)
- **Costo fiscal (E/A):** SUNAT estimó en S/ 743 millones el costo fiscal de la tasa reducida en 2023. — fragmento del buscador sobre [MEF, Incumplimiento IGV 2025](https://www.mef.gob.pe/contenidos/tributos/doc/Incumplimiento_IGV_2025.pdf)

### Inferences
- **Lectura de la tabla de SUNAT:** el 10,5 % de 2026 equivale a 8 % + 2,5 %, o a 8,5 % + 2 %. La tabla parece rotular el incremento de 0,5 % sobre el IPM, pero también puede ser un error de rótulo. En cualquier caso, la tasa total que debe aplicarse en el comprobante en 2026 es 10,5 %, y en 2027 es 15 %.
- **Diseño:** la tasa debe resolverse por año, por contribuyente (flag MYPE restaurante/hotel con fecha de verificación) y por línea, no como una constante de 18 %. En el XML UBL el tributo sigue siendo IGV (código 1000), solo con otro porcentaje.
- **Conocimiento previo, no reverificado:**
  - **Tipos de afectación (Catálogo 07 de SUNAT):** 10 gravado, 20 exonerado, 30 inafecto, 40 exportación, 17 IVAP, más los códigos de transferencia gratuita.
  - **Base legal:** TUO de la Ley del IGV e ISC (D.S. 055-99-EF). Exoneraciones: Apéndices I y II. Exportación: art. 33.
  - **Requisitos sustanciales del crédito fiscal (art. 18 LIGV):** que la adquisición sea gasto o costo para el impuesto a la renta y que se destine a operaciones gravadas.
  - **Requisitos formales (art. 19 LIGV):** el IGV debe estar discriminado en el comprobante, el comprobante debe cumplir el Reglamento de Comprobantes de Pago, y la operación debe anotarse en el Registro de Compras. Tras la Ley 29215, el plazo para anotar es de 12 meses.
  - **Prorrata:** cuando hay operaciones gravadas y no gravadas a la vez, el crédito fiscal se calcula a prorrata (art. 6 del Reglamento).
  - **IVAP:** 4 % sobre la primera venta de arroz pilado (Ley 28211). Sustituye al IGV en esa operación.

### Gaps
- No se pudo leer el texto oficial de la Ley 32219 ni el texto consolidado de la Ley 31556, porque el PDF no fue extraíble. La composición exacta del 10,5 % de 2026 y la fecha de término quedan sin confirmar con texto de ley.
- No se confirmó si en 2026 se aprobó una nueva prórroga o un cambio del cronograma.
- No se encontraron cambios a la tasa general del IGV en 2025-2026. El 18 % se asume sin cambio porque ninguna fuente lo contradice.
- No se reverificaron el texto vigente de los arts. 18 y 19 de la LIGV ni el plazo de anotación en el Registro de Compras en relación con el SIRE.

## 4. ISC: sistemas de cálculo y productos típicos

### Takeaway
El ISC conserva los tres sistemas: al valor (Apéndice IV, literal A), específico, con montos fijos por unidad (literal B), y al valor según precio de venta al público (literal C), aplicados a combustibles, cigarrillos, licores y cervezas, bebidas azucaradas, vehículos, juegos y apuestas. En esta sesión no se encontró ningún decreto supremo de 2026 que cambie los montos o las tasas.

### Cited Findings
- **Apéndice IV (A):** la versión de SUNAT muestra montos fijos por litro para bebidas alcohólicas y etanol, con referencias a decretos de 2020-2021. — [SUNAT, Apéndice IV](https://www.sunat.gob.pe/legislacion/igv/ley/apendiceIV-d.pdf)
- **ISC en 2026 (A/E):** en 2026 SUNAT fijó los porcentajes de participación del ISC para la devolución a transportistas: enero 13,54 %, febrero 13,37 %, marzo 9,42 %. Esto es un beneficio de devolución, no una tasa de cálculo. — [El Peruano, 2026](https://elperuano.pe/noticia/293689-sunat-fija-porcentajes-del-isc-para-calcular-devoluciones-a-transportistas-del-primer-trimestre-2026)

### Inferences
- **Conocimiento previo, no reverificado:**
  - Los arts. 54 a 56 del TUO de la LIGV e ISC definen los tres sistemas:
    - **Al valor:** tasa sobre el valor de venta. Se usa, por ejemplo, en vehículos (Apéndice IV literal A) y en bebidas.
    - **Específico:** monto fijo por unidad de medida (litro, galón, cajetilla). Se usa en combustibles (Apéndice III), cigarrillos, cervezas y licores.
    - **Al valor según precio de venta al público:** tasa sobre el PVP sugerido, sin incluir IGV ni ISC. Se usa en cervezas y licores en determinados supuestos (Apéndice IV literal C).
  - Para algunos bienes, como cervezas y licores, el ISC es el mayor de los montos que resulten de aplicar los sistemas.
  - El ISC forma parte de la base imponible del IGV.
  - En el XML UBL se usa el código de tributo 2000 (ISC), con el sistema de cálculo indicado en el Catálogo 08 (01 al valor, 02 específico, 03 precio de venta al público).
- **Para el ERP:** el maestro de productos necesita campos para el sistema de ISC, la tasa o el monto fijo con su unidad, el PVP sugerido y un indicador del "mayor de". El cálculo debe ocurrir antes del IGV.

### Gaps
- No se obtuvieron los montos y tasas del ISC vigentes a diciembre de 2026, que suelen actualizarse por D.S. del MEF varias veces al año. Hay que consultar el Apéndice III y IV en sunat.gob.pe/legislacion/igv o los D.S. del MEF de 2026.

## 5. ICBPER: monto por bolsa en 2026 y tratamiento en el CPE

### Takeaway
El monto es de S/ 0,50 por bolsa desde 2023 "y años subsiguientes", por lo que se mantiene en 2026, según el cronograma de la Ley 30884 citado por el MEF. En el comprobante electrónico se usa el código de tributo 7152 (ICBPER).

### Cited Findings
- **Cronograma (A, MEF):** S/ 0,10 en 2019, S/ 0,20 en 2020, S/ 0,30 en 2021, S/ 0,40 en 2022 y "S/ 0,50 en el 2023 y años subsiguientes". — [MEF, Análisis del rendimiento de los tributos 2023](https://www.mef.gob.pe/contenidos/tributos/doc/Analisis_rendimiento_tributos_2023.pdf)
- **Base legal y CPE (A):**
  - La Ley 30884 creó el impuesto.
  - La RS 150-2019/SUNAT regula su administración y el comprobante electrónico.
  - El código de tributo es 7152 (ICBPER) en el catálogo del CPE, y el total del ICBPER se suma al total del comprobante.
  - El establecimiento cobra el impuesto al consumidor como agente de percepción y luego lo declara y paga a SUNAT.

  — [SUNAT, Anexos RS 150-2019](https://ww3.sunat.gob.pe/legislacion/superin/2019/anexos-150-2019.pdf); [La República, 2019](https://larepublica.pe/economia/2019/07/29/impuesto-por-bolsas-plasticas-se-incluiran-en-las-boletas-de-venta-y-facturas-electronicas)

### Inferences
- El ICBPER no forma parte de la base imponible del IGV. Se calcula como cantidad de bolsas × monto unitario del año de la operación y conviene parametrizarlo por año.
- **Conocimiento previo, no reverificado:** en UBL 2.1 se informa por línea con su propio TaxSubtotal (BaseUnitMeasure = cantidad de bolsas, PerUnitAmount = 0,50).

### Gaps
- No se encontró una fuente de 2026 que reconfirme expresamente los S/ 0,50. La conclusión se apoya en la frase "años subsiguientes" de la norma.
- No se identificaron cambios a la RS 150-2019 en 2025-2026.

## 6. Régimen de percepciones del IGV: venta interna, combustibles e importación

### Takeaway
Las tasas de venta interna se mantienen: 2 % general, 0,5 % cuando el cliente también es agente de percepción, y 1 % para combustibles. En importaciones rigen 10 %, 5 % y 3,5 %. En 2026 hubo tres cambios: el D. Leg. 1714 amplió los supuestos del 10 % en importación según el riesgo del importador; el D.S. 104-2026-EF fijó montos fijos mínimos para 54 subpartidas sensibles al fraude; y un D.S. 205-2026-EF habría actualizado la lista de sujetos exceptuados desde el 1-oct-2026.

### Cited Findings
- **Base legal y tasas internas (E, cita normas A):**
  - Ley 29173 y RS 058-2006/SUNAT.
  - Venta interna de bienes del Apéndice 1: 2 % (RS 058-2006, art. 5.1 b).
  - Cliente que también es agente de percepción, con comprobante que da crédito fiscal: 0,5 % (Ley 29173, art. 10).
  - Combustibles líquidos derivados del petróleo: 1 % (RS 128-2002/SUNAT).
  - Importación: 10 % general, cobrado en aduana.
  - No se percibe en operaciones sujetas a detracción, ni en ventas a consumidores finales, ni cuando el cliente es agente de retención o figura en la lista de exceptuados (art. 6 de la RS 058-2006).

  — [Verifac, 2026](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)
- **Comprobante de percepción electrónico (E, cita norma A):**
  - Base: RS 274-2015/SUNAT.
  - Si el cobro es posterior a la factura, el agente emite un comprobante de percepción aparte (tipo 40).
  - Si el cobro es anterior o simultáneo, la percepción se consigna en la factura con tipo de operación 2001 y cargo con código 51, 52 o 53, solo en ventas al contado. Copiar ese cargo a una venta a crédito provoca el rechazo 3330.
  - El cliente deduce lo percibido de su IGV y, si arrastra saldo durante tres periodos consecutivos, puede pedir devolución (art. 14 de la RS 058-2006).

  — [Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)
- **D. Leg. 1714 (A/E):** publicado el 04-feb-2026, vigente desde el 02-mar-2026. Modifica la Ley 29173 para añadir y precisar supuestos de la percepción del 10 % en importación, según el nivel de riesgo y el cumplimiento tributario y aduanero del importador. — [D. Leg. 1714, El Peruano (copia LP)](https://img.lpderecho.pe/wp-content/uploads/2026/02/Decreto-Legislativo-1714-LPDerecho.pdf); [Cámara de Comercio de Lima, Boletín tributario de febrero de 2026](https://www.camaralima.org.pe/wp-content/uploads/2026/06/BOLETIN-TRIBUTARIO-FEBRERO.pdf); [Vargas Pareja, febrero de 2026](https://vargaspareja.com/2026/02/19/boletin-tributario-y-aduanero-febrero-2026/)
- **Comunicado aduanero de SUNAT (A):** existe un comunicado del 03-mar-2026 titulado "Modificación del régimen de percepciones del IGV". Su texto no fue extraíble. — [SUNAT Aduanas, comunicado 03-mar-2026](https://www.sunat.gob.pe/operatividadaduanera/novedades/aduanas/comunicados/2026/marzo/co030326.pdf)
- **D.S. 104-2026-EF (E):**
  - Aprueba una lista de 54 subpartidas "sensibles al fraude": textiles, confecciones, calzado, bienes de consumo, productos metálicos, artículos del hogar y motores.
  - Fija montos fijos en soles por unidad de medida, según la tasa aplicable (3,5 %, 5 % o 10 %).
  - La percepción es el mayor entre la tasa por el valor de la operación y el monto fijo por las unidades declaradas.
  - El valor FOB referencial es la mediana del FOB unitario declarado el año calendario anterior.
  - Vigencia de hasta dos años. SUNAT publica la lista en su sede digital.
  - Base: art. 19 de la Ley 29173.

  — [La Cámara (CCL), 22-jun-2026](https://lacamara.pe/?p=95985)
- **D.S. 205-2026-EF (E):** publicado el 30-sep-2026. Aprueba la lista de entidades exceptuadas de la percepción desde el 01-oct-2026 y reemplaza al D.S. 133-2025-EF. La lista se renueva cada trimestre. Solo lo reporta un blog y no se verificó contra El Peruano. — [Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)
- **Delegación de facultades (E):** según El Peruano, la delegación tributaria incluía actualizar el régimen de percepciones del IGV para cerrar vacíos frente a la subvaluación en importaciones. — [El Peruano](https://elperuano.pe/noticia/284453-fortaleceran-capacidad-del-estado-para-financiar-inversion-publica)

### Inferences
- **Venta interna:** el ERP necesita un flag de agente de percepción (emisor) y validar al cliente contra los padrones de agentes de retención, de agentes de percepción y de exceptuados. Este último cambia cada trimestre por D.S., así que conviene cargarlo con vigencia.
- También necesita una lista de productos del Apéndice 1 de la Ley 29173 y un flag de combustible para la tasa del 1 %.
- La percepción no forma parte del precio. Es un cargo adicional que el cliente puede usar como crédito contra su IGV, así que el ERP de compras debe registrarla en una cuenta de "IGV percepciones por aplicar" e imputarla en la declaración (F621).
- **Importación:** la percepción viene liquidada en la DAM. El ERP solo necesita registrarla y aplicarla, pero para estimar costos debe soportar las tasas de 3,5 %, 5 % y 10 % y el "mayor de" frente al monto fijo.

### Gaps
- No se leyó el texto oficial del D. Leg. 1714, del D.S. 104-2026-EF ni del D.S. 205-2026-EF. No se conocen los montos fijos concretos ni los nuevos supuestos exactos del 10 %.
- **Conocimiento previo, no reverificado:** criterios de las tasas de importación. 10 % cuando el importador no tiene RUC activo, es de "primera importación" o importa bienes usados; 5 % para importadores con incumplimientos o bienes sensibles; 3,5 % como tasa general. Esto debe confirmarse con el D. Leg. 1714.

## 7. Bancarización (Ley 28194): umbral vigente y efectos

### Takeaway
El umbral es de S/ 2 000 o US$ 500 desde el 01-abr-2022 y no cambió en 2026. Si una operación de ese monto o mayor no se paga con un medio de pago, se pierden el gasto o costo para el impuesto a la renta, el crédito fiscal y otros efectos tributarios.

### Cited Findings
- SUNAT indica que el monto a partir del cual debe usarse un medio de pago es "S/ 2,000.00 nuevos soles o US$ 500.00 dólares americanos". Hasta el 31-mar-2022 el umbral era S/ 3 500 o US$ 1 000. — [SUNAT Orientación](https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion)
- La RS 000047-2026/SUNAT, de marzo de 2026, repite que el monto a partir del cual deben usarse medios de pago es "dos mil soles (S/ 2 000) o quinientos dólares americanos (US$ 500)". — [RS 000047-2026/SUNAT](https://www.sunat.gob.pe/legislacion/superin/2026/000047-2026.pdf)
- Si no se usa un medio de pago, no se puede deducir el gasto o costo en el impuesto a la renta ni usar el crédito fiscal del IGV. — [SUNAT Orientación](https://orientacion.sunat.gob.pe/3422-04-monto-de-la-operacion); [PeruGestiona](https://perugestiona.pe/tramites-sunat/bancarizacion-peru/)
- Texto de la Ley 28194 (TUO, D.S. 150-2007-EF). — [SUNAT, TUO de la Ley 28194](https://www.sunat.gob.pe/legislacion/itf/ds150_07.pdf); [vLex](https://vlex.com.pe/vid/ley-n-28194-lucha-938406904)

### Inferences
- **Diseño:** en Cuentas por Pagar, el pago de un comprobante cuyo importe total supera el umbral debe registrar el medio de pago (catálogo de la tabla 1 de SUNAT: depósito, transferencia, cheque, etc.) y el número de operación. Conviene una alerta cuando se paga en efectivo un comprobante de S/ 2 000 o más, porque eso afecta el crédito fiscal.
- **Conocimiento previo, no reverificado:** el umbral se evalúa sobre el importe total de la operación, no sobre cada cuota pagada.

### Gaps
- No se verificó si existe algún proyecto en 2026 para modificar el umbral. No se encontró ninguno.

## 8. Reforma de detracciones, retenciones y percepciones anunciada en 2026

### Takeaway
El 11-sep-2026 SUNAT anunció, ante la Comisión Bicameral de Presupuesto, que actualizará las tasas de detracciones y retenciones, incluirá más servicios y designará nuevos agentes, sin dar cifras ni normas. No se encontró ninguna norma publicada entre septiembre y el 04-dic-2026 que implemente ese anuncio. Lo que sí se publicó en 2026 son los D. Leg. 1713, 1714 y 1716 (febrero), las RS 024 y 047-2026/SUNAT y los D.S. 104 y 205-2026-EF.

### Cited Findings
- **Anuncio del 11-sep-2026 (A, diario oficial):** el jefe de SUNAT, César Luna Victoria, ante la Comisión Bicameral de Presupuesto, anunció que se mejorarán los sistemas de detracciones y retenciones actualizando las tasas, incorporando servicios y designando nuevos agentes, de modo que los contribuyentes paguen por adelantado porcentajes de sus operaciones. No dio número de norma, tasas ni fechas, y no mencionó las percepciones. — [El Peruano, 11-sep-2026](https://elperuano.pe/noticia/304544-sunat-anuncia-cambios-en-detracciones-y-retenciones-para-fortalecer-el-pago-de-impuestos)
- **D. Leg. 1713 (A/E):** publicado el 04-feb-2026. Modifica el D. Leg. 940 (SPOT) e incorpora en el art. 9.3 el inciso g), que permite a SUNAT ingresar como recaudación los fondos de la cuenta de detracciones cuando el titular tiene "deuda tributaria exigible". Una fuente lo da vigente desde el 02-mar-2026; Verifac calcula el 01-mar-2026 sin confirmarlo. — [Infobae, 04-feb-2026](https://www.infobae.com/peru/2026/02/04/sunat-embargara-fondos-de-cuentas-de-detracciones-a-personas-naturales-y-empresas-con-deudas-tributarias-exigibles/); [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/peru/a-quienes-aplicara-la-nueva-causal-de-recaudacion-de-sunat-sobre-cuentas-de-detracciones/); [Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)
- **D. Leg. 1716 (E):** publicado el 04-feb-2026. Modifica la Ley Penal Tributaria e incorpora un delito, con pena de 5 a 8 años, por falsificar o usar constancias de depósito de detracciones falsas o adulteradas. — [Grupo Visualcont](https://grupovisualcont.com/noticias/decreto-legislativo-n-1716-04022026-para-la-persona-que-presente-depositos-falsos-y-o-adulterados-de-detracciones-antes-sunat-sancion-de-5-anos-de-carcel/); [Legalcor](https://legalcor.pe/noticias/decreto-legislativo-n-o-1716-actualiza-la-ley-penal-tributaria-y-se-incorpora-un-nuevo-delito-ligado-a-detracciones-spot/); [Infobae](https://www.infobae.com/peru/2026/02/04/la-manipulacion-de-detracciones-para-validar-facturas-falsas-sera-castigada-con-hasta-8-anos-de-carcel/)
- **Retenciones (A/E):**
  - La RS 000024-2026/SUNAT regula la emisión de liquidaciones de compra y modifica el formulario Declara Fácil 617.
  - La RS 000047-2026/SUNAT (26-mar-2026) deroga el art. 5 de la RS 087-99/SUNAT y modifica el 617.
  - Según los avisos de SUNAT, desde el 01-may-2026 el Declara Fácil 617 es el único medio para declarar las retenciones. El fragmento no precisa si se refiere a las retenciones del IGV o a otras retenciones.
  - No se identificaron cambios a la tasa de retención del IGV (3 %).

  — [RS 000024-2026/SUNAT](https://www.sunat.gob.pe/legislacion/superin/2026/000024-2026.pdf); [RS 000047-2026/SUNAT](https://www.sunat.gob.pe/legislacion/superin/2026/000047-2026.pdf); [Verifac](https://verifac.pe/blog/detracciones-retenciones-percepciones-igv-comprobante/)
- **Percepciones:** D. Leg. 1714, D.S. 104-2026-EF y D.S. 205-2026-EF (ver la sección 6).

### Inferences
- Lo más probable es que la reforma anunciada en septiembre de 2026 llegue por resoluciones de superintendencia (cambios a los anexos de la RS 183-2004/SUNAT o designación de agentes de retención) y no por ley, porque las tasas y el ámbito del SPOT y de las retenciones se fijan por RS. Por eso el ERP debe tratar las tasas de detracción (por código de bien o servicio del Catálogo 54) y los padrones de agentes como tablas con vigencia, actualizables sin desplegar código.
- **Efecto del D. Leg. 1713:** el saldo de la cuenta de detracciones del Banco de la Nación ya no es "libre" para el contribuyente que tiene deuda exigible. Si el ERP modela la tesorería de detracciones, debe contemplar ingresos como recaudación por esa causal.

### Gaps
- No se encontró ninguna RS ni D.S. publicada entre el 11-sep-2026 y el 04-dic-2026 que concrete la reforma anunciada, ni para detracciones ni para retenciones. Puede existir y no estar indexada. Hay que revisar directamente sunat.gob.pe/legislacion/superin/2026/ (correlativos posteriores a 000047-2026) y busquedas.elperuano.pe.
- No se encontró el texto de la ley de delegación de facultades de 2026 que mencionan El Peruano y el Congreso.
