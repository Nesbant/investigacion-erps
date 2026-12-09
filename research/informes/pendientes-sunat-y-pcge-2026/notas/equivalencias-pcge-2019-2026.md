# Tablas de equivalencia PCGE 2019 → PCGE 2026 (Res. N.° 002-2026-EF/30)

Corte: 2026-12-08. Leyenda: **[OFICIAL]** = MEF, CNC o El Peruano; **[NO OFICIAL]** = terceros. La confianza (alta/media/baja) es mía. Para los catálogos comparé tres fuentes: el PDF oficial del PCGE 2026, que descargué y extraje (203 páginas), y los snapshots JSON 2019 y 2026 del repositorio `mat-l-dev/pcge-peru`.

## 1. ¿El MEF o el Consejo Normativo publicaron una tabla oficial de transición o una guía de implementación?

### Takeaway
No encontré ninguna. La resolución y el PDF del PCGE 2026 no traen tabla de equivalencias, correlación ni guía de transición. Solo fijan la vigencia (obligatoria desde 1-1-2028, con aplicación anticipada permitida) y derogan el PCGE 2019 en esa fecha. Confianza: alta para la resolución y el PDF; media para "no existe en ningún lado", porque la página temática del MEF devolvió 418 y no pude revisarla.

### Cited Findings
- **[OFICIAL]** La Resolución N.° 002-2026-EF/30 se emitió en Lima el 1-9-2026 y se publicó en El Peruano el 4-9-2026. Su art. 1 aprueba el PCGE 2026, homologado con las NIIF y la NIIF para las PYMES versión 2025. El art. 2 ordena publicar el plan en www.gob.pe/mef. El art. 3 encarga la difusión a la DGCP y recomienda que colegios y facultades lo incluyan en sus planes de estudio. La 2.ª disposición complementaria fija la vigencia el 1-1-2028 y permite la aplicación anticipada. La única disposición derogatoria deroga el PCGE 2019 (Res. 002-2019-EF/30) a partir de esa fecha. El texto no menciona tabla de equivalencias ni guía. — [El Peruano, dispositivo 2550786-1](https://busquedas.elperuano.pe/dispositivo/NL/2550786-1); [PDF](https://busquedas.elperuano.pe/api/archivo/file/B0vpRbr1KfnAJyTrjzj567/*/2550786-1.PDF)
- **[OFICIAL]** El PDF del PCGE 2026 (203 págs.) tiene cuatro capítulos: I Generalidades, II Clasificación y catálogo, III Descripción y dinámica, IV Bases para conclusiones. Busqué "equivalen", "correlaci" y "transici" en todo el texto y solo aparecen en usos ajenos al tema (por ejemplo, "Sección 35 Transición a la NIIF para las Pymes"). No hay anexo de correspondencia. — [PDF PCGE 2026 en gob.pe](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543); [ficha de la publicación](https://www.gob.pe/institucion/mef/informes-publicaciones/8559148-plan-contable-general-empresarial-pcge-2026)
- **[OFICIAL]** Las bases para conclusiones (Cap. IV.B) dicen que "se ha mantenido la estructura del PCGE Modificado 2019" y que uno de los objetivos fue "simplificar su contenido". También afirman que los programas contables de bajo costo "son amigables respecto del PCGE ahora modificado". No dan reglas de migración de saldos. — [PDF PCGE 2026, pp. 3 y 187-188](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[OFICIAL]** La nota de prensa del MEF anuncia la actualización y no menciona ninguna tabla. — [gob.pe/mef noticia 1440086](https://www.gob.pe/institucion/mef/noticias/1440086-mef-actualiza-el-plan-contable-general-empresarial-para-alinearlo-con-las-normas-internacionales-vigentes)
- **[NO OFICIAL]** Yo Facturo (Carla Franco, 19-10-2026, actualizado 16-11-2026) recomienda "mapear las cuentas actuales con las nuevas en una tabla de equivalencias" por cuenta propia. Lo mismo hace Siscont.info. Es indicio de que no existe tabla oficial. — [Yo Facturo](https://yo-facturo.com/blog/plan-contable-general-empresarial-pcge-peru/); [Siscont.info](https://www.siscont.info/plan-contable-general-empresarial-pcge-2026-siscont/)

### Inferences
- Cada empresa o ERP tendrá que construir su propio mapeo. Con un renombre a secas no basta: hay códigos que se reutilizan con otro significado (ver sección 3).

### Gaps
- La página temática del CNC, [gob.pe/92758-ministerio-de-economia-y-finanzas-pcge](https://www.gob.pe/92758-ministerio-de-economia-y-finanzas-pcge), devolvió HTTP 418 y no pude ver si tiene anexos (Excel, guía, FAQ) publicados después de setiembre.
- No pude revisar el PDF de Deloitte (487 KB), enlazado desde su página.

## 2. ¿Qué tablas no oficiales existen y qué tan completas y confiables son?

### Takeaway
No encontré ninguna tabla publicada que mapee el plan completo cuenta por cuenta. Lo que hay son artículos con listas parciales de cambios: uno bueno (Mente Corporativa, CPC Gonzalo Tarrillo) y varios genéricos o con errores. Además, dos datasets abiertos en GitHub tienen ambos catálogos y permiten hacer un diff, pero no son una tabla de equivalencias. No encontré publicaciones de colegios (CCPL, JDCCPP), de revistas especializadas (Actualidad Empresarial/Pacífico, Contadores & Empresas/Gaceta, Caballero Bustamante), de PwC, EY o KPMG, ni de ERP comerciales (Concar, Starsoft).

### Cited Findings
- **[NO OFICIAL] Mente Corporativa, "PCGE 2026: Análisis de los principales cambios".** Autor: CPC Gonzalo Tarrillo. Publicado el 6-9-2026 y actualizado el 28-9-2026. Es un artículo web. Cubre solo las cuentas que cambian, sin tabla formal. Es el más detallado:
  - Elimina el elemento 0.
  - El elemento 9 pasa a 91, 92 y 93.
  - La cuenta 85 de 2019 pasa a ser la 86, y hay una 85 nueva (resultado antes de impuesto y financiamiento).
  - Agrega la subcuenta 883 (diferencia de cambio del impuesto).
  - Divide 676 en 6761 y 6762, y 776 en 7761 y 7762.
  - Crea la cuenta 15 (151, 152 y 153) y la subcuenta 196.
  - La cuenta 30 de 2019 se reparte entre la 11 y la 30.
  - La 37 pasa a ser "Activo por impuesto a las ganancias diferido".
  - Elimina 487, 73, 74, 675 y 775.
  - La 772 se integra en la 778.
  - La 36 cambia "Desvalorización" por "Deterioro".

  No trata 658, 39/68 ni 40. Confianza: media-alta. Lo que pude contrastar coincide con el PDF oficial y con el diff. — [mentecorporativa.com](https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/)
- **[NO OFICIAL] Tawa/MISHA, "PCGE 2026 vs. PCGE 2019" (22-10-2026) y "Nuevas cuentas del PCGE 2026" (23-10-2026).** Autor: Willaq Umu. Son artículos web parciales que cubren unas 9 referencias (11, 12-13, 15, 19, 32, 34/348, 36, 46, 68 y el elemento 9), sin tabla. Citan la norma como "002-2026-EF" sin el "/30". No tratan 85, 86, 658, 39 ni 40. Confianza: media-baja. Por ejemplo, dicen que los pasivos por arrendamiento pasan de la 48 a la 46, pero el catálogo de 2019 los tenía como provisión en 487 y el de 2026 los tiene en 462. — [tawa.pe cambios](https://tawa.pe/blog/pcge-2026-vs-pcge-2019-principales-cambios/) (antes [misha.pe/?p=62458](https://misha.pe/contable/pcge-2026-vs-pcge-2019-principales-cambios/)); [tawa.pe nuevas cuentas](https://tawa.pe/blog/nuevas-cuentas-pcge-2026-principales-cambios/)
- **[NO OFICIAL] Deloitte Perú, "Plan Contable General Empresarial (PCGE) 2026".** La página no tiene fecha. El contacto es Javier Aguirre Díaz, socio de Assurance. Es una página de perspectivas con un PDF descargable. Señala la alineación con las NIIF 9, 15, 16 y 18, la eliminación del elemento 0, la redefinición del elemento 9 según las categorías de la NIIF 18, las cuentas nuevas para contratos, instrumentos financieros y diferencias de cambio, y el impacto en los ERP y en los asientos automáticos. No trae tabla ni códigos. Confianza: alta en lo general, aunque es poco específica. — [deloitte.com](https://www.deloitte.com/latam/es/services/audit/perspectives/pe-plan-contable-general-empresarial.html)
- **[NO OFICIAL] Siscont.info (CPC Luz Carazas Garay), "PCGE 2026 y PCGE 2019, cambios importantes".** No tiene fecha. No trae tabla. Ofrece un "informe especial" por WhatsApp, que no pude verificar. Su tabla de estructura todavía muestra el elemento 0, lo cual contradice el texto oficial. Confianza: baja. — [siscont.info](https://www.siscont.info/plan-contable-general-empresarial-pcge-2026-siscont/)
- **[NO OFICIAL] Yo Facturo** (ver sección 1). Es genérico, no menciona códigos del 2026 y la fecha de "verificado" es anterior a la de publicación. Confianza: baja. — [yo-facturo.com](https://yo-facturo.com/blog/plan-contable-general-empresarial-pcge-peru/)
- **[NO OFICIAL] Excels del catálogo 2026 (solo el plan, sin equivalencias).**
  - Estudio Contable Reyes (9-9-2026). — [estudiocontablereyes.com](https://estudiocontablereyes.com/2026/09/09/pcge-2026-en-pdf-y-excel-sabes-los-cambios-de-niif-descarga-el-excel-gratis/)
  - Noticiero Contable. Rotula el archivo "PCGE Modificado 2026" con fecha de enero de 2026, antes de la aprobación, así que es dudoso. — [noticierocontable.com](https://noticierocontable.com/plan-contable-general-empresarial-en-excel/)
  - Taxplainfo. — [taxplainfo.com](https://taxplainfo.com/plan-contable-general-empresarial/)
  - Nubecont. — [nubecont.com](https://nubecont.com/blog/noticias-tributarias/plan-contable-general-empresarial-2026-una-actualizacion-que-todo-contador-en-peru-debe-conocer)
  - PeruContable, sobre las cuentas del ESF. — [perucontable.com](https://www.perucontable.com/contabilidad/pcge-2026-conoce-las-cuentas-del-estado-de-situacion-financiera/)

  No abrí ninguno, así que no verifiqué su contenido.
- **[NO OFICIAL] CCPL / colegio de Lambayeque.** El colegio de Lambayeque solo reproduce el PDF del plan, sin tabla. — [ccplamb.org.pe/descargas/pcge-2026.pdf](https://ccplamb.org.pe/descargas/pcge-2026.pdf)
- **[NO OFICIAL] Librojuridico.pe** vende un "Catálogo de Cuentas PCGE 2026" impreso. Es un producto de pago y no sé si incluye equivalencias. — [librojuridico.pe](https://librojuridico.pe/products/catalogo-de-cuentas-pcge-2026)
- **[NO OFICIAL] Dataset `mat-l-dev/pcge-peru`** (Apache-2.0, creado el 9-9-2026). Tiene snapshots JSON del capítulo II de 2019 (1757 entradas) y de 2026 (1636 entradas), con la fuente y el SHA-256 del PDF. No mapea cuentas, pero permite comparar código a código. — [github.com/mat-l-dev/pcge-peru](https://github.com/mat-l-dev/pcge-peru)

### Inferences
- La "tabla" más útil hoy es un diff entre catálogos, hecho con los snapshots o con el PDF oficial, más la revisión de un contador. Ninguna fuente publicada sirve para una migración automática.

### Gaps
- No encontré nada de CCPL, JDCCPP, Instituto Pacífico/Actualidad Empresarial, Gaceta/Contadores & Empresas, Caballero Bustamante, PwC, EY ni KPMG. Lo más probable es que estén tras un muro de pago (revistas impresas o con suscripción) o en webinars no indexados. No lo puedo afirmar.
- No revisé YouTube ni LinkedIn.

## 3. ¿Qué cambios estructurales destacan los comentaristas entre los planes 2019 y 2026?

### Takeaway
El plan cambia por la NIIF 18 (elementos 8 y 9, diferencia de cambio por categoría), la NIIF 15 (cuenta 15), la NIIF 9 (cuentas 11 y 19) y la NIIF 16 (arrendamientos: desaparecen 394 y 487, aparece 462). Además desaparecen el elemento 0 y las cuentas 73/74. Lo más riesgoso para migrar son los **códigos reutilizados con otro significado**: 85, 658, 778 y gran parte de 68x y 39x. Por eso un mapeo "mismo código, mismo saldo" está mal.

### Cited Findings
- **[OFICIAL] Elemento 8.** La 84 pasa a llamarse "Resultado de operación". La 85 pasa a ser "Resultado antes de impuesto a las ganancias y financiamiento", y la 86 (nueva) es "Resultado antes de impuesto a las ganancias". La 88 agrega la 883 "Impuesto a las ganancias – Diferencia de cambio" (8831 ganancia y 8832 pérdida). — [PDF PCGE 2026, catálogo p. 50](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[NO OFICIAL]** En 2019 la cuenta 85 era "Resultado antes de impuesto a las ganancias" (con la 851), así que la 85 de 2019 equivale a la 86 de 2026. — [snapshot 2019, mat-l-dev](https://github.com/mat-l-dev/pcge-peru/tree/main/src/pcge/data/2019); [Mente Corporativa](https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/)
- **[OFICIAL] Elemento 9, "Gastos por categoría".** Pasa a tener tres cuentas codificadas: 91 Gastos de operación, 92 Gastos de inversión y 93 Gastos de financiamiento, "en concordancia con los principios establecidos por la NIIF 18". Las dinámicas de la 79 se refieren a las "cuentas del Elemento 9". — [PDF PCGE 2026, pp. 50 y 186](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[NO OFICIAL]** El snapshot 2019 de mat-l-dev no tiene cuentas 9x codificadas. — [Mente Corporativa](https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/); [snapshot 2019](https://github.com/mat-l-dev/pcge-peru/tree/main/src/pcge/data/2019)
- **[NO OFICIAL]** MISHA aclara que la NIIF 18 no obliga, por sí sola, a usar el elemento 9. — [misha.pe](https://misha.pe/contable/pcge-2026-vs-pcge-2019-principales-cambios/)
- **[OFICIAL] Elemento 0.** El texto del PCGE 2026 no contiene "cuentas de orden" y el índice va del elemento 1 al 9. Su eliminación la confirman [Deloitte](https://www.deloitte.com/latam/es/services/audit/perspectives/pe-plan-contable-general-empresarial.html) y [Mente Corporativa](https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/). [Siscont.info](https://www.siscont.info/plan-contable-general-empresarial-pcge-2026-siscont/) lo contradice. — [PDF PCGE 2026](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[OFICIAL] Cuenta 658.** En 2026 es "Diferencia de cambio", con 6581 Operación y 6582 Inversión. También aparece la 758 "Diferencia de cambio" como ingreso de gestión. La 676 queda en 6761 Activos monetarios y 6762 Pasivos monetarios. En 2019 la 658 era "Gestión medioambiental", que en 2026 pasa a la 650 "Gestión medioambiental y responsabilidad social". — [PDF PCGE 2026, pp. 40-41](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543); [diff de snapshots mat-l-dev](https://github.com/mat-l-dev/pcge-peru)
- **[NO OFICIAL] Depreciación (39 y 68).** Las cuentas se reordenan para separar costo, revaluación, costos por préstamos y arrendamiento financiero:
  - En 2019: 682 era "Depreciación de activos por derecho de uso – arrendamiento financiero", 683 "… – arrendamiento operativo" y 684 "Depreciación de propiedad, planta y equipo".
  - En 2026: 682 es "Depreciación de propiedades de inversión – Arrendamiento financiero", 683 "Depreciación de propiedades, planta y equipo" y 684 "… PPE – Arrendamiento financiero".
  - En la 39 desaparece la 394 "Depreciación acumulada – Arrendamiento operativo", y las subcuentas 3911, 3921, 393x y 395x cambian de significado. Por ejemplo, 3952 era "Depreciación acumulada – Costo" y pasa a "PPE – Revaluación".
  - Las 6871 y 6873 pasan de "Estimación de cobranza dudosa" y "Desvalorización" a "Deterioro".
  - La 6886 nueva es "Costos de contrato con clientes" y la 6897 pasa a ser "Provisión de pasivo por arrendamiento".

  — [diff de snapshots mat-l-dev](https://github.com/mat-l-dev/pcge-peru); [PDF PCGE 2026, p. 30 y 41](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[NO OFICIAL] Cuenta 40.** El nombre de la cuenta es el mismo. Cambian dos subcuentas: la 4017 pasa de "Impuesto a la renta" a "Impuesto a las ganancias", y la 409 de "Otros costos administrativos e intereses" a "Sanciones y otros costos administrativos". La 40111 "IGV – Cuenta propia" no cambia. — [diff de snapshots mat-l-dev](https://github.com/mat-l-dev/pcge-peru)
- **[OFICIAL]** Las bases para conclusiones recuerdan que la clasificación obligatoria llegaba a 3 dígitos, salvo la cuenta 40, que llegaba a 4. — [PDF PCGE 2026, p. 188](https://cdn.www.gob.pe/uploads/document/file/10567153/8559148-plan-contable-general-empresarial-pcge-2026(2).pdf?v=1788535543)
- **[NO OFICIAL] Cuentas de 3 dígitos nuevas en 2026** (según el diff):
  - 151, 152, 153: contratos con clientes.
  - 196: deterioro de activos del contrato.
  - 348: criptoactivos.
  - 425: acuerdos de financiamiento.
  - 462: pasivos por arrendamiento por derecho de uso.
  - 463: pasivos por reembolsos.
  - 524: pago basado en acciones.
  - 586.
  - 593: efectos de adopción por primera vez de las NIIF.
  - 605 y 606: descuentos obtenidos por pronto pago y por compras.
  - 650.
  - 657: pérdida por participación en entidades relacionadas.
  - 706: descuentos concedidos por pronto pago.
  - 707: ingresos como agente.
  - 750: ganancia por derivado.
  - 758.
  - 883.

  — [mat-l-dev/pcge-peru](https://github.com/mat-l-dev/pcge-peru)
- **[NO OFICIAL] Cuentas de 3 dígitos eliminadas en 2026** (según el diff):
  - 166 y 176.
  - 181, 184 y 185.
  - 274 a 278.
  - 304 y 308.
  - 323.
  - 372 y 373.
  - 394.
  - 487.
  - 495, 496 y 497.
  - 563 y 564.
  - 572 y 573.
  - 675.
  - 678.
  - 731 y 741 (desaparecen las cuentas 73 y 74).
  - 772.
  - 775.
  - 851.

  — [mat-l-dev/pcge-peru](https://github.com/mat-l-dev/pcge-peru)
- **[NO OFICIAL] Otros cambios de nombre.** 19 "Estimación de cuentas de cobranza dudosa" → "Deterioro por pérdida crediticia esperada o incurrida". 30 "Inversiones mobiliarias" → "Inversiones en subsidiarias, asociadas y negocios conjuntos". 36 "Desvalorización…" → "Deterioro…". 37 "Activo diferido" → "Activo por impuesto a las ganancias diferido". 778 "Participación en resultados de entidades relacionadas" → "Intereses por préstamos medidos bajo tasa efectiva". — [diff mat-l-dev](https://github.com/mat-l-dev/pcge-peru); [Mente Corporativa](https://mentecorporativa.com/articulos/pcge-2026-analisis-de-los-principales-cambios/)

### Inferences
Estos mapeos son probables, pero los deduje yo comparando nombres. Ninguna fuente los publica y deben validarse con un contador:
- 675 → 706 y 775 → 605: los descuentos por pronto pago se reclasifican de financieros a menor venta o compra.
- 731 → 606 y 741 → 70x.
- 678 → 657 si es pérdida. Si es ganancia, la contrapartida en la 7x no la verifiqué.
- 658 (2019) → 650.
- 85/851 (2019) → 86.
- 394/3941 → 39x de derecho de uso.
- 487 → 462 o 6897.

Riesgo para ERP: los códigos 85, 658, 778, 682 a 684 y 3911 a 3955 existen en ambos planes con otro contenido. Una migración "por código" registraría mal los saldos sin dar ningún error.

### Gaps
- No verifiqué en el PDF la equivalencia de 741, 678 (ganancia), 166/176, 496/497 ni 563/564.
- Los snapshots de mat-l-dev son extracciones de un tercero y tienen un archivo `anomalies.json`. Los usé para el diff, pero solo contrasté contra el PDF oficial las cuentas 39, 65x, 67x, 68x y 8x.

## 4. ¿Algún ERP ya implementó el plan 2026 o una migración?

### Takeaway
Ni Odoo oficial ni OCA tienen soporte para el PCGE 2026. Ningún ERP comercial peruano (Siscont, Concar, Starsoft) tiene una herramienta de migración documentada. Solo hay proyectos comunitarios pequeños que cargan el catálogo 2026. Uno de ellos (contaperu) tiene la tabla de equivalencias vacía a propósito, a la espera de fuentes.

### Cited Findings
- **Odoo `l10n_pe` (odoo/odoo).** El último cambio de fondo en `addons/l10n_pe/data/template/account.account-pe.csv` es "[IMP] l10n_pe: Add Expense Accounts data" (18-12-2025). Después solo hay una corrección tipográfica (5-8-2026). No hay rastro del PCGE 2026. — [GitHub odoo/odoo l10n_pe](https://github.com/odoo/odoo/tree/master/addons/l10n_pe/data/template)
- **OCA `l10n-peru`.** La rama por defecto es la 19.0 y el último push fue el 28-9-2026. La búsqueda de issues con "pcge" no dio resultados. — [github.com/OCA/l10n-peru](https://github.com/OCA/l10n-peru)
- **Proyecto comunitario contaperu/contaperu** (MIT). Incluye `catalogo2026.json`, un extractor del PDF y una función "Adaptar al PCGE 2026". Su README dice: "El módulo `contaperu/pcge/` existe con la tabla vacía… Las equivalencias… se publicarán con la cita del artículo de la resolución al lado de cada mapeo". — [github.com/contaperu/contaperu](https://github.com/contaperu/contaperu)
- **Otros repositorios.** También usan el catálogo 2026, pero sin migración documentada:
  - `mat-l-dev/pcge-peru`: snapshots 2019 y 2026, sin mapeo.
  - `mat-l-dev/pcge-peru-c`.
  - `Merc-18/quipu_api`.
  - `JimmyMayta29/SoftwareAtlob`.
  - `jwichpas/contabilidad`.

  — búsqueda de código en GitHub de "PCGE 2026", hecha el 8-12-2026
- **Siscont.** Solo recomienda verificar que "tu sistema contable permite crear las nuevas cuentas y sus amarres". Menciona la importación de planes desde Excel, pero ninguna función para el 2026. — [siscont.info](https://www.siscont.info/plan-contable-general-empresarial-pcge-2026-siscont/)

### Inferences
- Como la obligatoriedad empieza el 1-1-2028, es probable que los fabricantes publiquen las migraciones en 2027. Hoy, quien migre por adelantado tiene que construir el mapeo por su cuenta.

### Gaps
- No encontré documentación pública de Concar, Starsoft, Contasis ni de partners de SAP Perú sobre el PCGE 2026. Pueden existir notas de versión privadas para sus clientes.
