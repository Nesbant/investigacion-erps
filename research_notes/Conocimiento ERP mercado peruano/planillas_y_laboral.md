# Planillas y obligaciones laborales en Perú para un motor de planillas de ERP (vigencia a diciembre de 2026)

Niveles de evidencia: **A** = norma oficial o portal del Estado (elperuano.pe, gob.pe, sunat.gob.pe, sbs.gob.pe); **B** = documentación de un ERP adoptado; **C** = repositorio maduro; **E** = fuente secundaria (prensa, blogs de Buk/Talana/consultoras).
Marca **[PREVIO-NV]** = viene de mi conocimiento previo y **no se verificó en esta sesión**. Hay que confirmarlo con la norma antes de programarlo.
Fecha de corte: 4 de diciembre de 2026. Hice unas 16 consultas. Varios PDF oficiales de SUNAT no se pudieron leer (eran escaneos o PDF comprimidos y no había herramienta para extraer el texto), así que las estructuras de archivo campo por campo quedan como brecha.

## 1. Planilla Electrónica: T-Registro y PLAME (PDT 601)

### Takeaway
La versión vigente del PDT PLAME (Formulario Virtual 0601) es la **4.7**, aprobada por la RS 000213-2026/SUNAT. Es obligatoria desde el 30-10-2026 para los periodos desde octubre de 2026 y también sirve para rectificar los periodos de noviembre de 2011 a septiembre de 2026. Se aprobó por el cambio de la RMV. La PLAME se elabora siempre a partir del T-Registro. No obtuve el layout campo por campo de los archivos de importación.

### Cited Findings
- La PLAME es la "Planilla Mensual de Pagos, segundo componente de la Planilla Electrónica". Declara los ingresos de las personas registradas en el T-Registro y de los prestadores de servicios con rentas de 4ta categoría, además de descuentos, días y horas trabajadas, y los tributos y conceptos no tributarios que administra o recauda SUNAT. **(A)** — [SUNAT Orientación: Concepto PDT-PLAME](https://orientacion.sunat.gob.pe/pdt-plame)
- "La PLAME se elabora obligatoriamente a partir de la información consignada en el T-REGISTRO". Se descarga el programa de sunat.gob.pe y se presenta por SUNAT Operaciones en Línea (SOL). **(A)** — [SUNAT Orientación](https://orientacion.sunat.gob.pe/pdt-plame)
- La versión 4.7 se aprobó por RS 000213-2026/SUNAT. Está disponible y es obligatoria desde el 30-10-2026 para los periodos desde octubre de 2026. También se usa para declarar o rectificar los periodos de noviembre de 2011 a septiembre de 2026. El motivo fue la nueva RMV. **(A)** — [SUNAT Orientación](https://orientacion.sunat.gob.pe/pdt-plame); [RS 000213-2026/SUNAT (PDF)](https://www.sunat.gob.pe/legislacion/superin/2026/000213-2026.pdf); [Gestión](https://gestion.pe/economia/sunat-cambia-sistema-para-reportar-planillas-tras-aumento-del-sueldo-minimo-en-peru-noticia/) (E)
- Historial de versiones: la v4.5 era obligatoria desde el 01-10-2025. La v4.6 rigió desde el periodo enero de 2026. La tabla de descargas de SUNAT aún mostraba la 4.6.0 "a partir del 01.02.2026", así que no está actualizada. **(A, con inconsistencias en el portal)** — [SUNAT descargas PDT](https://www.sunat.gob.pe/pdt/pdtdown/independientes/independientes.htm); [El Peruano: nueva versión PLAME](https://busquedas.elperuano.pe/api/visor_html/2482543-1)
- La documentación de PLAME tiene un "Anexo 3: La estructura de los archivos de importación" con ejemplos. Existe un archivo de texto con extensión **.toc** para importar los indicadores de "otras condiciones" del trabajador. La referencia es un anexo de 2013. **(A, antiguo)** — [SUNAT anexo 235-2013](https://www.sunat.gob.pe/legislacion/superin/2013/anexo-235-2013.pdf); [SUNAT Orientación node/1444](https://orientacion.sunat.gob.pe/node/1444)
- Herramientas de terceros generan los archivos planos .REM, .JOR, .EST, .SNL y AFPnet desde Excel, lo que confirma que esos formatos están vigentes en 2026. **(E)** — [Noticiero Contable: macro PDT PLAME](https://noticierocontable.com/documentos/macro-excel-pdt-plame/)
- Con la reforma previsional, el empleador debe declarar con exactitud en PLAME y T-Registro los datos del trabajador, la remuneración, el régimen pensionario y los descuentos. Las inconsistencias generan sanciones. **(E)** — [Buk: Ley de AFP](https://www.buk.pe/blog/ley-de-afp)

### Inferences
- El motor debe versionar las tablas paramétricas y la estructura de exportación por versión del PDT (4.5, 4.6, 4.7). SUNAT cambia la versión con cada cambio de RMV o de norma, a veces dos veces al año.
- Las rectificaciones de periodos antiguos se hacen con la versión vigente. El motor debe poder regenerar archivos de periodos pasados con el layout actual.

### Gaps
- **Layout de los archivos de importación (.rem, .jor, .snl, .toc, .for, .ps4, .4ta, .est, .tas, .pen) no verificado.** [PREVIO-NV]: el nombre sigue el patrón `0601AAAAMMRUC.ext`; los campos se separan con `|`; .rem = tipo doc + nro doc + código de concepto (Tabla 22) + monto devengado + monto pagado; .jor = horas ordinarias y extraordinarias; .snl = días subsidiados o no laborados por tipo (Tabla 21); .4ta = comprobantes de 4ta categoría. Hay que obtener el Anexo 3 vigente de la v4.7 en orientacion.sunat.gob.pe.
- Tablas paramétricas del T-Registro y la PLAME (Tabla 22 de conceptos remunerativos y su afectación a EsSalud/ONP/5ta, Tabla 21 de suspensiones, tipos de trabajador, regímenes pensionarios, etc.): no se obtuvieron. [PREVIO-NV]: se publican como Excel en la sección Planilla Electrónica de SUNAT.
- Plazos de presentación: [PREVIO-NV] la PLAME sigue el cronograma mensual de obligaciones tributarias según el último dígito del RUC (mes siguiente). El T-Registro registra altas hasta el día de inicio de labores y bajas o modificaciones dentro de los 5 días hábiles. No se verificó el cronograma 2026.

## 2. Aportes y retenciones (EsSalud, ONP, AFP, 5ta, 4ta, SCTR, Vida Ley, EPS)

### Takeaway
Hay dos tasas vigentes verificadas. La **prima de seguro AFP es 1.37%**, la misma en las cuatro AFP. Las **comisiones sobre flujo** son Habitat 1.47%, Integra 1.55%, Prima 1.60% y Profuturo 1.69%. La remuneración máxima asegurable (RMA) del 4T 2026 es S/ 12,732.70, según una fuente secundaria. El aporte mínimo a EsSalud sube a **S/ 110.70** desde octubre de 2026 (9% de la RMV de S/ 1,230). ONP sigue en 13% y el aporte AFP en 10%. La escala de 5ta categoría y la deducción de 7 UIT se mantienen. La UIT 2026 es S/ 5,500.

### Cited Findings
- UIT 2026 = **S/ 5,500**, fijada por DS 301-2025-EF y vigente desde el 01-01-2026 (la UIT 2025 era S/ 5,350). **(A)** — [El Peruano DS 301-2025-EF](https://busquedas.elperuano.pe/api/visor_html/2469116-1); [El Peruano noticia](https://elperuano.pe/noticia/286277-ya-rige-la-uit-2026-en-s-5-500-revisa-como-impacta-en-tus-impuestos-y-obligaciones-tributarias)
- Aporte mínimo a EsSalud desde octubre de 2026: **S/ 110.70** (9% × 1,230). **(A, diario oficial)** — [El Peruano 01-10-2026](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales)
- El aporte del empleador a EsSalud (9%) no cambia con la reforma previsional. **(E)** — [Dajhorsa](https://www.dajhorsaperu.com/blog/reforma-pensiones-ley-32123-2026/)
- ONP 13%. AFP = 10% de aporte obligatorio + comisión + prima de seguro. La Ley 32123 no modificó estas tasas. **(E)** — [Buk: Ley de AFP](https://www.buk.pe/blog/ley-de-afp); [TopTrabajos](https://www.toptrabajos.com/pe/blog/pension-y-seguro-social/)
- Tasas AFP del devengue de octubre de 2026, que Buk atribuye a la SBS:

  | AFP | Comisión flujo | Comisión anual sobre saldo | Prima seguro | Total descuento (flujo) |
  |---|---|---|---|---|
  | Habitat | 1.47% | 1.25% | 1.37% | 12.84% |
  | Integra | 1.55% | 0.78% | 1.37% | 12.92% |
  | Prima | 1.60% | 1.25% | 1.37% | 12.97% |
  | Profuturo | 1.69% | 0.68% | 1.37% | 13.06% |

  **(E, atribuido a la SBS; la página de la SBS no se pudo abrir por demasiadas redirecciones)** — [Buk: tasas AFP](https://www.buk.pe/blog/tasas-afp); [SBS comisiones y primas](https://www.sbs.gob.pe/app/spp/empleadores/comisiones_spp/Paginas/comision_prima.aspx)
- Una fuente atribuye la prima de 1.37% a la licitación SBS 2025-2026. Otra dice que bajó de 1.84% a 1.37% desde enero de 2026 por la Ley 32123 y el DS 189-2025-EF. Las fuentes no coinciden en la causa. **(E, causa contradictoria)** — [Modelo.pe](https://modelo.pe/blog/afp-porcentaje-de-descuento-2026-peru/); [resumen de búsqueda sobre Buk/Dajhorsa](https://www.buk.pe/blog/cronograma-afp)
- Buk dice que el componente de flujo de la comisión mixta es 0% desde febrero de 2023, pero su tabla lista comisiones sobre flujo para cada AFP. Lo más probable es que la tabla de flujo sea para los afiliados en esquema "flujo" y que los afiliados en esquema mixto paguen 0% sobre flujo más la comisión anual sobre saldo. **(E, por verificar)** — [Buk: tasas AFP](https://www.buk.pe/blog/tasas-afp)
- RMA 2026 por trimestre: ene–mar S/ 12,209.11; abr–jun S/ 12,598.91; jul–sep S/ 12,672.65; oct–dic S/ 12,732.70. La prima de seguro se calcula hasta la RMA. **(E)**. El extracto de la SBS en el buscador muestra S/ 12,672.65 sin indicar el periodo. — [Buk](https://www.buk.pe/blog/tasas-afp); [SBS](https://www.sbs.gob.pe/app/spp/empleadores/comisiones_spp/Paginas/comision_prima.aspx)
- 5ta categoría: la base es la renta bruta anual proyectada menos **7 UIT** (7 × 5,500 = S/ 38,500 en 2026). Se aplica una escala progresiva de 8% a 30%; el primer tramo de 5 UIT (S/ 27,500) va al 8% y el siguiente al 14%. La retención mensual se obtiene proyectando el ingreso anual, calculando el impuesto anual y dividiéndolo. En diciembre se regulariza: impuesto anual menos las retenciones de enero a noviembre. En los meses con gratificaciones, utilidades o bonificaciones extraordinarias se calcula una retención adicional. **(E)** — [PerúGestiona](https://perugestiona.pe/tramites-sunat/renta-quinta-categoria-calculo/); [Talana](https://web.talana.com/es-pe/blog/gestion-de-la-retencion-de-quinta-categoria-en-peru)
- Algunos blogs usan por error la UIT de S/ 5,350 para 2026. **(E, error de la fuente)** — [PerúGestiona](https://perugestiona.pe/tramites-sunat/impuesto-renta-quinta-categoria/)

### Inferences
- Las tasas AFP deben ser una tabla parametrizable por AFP × periodo de devengue × tipo de comisión (flujo / mixta), con la RMA por trimestre. La SBS publica los valores por devengue.
- EsSalud = max(9% × remuneración afecta, 9% × RMV vigente en el periodo) para jornada completa. La RMV cambió a mitad de año (octubre), así que el mínimo debe resolverse por periodo.

### Gaps
- No pude leer la página oficial de la SBS (demasiadas redirecciones). Hay que confirmar las tasas del devengue de diciembre de 2026 en sbs.gob.pe.
- [PREVIO-NV] Escala completa de 5ta, artículo 53 de la LIR: hasta 5 UIT 8%; más de 5 hasta 20 UIT 14%; más de 20 hasta 35 UIT 17%; más de 35 hasta 45 UIT 20%; más de 45 UIT 30%. Deducción adicional de hasta 3 UIT por gastos (arrendamiento, honorarios, EsSalud de trabajadores del hogar, hoteles y restaurantes, etc.), que el empleador considera en la retención según el artículo 40 del Reglamento de la LIR. Divisores de la retención mensual del artículo 40: ene–mar /12; abr /9; may–jul /8; ago /5; sep–nov /4; dic regularización. No verificado en esta sesión.
- [PREVIO-NV] 4ta categoría: retención de 8% en recibos de más de S/ 1,500. Suspensión de retenciones y pagos a cuenta (Formulario 1609) si los ingresos proyectados no superan el tope anual (hasta 2025 era S/ 46,813). No encontré el tope 2026.
- [PREVIO-NV] SCTR (Ley 26790, DS 003-98-SA): obligatorio para actividades de riesgo (Anexo 5), con salud (EsSalud/EPS) y pensión (ONP/aseguradora). La tasa la fija el contrato. Vida Ley (DL 688, modificado por la Ley 29549): obligatorio desde el inicio de la relación laboral; la prima la paga el empleador. EPS: el aporte de 9% se reparte en 6.75% para EsSalud y 2.25% como crédito para la EPS. No verificado.

## 3. RMV 2026 y asignación familiar

### Takeaway
La RMV vigente es **S/ 1,230** desde el **1-10-2026** (DS 015-2026-TR, publicado el 28-09-2026); antes era S/ 1,130. Un segundo tramo de S/ 70, que la llevaría a S/ 1,300, deberá aprobarse con otro DS en el primer semestre de 2027. La asignación familiar (10% de la RMV) es **S/ 123**.

### Cited Findings
- RMV de S/ 1,130 a S/ 1,230 desde el 01-10-2026, por DS 015-2026-TR. El segundo tramo a S/ 1,300 requiere un nuevo DS en el primer semestre de 2027. **(A)** — [El Peruano 01-10-2026](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales); [DS 015-2026-TR (PDF vía LP)](https://img.lpderecho.pe/wp-content/uploads/2026/09/DS-015-2026-TR-LPDerecho.pdf)
- Conceptos derivados de la RMV: asignación familiar **S/ 123** (10% de la RMV); remuneración mínima nocturna **S/ 1,660.50** (RMV + 35%); minería S/ 1,537.50 (RMV + 25%); subvención de modalidades formativas S/ 1,230; régimen agrario: remuneración diaria **S/ 41** y BETA (30% de la RMV) **S/ 369**; aporte mínimo a EsSalud S/ 110.70; tope de prestaciones alimentarias por suministro indirecto S/ 2,460 (2 RMV). **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales)

### Inferences
- Todos estos montos derivados deben calcularse a partir de una tabla RMV versionada por fecha. No deben guardarse como constantes, porque habrá otro cambio en 2027.
- En 2026 la gratificación de diciembre y la CTS de noviembre usan una asignación familiar de S/ 123. La CTS de mayo usó S/ 113, como confirma El Peruano.

### Gaps
- Fecha exacta del segundo tramo: queda pendiente de un DS de 2027.

## 4. Beneficios: gratificaciones, CTS, vacaciones, utilidades, liquidación

### Takeaway
CTS: depósito antes del 15 de mayo y del 15 de noviembre; fórmula (remuneración computable + 1/6 de la gratificación) / 12 × meses + días/360. La **Ley 32322** permite disponer del 100% de la CTS hasta el **31-12-2026**; desde 2027 vuelve el régimen de intangibilidad parcial. No verifiqué en esta sesión las gratificaciones (Ley 27735 + 9% de la Ley 30334), los cambios a vacaciones (DL 713) ni los porcentajes de utilidades (DL 892).

### Cited Findings
- CTS: se deposita hasta el **15 de mayo** (semestre 1-nov a 30-abr). Corresponde 1/12 de la remuneración computable por mes completo, más 1/30 de ese 1/12 por día. La base incluye la remuneración básica, la asignación familiar, las comisiones y el sobretiempo (si se percibió al menos 3 veces en el semestre), la alimentación principal y **1/6 de la gratificación** del semestre. Excluye gratificaciones extraordinarias, escolaridad, asignaciones por cumpleaños o nacimiento y utilidades. **(A, diario oficial)** — [El Peruano: CTS mayo](https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito)
- No tienen derecho a CTS quienes trabajan menos de 4 horas diarias en promedio, los trabajadores de microempresa y quienes perciben remuneración integral anual (RIA, básica mínima de 2 UIT = S/ 11,000). Régimen agrario (Ley 31110): la CTS está incluida en la remuneración diaria, salvo que el trabajador opte por el régimen común. **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito)
- El empleador debe entregar la liquidación de CTS dentro de los 5 días útiles siguientes al depósito; incumplirlo es una infracción leve. No depositar genera intereses y una multa grave (hasta S/ 143,660 para más de 1,000 trabajadores, según el DS 019-2006-TR). La acción del trabajador prescribe a los 4 años (Ley 27321). **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito)
- La Ley 32322 permite la libre disposición del 100% de la CTS hasta el 31-12-2026. **(E, consultora)** — [EY Perú](https://www.ey.com/es_pe/newsroom/2026/04/deposito-retiro-cts-2026); [Infobae](https://www.infobae.com/peru/2026/05/15/retiro-de-cts-del-100-esta-vigente-hasta-el-31-de-diciembre-pero-luego-habra-acceso-parcial/)
- CAS: la Ley 32563 (publicada el 23-03-2026) les otorga gratificación y CTS, con un mínimo de S/ 300, **sin** la bonificación extraordinaria de la Ley 30334. **(E)** — [El Peruano](https://elperuano.pe/noticia/300846-trabaja-bajo-el-regimen-cas-conozca-como-se-pagaran-las-gratificaciones-y-la-cts); [SueldoJusto](https://sueldojusto.pe/blog/ley-cas-32563-gratificacion-cts/)
- En el régimen privado, el empleador paga al trabajador una bonificación de 9% sobre la gratificación, equivalente al aporte a EsSalud que no se cobra. **(E)** — [resumen sobre la Ley 30334 en resultados de búsqueda](https://sueldojusto.pe/blog/ley-cas-32563-gratificacion-cts/)

### Inferences
- Disponibilidad de la CTS: el ERP solo calcula y deposita. La intangibilidad la controla la entidad financiera, pero la liquidación de CTS que entrega el empleador debe reflejar la norma vigente.

### Gaps
- [PREVIO-NV] Gratificación (Ley 27735 y DS 005-2002-TR): una remuneración en julio y otra en diciembre, pagadas hasta el 15. Semestres ene–jun y jul–dic. Proporción por mes completo calendario. Es inafecta a aportes de EsSalud, ONP y AFP por la Ley 30334 (de forma permanente). La bonificación extraordinaria es de 9%, o de **6.75%** si el trabajador tiene EPS. Sí está afecta a 5ta categoría. No verificado.
- [PREVIO-NV] Vacaciones (DL 713): 30 días por año de servicio completo, con récord vacacional (260 días en jornada de 6 días). Por el DL 1405 (2018) se pueden fraccionar en tramos mínimos de 7 días (15 días) y adelantar. Indemnización vacacional de 1 remuneración si no se gozan en el año siguiente. No encontré cambios publicados en 2026 por falta de consultas.
- [PREVIO-NV] Utilidades (DL 892): 10% pesca, telecomunicaciones e industria; 8% minería, comercio al por mayor y al por menor, y restaurantes; 5% otras actividades. Aplica a empresas con más de 20 trabajadores. Se distribuye 50% por días laborados y 50% por remuneraciones. Se paga dentro de los 30 días naturales siguientes al vencimiento de la declaración anual de renta. El tope individual es de 18 remuneraciones. No verificado.
- [PREVIO-NV] Liquidación de beneficios sociales: se paga dentro de las 48 horas siguientes al cese (DS 001-97-TR, artículo 3). Incluye la CTS trunca, la gratificación trunca (más el 9%), las vacaciones truncas o no gozadas y, en su caso, la indemnización por despido arbitrario de 1.5 remuneraciones por año con tope de 12. No verificado.

## 5. REMYPE, régimen agrario y otros regímenes especiales

### Takeaway
Los beneficios reducidos del régimen MYPE solo aplican si la empresa está **inscrita en el REMYPE**. Si no lo está, se aplica el régimen general. **Microempresa**: sin CTS ni gratificaciones, 15 días de vacaciones. **Pequeña empresa**: CTS de 15 remuneraciones diarias por año, media gratificación y 15 días de vacaciones. **Agrario (Ley 31110)**: remuneración diaria S/ 41 (con CTS y gratificaciones incluidas) y BETA S/ 369.

### Cited Findings
- SUNAFIL: las pequeñas empresas no inscritas en el REMYPE deben pagar la CTS completa del régimen general. **(A)** — [gob.pe SUNAFIL](https://www.gob.pe/institucion/sunafil/noticias/1389500-pequenas-empresas-que-no-esten-inscritas-en-el-remype-tienen-que-pagar-cts-completa)
- Pequeña empresa: 15 días de vacaciones, CTS de 15 remuneraciones diarias por año y media gratificación en julio y diciembre. Microempresa: sin CTS ni gratificaciones y 15 días de vacaciones. Base: DS 004-2006-TR y TUO de la Ley MYPE. El tope de ventas de la pequeña empresa es de 1,700 UIT (S/ 9,350,000 en 2026) y el de la microempresa, de 150 UIT. **(E)** — [Infobae](https://www.infobae.com/peru/2026/07/02/los-trabajadores-mype-tambien-reciben-gratificacion-estas-son-las-condiciones/); [Buk: gratificación MYPE](https://www.buk.pe/blog/gratificacion-mype); [El Peruano UIT](https://elperuano.pe/noticia/286277-ya-rige-la-uit-2026-en-s-5-500-revisa-como-impacta-en-tus-impuestos-y-obligaciones-tributarias)
- Agrario (Ley 31110): CTS incluida en la remuneración diaria salvo opción por el régimen común. Remuneración diaria S/ 41 y BETA S/ 369 desde octubre de 2026. **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales); [El Peruano CTS](https://elperuano.pe/noticia/294979-suplemento-legal-juridica-cts-en-mayo-lo-que-debes-saber-sobre-fechas-montos-y-reglas-del-deposito)

### Inferences
- El "régimen laboral" debe ser un atributo del empleador (y del trabajador, por fecha de ingreso y de inscripción en el REMYPE) que seleccione el juego de reglas de beneficios.

### Gaps
- [PREVIO-NV] Microempresa: aporte a salud por el SIS semicontributivo (el empleador aporta 50%) y pensión opcional. Pequeña empresa: EsSalud 9%, SCTR y Vida Ley obligatorios, e indemnización por despido de 20 remuneraciones diarias por año con tope de 120. Agrario (Ley 31110): EsSalud agrario con tasa escalonada del 6% al 9% entre 2021 y 2029 (¿7%–8% en 2026?) y gratificaciones y CTS pagadas en la remuneración diaria o por separado si el trabajador opta. No verifiqué la tasa de EsSalud agrario para 2026. Construcción civil (bonificaciones BUC y movilidad), trabajadores del hogar (Ley 31047) y CAS no se investigaron.

## 6. AFPnet: declaración y pago

### Takeaway
No obtuve documentación oficial de AFPnet en esta sesión. Solo confirmé que existen generadores del archivo de carga masiva AFPnet junto a los de PLAME.

### Cited Findings
- Herramientas de terceros de 2026 generan el archivo de carga AFPnet junto a los archivos de PLAME. **(E)** — [Noticiero Contable](https://noticierocontable.com/documentos/macro-excel-pdt-plame/)
- Buk publica un "Cronograma AFP 2026 para empleadores". **(E)** — [Buk](https://www.buk.pe/blog/cronograma-afp)

### Gaps
- [PREVIO-NV] La declaración y el pago se hacen dentro de los primeros 5 días hábiles del mes siguiente al devengue. La carga masiva en AFPnet acepta Excel o texto, con una fila por afiliado (CUSPP, tipo y número de documento, nombres, relación laboral, inicio o cese, remuneración asegurable, aporte voluntario con y sin fin previsional, tipo de trabajo o rubro). El pago es por banco o con planillas electrónicas de pago. No verificado: falta el layout oficial vigente de afpnet.com.pe.

## 7. Boletas de pago electrónicas y reforma previsional (Ley 32123, DS 189-2025-EF, DS 061-2026-EF)

### Takeaway
Para los trabajadores dependientes en planilla, la reforma **no cambia las tasas** (AFP 10% + comisión + prima, ONP 13%, EsSalud 9%). Hay dos impactos concretos. Desde el 06-09-2025 el empleador debe **pedir la constancia de afiliación previsional** al contratar; omitirlo es infracción leve. El DS 061-2026-EF (16-04-2026) derogó las obligaciones de retener y declarar aportes de independientes, en línea con la Ley 32445, que volvió voluntario ese aporte. El "aporte por consumo" empieza a computarse el 01-01-2027 y no pasa por la planilla.

### Cited Findings
- El DS 061-2026-EF modifica el Reglamento de la Ley 32123 (aprobado por DS 189-2025-EF) para adecuarlo a la Ley 32445. Está fechado el 16-04-2026. **(A)** — [gob.pe MEF DS 061-2026-EF](https://www.gob.pe/institucion/mef/normas-legales/8058441-061-2026-ef); [El Peruano](https://busquedas.elperuano.pe/dispositivo/NL/2506683-2)
- El aporte de los trabajadores independientes sigue siendo voluntario; se eliminó la obligatoriedad que el reglamento preveía desde 2028. **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/293687-mef-aporte-de-trabajadores-independientes-al-sistema-previsional-seguira-siendo-voluntario)
- Se derogaron la retención, la declaración y las sanciones del reglamento para las empresas que contratan independientes. Desde el 06-09-2025 el empleador debe solicitar al trabajador su constancia de afiliación previsional al contratarlo; omitirlo es infracción leve. **(E)** — [PerúContable: 10 cambios laborales 2026](https://www.perucontable.com/laboral/los-10-cambios-laborales-2026-principales-modificaciones-que-empleadores-y-trabajadores-deben-conocer/); [Dajhorsa](https://www.dajhorsaperu.com/blog/reforma-pensiones-ley-32123-2026/)
- El trabajador debe entregar al empleador su constancia de afiliación para que este retenga y pague su aporte. **(E, cita del reglamento)** — [Talana](https://web.talana.com/es-pe/blog/reforma-previsional-en-peru-2027-claves-para-rrhh?hs_amp=true)
- Ley 32123, promulgada el 24-09-2024: afiliación obligatoria desde los 18 años, migración gradual de comisiones hacia esquemas por saldo o productividad y jubilación anticipada desde los 55 años. Aporte por consumo: 1% de los consumos con boleta electrónica que identifique el DNI, tope de 8 UIT de consumo y exclusión de boletas mayores de S/ 700. Se computa desde el 01-01-2027. **(E)** — [Buk: Ley de AFP](https://www.buk.pe/blog/ley-de-afp)
- La afiliación obligatoria general figura para el 01-06-2027; el empleador deberá verificar la constancia en cada alta. **(E)** — [Buk: cronograma AFP](https://www.buk.pe/blog/cronograma-afp)

### Inferences
- Cambios de diseño en el ERP: (1) agregar a la ficha del trabajador un campo con la constancia de afiliación (adjunto + fecha de solicitud) y validarlo en el alta del T-Registro; (2) prever un catálogo de tipo de comisión AFP con nuevos esquemas (por saldo o desempeño); (3) no implementar la retención previsional a independientes de 4ta categoría.

### Gaps
- No verifiqué en el texto oficial el artículo exacto del DS 189-2025-EF sobre la constancia. El PDF está en [congreso.gob.pe](https://www.congreso.gob.pe/Docs/DGP/DIDP/files/ds_189-2025-ef.pdf).
- [PREVIO-NV] Boleta de pago (DS 001-98-TR, modificado por DS 009-2011-TR y DS 003-2017-TR; DL 1310): se puede entregar por medios electrónicos con firma digital, el trabajador debe poder acceder a ella y el empleador debe guardar la constancia de recepción. Plazo: tercer día hábil siguiente al pago. Contenido mínimo: datos del empleador y del trabajador, periodo, ingresos, descuentos y aportes del empleador. No verificado en esta sesión.

## 8. Igualdad salarial, jornada, horas extras y trabajo nocturno

### Takeaway
Solo verifiqué la **remuneración mínima nocturna de S/ 1,660.50** (RMV + 35%). Las sobretasas de horas extras y las obligaciones de igualdad salarial no se verificaron en esta sesión.

### Cited Findings
- Remuneración mínima nocturna desde el 01-10-2026: S/ 1,660.50 (RMV + 35%). **(A, diario oficial)** — [El Peruano](https://elperuano.pe/noticia/305879-desde-hoy-rige-la-nueva-rmv-sueldo-minimo-sube-a-s-1230-y-cambia-otros-conceptos-laborales)

### Gaps
- [PREVIO-NV] Jornada máxima de 8 horas diarias o 48 semanales (TUO del DL 854, DS 007-2002-TR). Horas extras: **25%** sobre el valor hora las dos primeras horas y **35%** desde la tercera. Son voluntarias y pueden compensarse con descanso. Se registran en el registro de control de asistencia y en el archivo .jor de la PLAME. Trabajo nocturno: entre las 22:00 y las 06:00. Igualdad salarial (Ley 30709 y DS 002-2018-TR): el empleador debe mantener un cuadro de categorías y funciones con criterios objetivos y una política salarial, e informar al trabajador sobre ellos. Su ausencia es infracción grave. No verificado en esta sesión.
- Feriados trabajados (pago triple, DL 713) y descanso semanal: no investigados.
