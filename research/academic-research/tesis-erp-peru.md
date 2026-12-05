# Tesis peruanas sobre implementación de ERP: verificación y extracción

Fecha: 2026-12-04. Fuente de partida: sección 4 de `research_notes/Conocimiento ERP mercado peruano/benchmark_erp_y_academia.md`.

**Método.** Se abrió cada URL. Los PDF se descargaron en `sources/academia/` y su texto se extrajo en `sources/texto/academia-<slug>.txt`. Los metadatos se tomaron de la API de ALICIA (`alicia.concytec.gob.pe/vufind/api/v1`) y de las API DSpace 7 de UNI y UPC. Las páginas que se citan siguen la numeración impresa del documento.

**Límites.** PUCP (tesis.pucp.edu.pe), UDEP (pirhua) y UTP están protegidos con Anubis, una verificación anti-bots, y no se pudieron abrir. En esos casos se verificó con el registro de ALICIA, que da el handle, el autor, el año y el resumen. Cybertesis UNMSM y repositorioslatinoamericanos.uchile.cl son aplicaciones de una sola página (SPA) cuya API no respondió; la UNMSM se verificó por ALICIA y Woden quedó sin verificar. Dos tesis de UPN (T13 y T16) solo publican la carátula, el índice, el resumen y las referencias, porque los autores restringieron el texto completo.

**Leyenda de "Verificada".** **Sí**: se abrió el documento o el registro oficial y coinciden el título y la URL. **Sí (registro)**: verificada por los metadatos de ALICIA o del repositorio, sin texto completo. **Parcial**: se halló el registro, pero no se pudo abrir. **No**: no verificada. **DISCREPANCIA**: la URL de las notas no corresponde al título que se le atribuía.

## Tabla resumen

| id | Título (abreviado) | Autor(es) | Universidad | Año | ERP | Sector | Utilidad | Verificada |
|---|---|---|---|---|---|---|---|---|
| T01 | Estudio de los sistemas de gestión de recursos empresariales (ERP) en el Perú orientado al pymes | Farro Orrego, M. G. | UDEP | 2007 | Catálogo de ERP locales | Pymes (general) | Baja | Sí (registro). El título difiere del de las notas |
| T02 | Alternativas de implementación de un sistema ERP en una pyme agroindustrial peruana | Flores Chamba, E. Y. | UDEP | 2014 | Comparativo de mercado | Agroindustria | Media | Sí (registro) |
| T03 | ERP: adquisición, metodología de implementación, factores críticos de éxito, experiencia peruana | Díaz Outten, E. M.; Valverde Llanos, C. E. | UNI | 2002 | General (SAP, Oracle, etc.) | Multisector | Baja | Sí (API UNI) |
| T04 | URL de las notas → "Efecto de la TIC en los proyectos de la empresa Tecnomin Data 2015-2018" (Ticlavilca Atanacio, UNI, 2025). La tesis del 31 % de FCE es de Rojas Vega, U. La Salle (Arequipa), 2023 | Rojas Vega, G. M. | U. La Salle | 2023 | No identificado | Microempresa | Media | **DISCREPANCIA** en la URL; la tesis correcta quedó Parcial |
| T05 | Factores organizacionales críticos para un adecuado funcionamiento del sistema ERP en la ferretería Depósitos Pakatnamú E.I.R.L., Chiclayo, 2016 | Sánchez Guerrero, E.; Yzasiga Santos, L. | USAT | 2017 | No nombrado | Ferretería (comercio) | Media | Sí (PDF) |
| T06 | El impacto de los factores críticos de éxito en la implementación de sistemas integrados de ERP | Maldonado, M. | ESAN (revista) | 2008 | General | Pymes LatAm | Media | **DISCREPANCIA**: es un artículo de revista, no una tesis. El ID de ALICIA de las notas da 404; el ID vigente es REVESAN_ef19… |
| T07 | Plan estratégico para el Software ERP en el Perú | Tello Canchapoma, Y. O. | PUCP (CENTRUM) | 2011 | Industria ERP | Proveedores de software | Media | Sí (registro) |
| T08 | URL de PUCP "items/62637d7a…" (descrita en las notas como "ERP para ventas e inventarios"). Candidata por contenido: "Propuesta de mejora del área de ventas y los niveles de inventarios … implementación de un ERP" | Lizarme Taipe, C. T. (candidata) | PUCP | 2023 | No nombrado | Comercial | Baja | **No**: Anubis impidió abrir la URL. La candidata solo está verificada por su registro (handle 20.500.12404/28286) |
| T09 | Implementación SAP en un proceso de fusión por absorción de sistemas e implementación de un sistema de gestión de almacenes (WMS) | Malqui Rejas, J. A. | PUCP | 2022 | SAP Business One + WMS | Química/minería y almacenera | Alta | Sí (registro). Las notas daban una descripción, no el título; el contenido coincide |
| T10 | Implementación de un sistema ERP en la empresa Italpet S.A.C. | Sinforoso Loayza, M. F. | U. de Lima | 2022 | No nombrado en el resumen | Metalmecánica | Media | Sí (registro ULima; handle 20.500.12724/16267) |
| T11 | Implementación SAP R/3 PSP Brasil | Yamauchi Oyama, E. M. | U. de Lima | 2018 | SAP R/3 | Alimentos (pastas) | Baja | Sí (registro ULima) |
| T12 | Re implementación del ERP Oracle EBS R12 para la solución integral financiera y contable para una empresa comercial mayorista | Loza León, L. A. | UTP | s/d | Oracle EBS R12 | Comercio mayorista | Media | Parcial. El registro de ALICIA da 404; el handle 20.500.12867/4994 se halló por búsqueda, pero Anubis impidió abrirlo |
| T13 | Implementación del ERP SAP Business One para mejorar la gestión empresarial en una empresa pública peruana, Lima 2025 | Olivares García, O. A. | UPN | 2025 | SAP Business One | Sector público | Baja | Sí (PDF; texto completo restringido) |
| T14 | Ventajas de la implementación del SAP Business One, para la mejora del proceso de gestión de compras de la empresa Woden del Perú S.A.C. | Chacalcaje Ulloa, C. J. | Sin determinar | 2022 | SAP Business One | Distribución | Baja | **No**: el agregador de la U. de Chile no responde y el buscador da otro handle (2250/6406061) |
| T15a | Propuesta de implementación del sistema SAP Business One en una distribuidora de insumos farmacéuticos y de consumo… Arequipa 2015 | Suclla Luque, G. V. | UCSM | 2015 | SAP Business One | Distribución farmacéutica | **Alta** | Sí (PDF) |
| T15b | Implementación del ERP SAP Business One bajo plataforma Amazon Cloud en la empresa G4S Perú S.A.C. | Campos Arenas, B. F. | UCSM | 2018 | SAP B1 (HANA en AWS) | Seguridad privada | **Alta** | Sí (PDF) |
| T16 | Automatización de los procesos contables a través de la implementación del ERP STARSOFT en el estudio contable Asesores y Consultores Blondet & Salazar S.A.C., Pueblo Libre 2025 | Hilario Juárez, M. L. | UPN | 2025 | Starsoft | Estudio contable | Baja | Sí (PDF; texto completo restringido) |
| T17a | Implementación del sistema CONCAR para optimizar la gestión contable de las compañías gestionadas por el Grupo Carrasco Asesores Empresariales S.A.C., Miraflores, 2022 | Tucno Yance, M. | U. Norbert Wiener | 2025 | CONCAR | Estudio contable | Media | Sí (PDF) |
| T17b | Mejora en la gestión contable a través de la implementación de CONCAR SQL en Servicios Industriales Pesqueros S.A., Villa María del Triunfo, Lima 2025 | Yucra Vilca, J. Y. | UPSJB | 2025 | CONCAR SQL | Pesquero/industrial | **Alta** | Sí (PDF) |
| T17c | Implementación del sistema contable y su relación en los centros de costos de la empresa Royal Ingenieros Constructores SAC | Cobeñas García, D. J. | UPN | 2025 | CONCAR | Construcción/inmobiliaria | Media | Sí (PDF). Las notas la contaban como tesis de CONCAR y lo es |
| T17d | Implementación del Sistema de Gestión empresarial para mejorar el proceso contable en la empresa Tecnología y Equipamiento Kang, Lima 2025 | Chinchay García, S. | U. Norbert Wiener | 2026 | Starsoft | Comercio de equipos (proveedor del Estado) | Media | Sí (PDF) |
| T18 | El sistema integral empresarial SAP Business One para optimizar los procesos contables en la empresa Inversiones Indaura en el distrito de Chorrillos, Lima – 2019 | Sulca Ayala, M.; Zevallos Morales, C. S. | U. Autónoma del Perú | 2021 | SAP Business One | Comercio | Baja | Sí (registro; handle 20.500.13067/1477, hallado ahora) |
| **Adicionales (2020–2026)** | | | | | | | | |
| A1 | Implementación del sistema de gestión empresarial (ERP) ODOO para optimizar los procesos de Kardex e inventario en la empresa Mur Tecnología S.A.C. de Lima, Perú | Yacolca Rengifo, B. S. | UNMSM | 2025 | Odoo | Comercio tecnológico | Media | Sí (registro) |
| A2 | Registro de la información contable financiera en la migración al sistema ERP ODOO en la empresa Prudential SAF | Velásquez De La Cruz, D. M. | UNMSM | 2024 | Odoo | Financiero (SAF) | **Alta** | Sí (registro) |
| A3 | Optimización de la validación del registro de compras de una empresa cervecera y su influencia en las obligaciones tributarias de las detracciones y retenciones del IGV | León Antonio, E. Y. | UNMSM | 2025 | Dynamics 365 + SIRE | Industria cervecera | **Alta** | Sí (registro) |
| A4 | Marco de gestión de factores críticos de éxito para la efectividad de la implementación de sistemas ERP en empresas comerciales B2B | Narrea Cango, D. C. | PUCP | 2026 | SAP | Comercio B2B | Media | Sí (registro) |
| A5 | Mejora del sistema de facturación electrónica y guías de remisión electrónica para una empresa contable | Milla Bojórquez, A. A.; Quevedo Holguín, E. I. | UPC | 2026 | SAP ERP + plataforma web de CPE/GRE | Servicios contables | **Alta** | Sí (PDF) |

## Fichas por tesis

### T01. Farro Orrego (UDEP, 2007), bachiller en Ingeniería
- **URL:** el handle 11042/1220 (PDF ING_454) coincide con ALICIA (UDEP_f4b52197…). El título real es "Estudio de los sistemas de gestión de recursos empresariales (ERP) en el Perú orientado al pymes", no "Sistemas ERP en el Perú".
- **Contenido:** catálogo de los ERP del mercado peruano para pymes regionales (Piura). Diagnostica las necesidades de información de las pymes, las ventajas y obstáculos de un ERP y los criterios de selección, y analiza a fondo un proveedor peruano.
- **Útil:** es una foto de 2007 de la oferta local y sus criterios de selección. **Utilidad baja**: el mercado ha cambiado mucho desde entonces.

### T02. Flores Chamba (UDEP, 2014), bachiller en Ingeniería
- **URL:** el handle 11042/2043 coincide con ALICIA. Las notas la marcaban "no verificada"; queda verificada por el registro.
- **Contenido:** guía para pymes agroindustriales. Compara alternativas de mercado y estudia una pyme modelo: análisis de procesos, requerimientos por área funcional, requisitos técnicos, costos y ROI.
- **Utilidad media:** la plantilla de requerimientos por área funcional sirve como lista de chequeo para un vertical agro. No se pudo revisar si trae diagramas, porque Anubis bloqueó el PDF.

### T03. Díaz Outten y Valverde Llanos (UNI, 2002), Ingeniero de Sistemas
- **URL:** el handle 20.500.14076/2147 coincide (API DSpace de UNI).
- **Contenido:** metodología de implantación y FCE con experiencia peruana. Señala que los proyectos cuestan más esfuerzo del estimado por desconocer el tipo de solución, la revisión de procesos y las "adaptaciones a los módulos estándar del ERP para adecuarlo a la realidad del país".
- **Utilidad baja:** es de 2002. Lo único vigente es la tesis de que la localización peruana es la principal fuente de esfuerzo extra.

### T04. DISCREPANCIA: UNI ticlavilca_al.pdf
- La URL de las notas (bitstream 20.500.14076/28673) corresponde a "Efecto de la TIC en los proyectos de la empresa Tecnomin Data en los años 2015-2018" (Ticlavilca Atanacio, P. P.; maestría UNI, 2025). Esa tesis no trata de FCE de un ERP en una microempresa.
- La tesis que da la cifra del 31 % es de **Rojas Vega, Génesis Milagros (Universidad La Salle, Arequipa, 2023)**: "factores críticos de éxito en la implementación de un ERP como alternativa de control administrativo en una microempresa de Arequipa, 2022". Solo se vio por resúmenes del buscador y por el agregador de la U. de Chile (handle 2250/6517216), que no abrió; no está en ALICIA. **Parcial.**
- **Cifras (del resumen indexado):** se cumplió el 31 % de los FCE; el 38,46 % se atendió con menor intensidad; gerentes y trabajadores opinan distinto; la muestra es de unas 7 personas.
- **Utilidad media:** respalda que la microempresa implementa sin método. Antes de citarla hay que abrir el PDF.

### T05. Sánchez Guerrero y Yzasiga Santos (USAT, 2017), Lic. en Administración
- **URL:** la de las notas es correcta. El título exacto incluye "… Chiclayo, 2016".
- **Empresa:** ferretería de Chiclayo con un ERP ya implantado que los usuarios no asimilan. La tesis no nombra el ERP; en el marco teórico (p. 20, Tabla 1) compara los módulos de SAP y Libra.
- **Método:** encuesta y entrevista a 16 usuarios.
- **Hallazgos:** miedo, desconocimiento y falta de capacitación. La "efectividad de los consultores" está en estado preocupante, porque ningún usuario puede capacitar a los nuevos. Cita a EY (2014): solo el 35 % de las implementaciones resulta exitosa y, de esas, el 25 % se asimila del todo en dos años.
- **Propuesta:** un plan de sensibilización de cinco etapas con presupuesto de S/ 9 500 (Tabla 8, p. 52).
- **Utilidad media:** cuantifica el costo de la gestión del cambio en una pyme y muestra el fracaso por adopción.

### T06. Maldonado (ESAN, 2008). DISCREPANCIA de tipo
- Es un artículo de *Journal of Economics, Finance and Administrative Science / Cuadernos de Difusión* (revistas.esan.edu.pe/index.php/jefas/article/view/300), no una tesis. El ID de ALICIA `ESAN_da38…` ya da 404; el vigente es `REVESAN_ef19efbc88dc8c5ffff718f2cb302197`.
- **Hallazgo:** en pymes latinoamericanas, la capacitación y la capacidad de TI de la empresa se relacionan de forma significativa con el éxito, medido como tiempo de implementación. Ese tiempo, a su vez, afecta la satisfacción global.
- **Utilidad media:** es un modelo empírico de FCE para pymes.

### T07. Tello Canchapoma (PUCP CENTRUM, 2011), maestría
- **URL:** el handle 20.500.12404/29365 coincide con ALICIA.
- **Contenido:** plan estratégico de la industria ERP peruana (modelo de D'Alessio) y comparación entre SaaS y software como producto. Propone seis estrategias: certificación de consultores, difusión, mercados NAFTA/CAN/UE, apoyo financiero, **ERP verticales por industria** e integración de cadenas con ERP II.
- **Utilidad media:** sustenta en lo académico la tesis de los "ERP verticales", aunque los datos de mercado son antiguos.

### T08. PUCP items/62637d7a…: NO VERIFICADA
- La URL no abrió (Anubis) y ninguna búsqueda devolvió ese UUID. Por la descripción de las notas, la candidata es Lizarme Taipe (PUCP, maestría, 2023, handle 20.500.12404/28286): propone un ERP para ventas e inventario con un estudio económico (utilidad neta anual de S/ 235 428 y +41,65 % de utilidad). No se pudo confirmar que la URL sea esta tesis.
- **Utilidad baja:** el ERP es genérico y el análisis es sobre todo económico.

### T09. Malqui Rejas (PUCP, 2022), bachiller (informe profesional)
- **URL:** el handle 20.500.12404/24330 coincide con ALICIA. El título real no es el de las notas, pero el contenido sí es una salida a producción de SAP B1 en un grupo de empresas.
- **Contenido:** dos proyectos.
  - Fusión por absorción de cuatro sociedades del grupo Mercantil en una sola base SAP B1 (2017-2018). Cada empresa absorbida pasó a ser un **centro de costo por línea de negocio** (industria, minería, cianuro, laboratorio), con EEFF por línea y consolidados.
  - Implementación de un WMS en una almacenera.
- **Utilidad alta:** muestra el patrón multiempresa a multilínea mediante dimensiones de costo, un requisito frecuente en grupos peruanos. Ojo: Anubis impidió ver las páginas de diagramas.

### T10. Sinforoso Loayza (U. de Lima, 2022), trabajo de suficiencia profesional
- **Registro:** el de ALICIA (RULI_bb7e…) coincide con el handle 20.500.12724/16267. ALICIA lo clasifica como "tesis de bachiller", pero el registro de ULima dice "Trabajo de suficiencia profesional".
- **Empresa:** metalmecánica que sirve a la industria de alimentos y bebidas y que implantó un ERP en 2018.
- **Método:** siete pasos de mejora continua (Ishikawa, Pareto, indicadores, selección de proveedor, cronograma, flujo económico neto, capacitación y acciones correctivas).
- **Utilidad media:** es un caso de pyme industrial con evaluación económica. El resumen no nombra el ERP y el PDF no se localizó en la página.

### T11. Yamauchi Oyama (U. de Lima, 2018), suficiencia profesional
- **Registro:** handle 20.500.12724/8395, verificado.
- **Caso:** empresa familiar de pastas comprada por una transnacional, que pasó a SAP R/3 con la plantilla de Brasil.
- **Cifras:** **1,5 años**, **unos US$ 5 millones** y **50 personas**.
- **Utilidad baja:** es un caso de gran empresa, pero sirve de referencia del costo de un ERP tier 1.

### T12. Loza León (UTP, año s/d)
- **Estado:** el registro de ALICIA de las notas ya da 404. Por búsqueda se halló el handle 20.500.12867/4994, que Anubis no dejó abrir. Asesor: Yataco Silva, G. E.
- **Resumen indexado:** se reimplementó Oracle EBS R12, se mejoraron módulos y procesos, se redujeron los problemas de comunicación entre dos sistemas y se integró la información financiera y contable.
- **Utilidad media:** enseña lo que cuesta una reimplementación. **Parcial.**

### T13. Olivares García (UPN, 2025), suficiencia profesional, Ing. Empresarial
- **URL:** la de las notas es correcta. El texto completo está restringido por el autor (RENATI, art. 12).
- **Resumen:** SAP B1 en una empresa pública. Incluye levantamiento de requerimientos, "modelamiento de datos", validación de módulos e indicadores. Reporta menos tiempo de entrega de información contable, más trazabilidad y más control presupuestal, sin cifras en la parte pública.
- **Utilidad baja,** por el acceso restringido.

### T14. Chacalcaje Ulloa (2022), suficiencia profesional: NO VERIFICADA
- El agregador de la U. de Chile (handles 2250/6473934 y 2250/6406061) no responde y no aparece en ALICIA. Universidad de origen desconocida.
- **Contenido según el buscador:** SAP B1 corrigió debilidades del proceso de compras de un distribuidor de tecnología.
- **Utilidad baja** mientras no se verifique.

### T15a. Suclla Luque (UCSM, 2015), Ingeniería Industrial
- **URL:** la de las notas es correcta (206 págs.).
- **Empresa:** distribuidora de insumos farmacéuticos y de consumo en Arequipa. El ERP propuesto es SAP B1 con metodología ASAP y 4 meses de cronograma (Cuadro 4.5, p. 76).
- **Procesos levantados:** compras, ventas institucionales, venta en préstamo, venta móvil, venta por digitación, movimientos de inventario, CxC y CxP. Están descritos en Cuadros 4.6–4.13 (pp. 81–98), con diagramas de flujo "to-be" (Diagramas 4.2 y siguientes, pp. 78–98) y un diagrama de integración de procesos (Esquema 4.1, p. 74).
- **Campos por formulario (casi un modelo de datos):** socio de negocio, oferta y pedido de compra, entrada de mercancías, factura de proveedor, devolución, NC de proveedor, oferta y orden de venta, entrega, factura de cliente, NC de cliente, maestro de artículos, entradas, salidas y transferencias de stock, pagos recibidos y efectuados. Están en Cuadros 4.14–4.32 (pp. 102–136).
- **Costos (Cuadros 5.1–5.7, pp. 152–158):**
  - Licencias: 14 usuarios (3 Professional, 3 Financial, 8 Logistic) por US$ 22 250, más 14 licencias de SQL Server.
  - Consultoría: 440 h (jefe de proyecto 78 h a US$ 40; consultor funcional 270 h a US$ 30; consultor de desarrollo 92 h a US$ 25), US$ 13 520 en total.
  - **Inversión total de US$ 38 440** y mantenimiento anual de US$ 4 282,30.
  - Ahorro estimado de US$ 1 541/mes y recuperación en unos 3 años.
- **Utilidad alta:** es una línea base real de horas y costo de un ERP pyme en Perú, y trae listas de campos por documento que sirven para validar el modelo de datos de compras y ventas.

### T15b. Campos Arenas (UCSM, 2018), Ingeniería de Sistemas (informe de experiencia)
- **URL:** la de las notas es correcta (130 págs.).
- **Caso:** G4S Perú reemplazó un sistema hecho a medida por SAP B1 sobre HANA en AWS (EC2), con Sypsoft como partner y metodología ASAP. Salida en vivo: 02-12-2017.
- **Módulos:** finanzas, contabilidad, logística y compras, más add-ons de requerimientos web, caja chica, entregas a rendir y solicitud de fondos.
- **Requisitos peruanos explícitos (p. 35):** reportes legales, interfaz con facturación electrónica y con la planilla, pagos masivos a bancos (BCP, BBVA, Scotiabank, Interbank), carga de extractos y conciliación automática, y **pago masivo de detracciones**.
- **Material reutilizable:**
  - Procesos de facturación, cobranza, compras, pagos, inventario de equipo de agentes y solicitud de fondos (Figs. 11–18, pp. 49–65).
  - **Apéndice A (p. 93):** lista de libros PLE exigidos, con códigos 1.1, 1.2, 3.1, 3.17–3.20, 4.1, 5.1, 5.3, 6.1, 7.1, 8.1, 13.1 y 14.1.
  - **Apéndice C (p. 97):** cuatro dimensiones contables (línea de negocio, centro de costo, sucursal, cliente).
  - **Apéndice D (p. 99):** GAPs. El más útil: **SAP B1 configura la detracción por socio de negocio y no por artículo**, y G4S tuvo que adaptarse. También: archivos de recaudación bancaria .txt y débito automático hechos a mano, y la consolidación multiempresa pendiente.
  - Apéndices E–H (pp. 101–116): set de pruebas y prerrequisitos de go-live.
- **Resultados:** de 54 a 36 personas en las áreas involucradas (Tabla 23); EEFF de 7 a 3 días; cierre mensual de 10–15 días a 5–7 días.
- **Utilidad alta:** es la tesis con más requisitos peruanos concretos y GAPs de un ERP extranjero.

### T16. Hilario Juárez (UPN, 2025), suficiencia profesional (Contabilidad)
- **URL:** la de las notas es correcta. El texto completo está restringido; solo hay índice y resumen.
- **Caso:** un estudio contable con clientes en los regímenes especial, MYPE y general. Usa macros de Excel para cargar compras y ventas a Starsoft, conciliación bancaria y declaraciones mensuales. Según el índice, el capítulo 4.5 trata de la "carga masiva de la macro en Excel".
- **Utilidad baja,** por el acceso restringido. La señal útil es que la **importación masiva desde Excel** es central para los estudios contables.

### T17a. Tucno Yance (U. Norbert Wiener, 2025), trabajo de suficiencia profesional (la carátula dice "Tesis")
- **URL:** la de las notas es correcta.
- **Caso:** estudio contable multiempresa que llevaba la contabilidad en Excel y generaba el PLE con macros que fallaban. Las presentaciones tardías causaban molestias y clientes que no pagaban honorarios.
- **Costo del problema:** S/ 8 500 en sobrecostos estimados.
- **Funciones valoradas de CONCAR:** multiempresa, acceso remoto, tipo de cambio automático desde SUNAT, asientos de destino de clase 9, PLE y respaldos.
- **Resultados:** −60 % en el tiempo de cierre y −86 % en errores.
- **Utilidad media:** es la lista de funciones que un estudio contable considera imprescindibles.

### T17b. Yucra Vilca (UPSJB, 2025), suficiencia profesional
- **URL:** la de las notas es correcta.
- **Caso:** procesadora pesquera con **licencia de CONCAR comprada y nunca implementada**, por la resistencia del contador general y la falta de capacitación.
- **Implementación:**
  - Depuración y conciliación de saldos de 2019-2020 antes de migrar.
  - Actualización a CONCAR SQL sobre SQL Server.
  - Configuración del PCGE y los parámetros tributarios.
  - Activación por fases: compras y ventas → diario y bancos → activos fijos y planillas.
  - Importación de extractos bancarios en .xlsx con cruce automático.
- **Resultados:** −70 % de errores; cierre de unos 7 días a 2–3 días; conciliación de 2–3 días por cuenta a menos de 1 hora; libros electrónicos y SIRE a tiempo.
- **Utilidad alta:** documenta un orden de despliegue por módulos y muestra que la migración de saldos fue el paso crítico.

### T17c. Cobeñas García (UPN, 2025), suficiencia profesional
- **URL:** la de las notas es correcta.
- **Título:** la carátula dice "su relación"; el resumen, "su incidencia".
- **Caso:** constructora e inmobiliaria que pasó de Excel a CONCAR para distribuir desembolsos en **centros y subcentros de costo por obra y proyecto**, controlar detracciones (SPOT) y presentar el SIRE.
- **Material:** registro de centros de costo (Fig. 9, p. 56) e indicadores antes y después (Tablas 3–8, pp. 58–63). Algunos: procesamiento de 20 h a 12 h; errores del 15 % al 3 %; proyectos con costos asignados del 60 % al 95 %; asignación de 8 h a 4 h por proyecto.
- **Utilidad media:** muestra el costeo por obra como requisito del vertical de construcción.

### T17d. Chinchay García (U. Norbert Wiener, 2026), suficiencia profesional
- **URL:** la de las notas es correcta. El título no nombra el ERP, pero el texto confirma que es Starsoft.
- **Caso:** comercializadora de equipos que contrata con el Estado. Starsoft implementó los módulos de compras, caja y bancos y contabilidad, con **Scrum** en sprints.
- **Costo del problema (Fig. 6, p. 42):** multas de 1 UIT por 5 presentaciones tardías (S/ 26 750) y diferencias banco–libros de S/ 10 000.
- **Presupuesto de la brecha:** módulo de contabilidad S/ 3 330, compras S/ 2 970, caja y bancos S/ 2 970, dos PC S/ 2 000 y personal S/ 14 400 por 12 meses.
- **Resultados (Tabla 5, p. 73):** conciliación de 8 días a 1; cierre de 7 días a 2.
- **Diagramas:** flujograma del ERP configurado y proceso de implementación (Figs. 21–22, pp. 67–68).
- **Utilidad media:** es uno de los pocos precios por módulo de un ERP local, aunque el informe no dice si son de licencia o de servicio.

### T18. Sulca Ayala y Zevallos Morales (U. Autónoma del Perú, 2021)
- **Registro:** handle 20.500.13067/1477; ALICIA AUTO_dc07…. Las notas no tenían URL.
- **Contenido:** estudio correlacional con encuesta a 16 personas sobre SAP B1 en procesos contables, con conclusiones genéricas (menos errores, más agilidad).
- **Utilidad baja:** no tiene procesos ni datos reutilizables.

### A1. Yacolca Rengifo (UNMSM, 2025): Odoo para kardex e inventario
- **Registro:** handle 20.500.12672/26133 (ALICIA).
- **Método:** diseño preexperimental con Wilcoxon.
- **Indicadores antes → después:** compras a tiempo 53,9 % → 98,9 %; exactitud de pedidos 68,8 % → 98,3 %; entregas a tiempo 60,4 % → 99,7 %; exactitud de inventario 69,9 % → 99,9 %.
- **Utilidad media:** son KPIs de kardex reutilizables para el módulo de inventario. Falta revisar si trae el diseño del kardex valorizado.

### A2. Velásquez De La Cruz (UNMSM, 2024): migración contable a Odoo
- **Registro:** handle 20.500.12672/24434 (ALICIA).
- **Caso:** una SAF que tercerizaba la contabilidad la internaliza en Odoo.
- **Retos documentados:** configuración del plan de cuentas, **manejo del tipo de cambio**, ajustes a medida para reportes financieros, y soporte técnico y automatización insuficientes.
- **Utilidad alta:** es un caso peruano real de Odoo, competidor directo, con los puntos débiles de su localización.

### A3. León Antonio (UNMSM, 2025): validación del registro de compras, detracciones y retenciones
- **Registro:** handle 20.500.12672/29575 (ALICIA).
- **Caso:** el centro de servicios compartidos de una cervecera valida comprobantes contra la **propuesta del Registro de Compras del SIRE** y los registros de **Dynamics 365**. Los errores frecuentes en la aplicación de detracciones y retenciones del IGV generaban contingencias, y se corrigieron con hojas de control.
- **Utilidad alta:** es justo la regla de negocio que un ERP peruano debería automatizar: conciliar con el SIRE y validar SPOT y retenciones antes de registrar.

### A4. Narrea Cango (PUCP, 2026): marco de FCE para ERP en comercio B2B
- **Registro:** handle 20.500.12404/35971 (ALICIA).
- **Método:** revisión sistemática, entrevistas a expertos, priorización multicriterio y validación con TAM. Se enfoca en SAP (Activate/ASAP).
- **Factores determinantes:** liderazgo directivo, gestión del cambio, capacitación, participación de usuarios y gobernanza.
- **Utilidad media:** el marco es aplicable como checklist de implementación.

### A5. Milla Bojórquez y Quevedo Holguín (UPC, 2026): CPE y GRE integrados con SAP
- **PDF:** handle 10757/690478, descargado.
- **Problema:** falta de validación previa, dependencia de tokens OAuth de SUNAT (credenciales SOL y "Bearer"), y trazabilidad limitada de los estados y respuestas de SUNAT.
- **Solución:** arquitectura empresarial más un **modelo C4 de 4 niveles** del módulo GRE (pp. 35–41), con vistas lógica, física (pp. 43–44) y de despliegue (p. 41).
- **Contenido reutilizable:** flujo de procesamiento de la GRE (p. 45), flujo de autenticación y token (p. 47), interfaces de trazabilidad (pp. 48–51), reglas de validación (p. 52), auditoría (p. 53) y patrones Repository, Factory y DTO (pp. 55–57). Marco UBL 2.1 y normativa de la GRE (pp. 15–20).
- **Utilidad alta:** es el diseño técnico más directamente reutilizable para el módulo de CPE/GRE. No trae un modelo entidad-relación explícito, pero sí estados del documento.

## Patrones transversales

| Patrón | Tipo | Respaldo |
|---|---|---|
| Resistencia al cambio o al ERP por usuarios clave (a menudo el contador) | Fracaso | T05 (16 usuarios con miedo y sin capacitación), T17b (licencia CONCAR comprada y nunca usada por resistencia del contador), A4, T06 |
| La capacitación es el FCE con evidencia cuantitativa | Éxito | T06 (relación significativa capacitación → tiempo de implementación), T05 (plan de S/ 9 500), A4, T15a (fase de capacitación de usuarios clave) |
| Las micro y pequeñas empresas implementan sin cumplir los FCE | Fracaso | T04 (31 % de FCE cumplidos, Rojas Vega), T05 |
| Apoyo de la gerencia o la casa matriz como desbloqueo | Éxito | T17b (la gerencia autoriza reiniciar), T15b (participación de gerentes y reporte a la matriz), A4 |
| Depurar y migrar saldos iniciales es el paso crítico | Riesgo | T17b (saldos 2019-2020 revisados contra físico), T15b (saldos iniciales y prerrequisitos de go-live, Apéndice H), A2 (plan de cuentas y tipo de cambio) |
| Despliegue por fases de módulos | Éxito | T17b (compras/ventas → diario/bancos → activos/planillas), T17d (Scrum por módulos), T15a/T15b (ASAP) |
| La localización peruana genera GAPs en ERP extranjeros | Riesgo | T15b (detracción por socio y no por artículo, archivos bancarios a mano, reportes legales), T03 (adaptaciones "a la realidad del país"), A2 (tipo de cambio en Odoo), A3 (validación de SPOT y retenciones fuera del ERP, con SIRE y Excel) |
| El dolor de cumplimiento tributario es el detonante de compra | Disparador | T17a (PLE con macros fallidas), T17d (multas de 5 UIT), T17c (detracciones y SIRE), T17b (libros fuera de plazo) |
| Conciliación bancaria automática como victoria rápida | Éxito | T17b (de 2–3 días a menos de 1 hora), T17d (de 8 días a 1), T16, T15b |
| El cierre mensual baja de unos 7–15 días a unos 2–7 días | Resultado | T17b, T17d, T15b, T17a (−60 %) |
| Dimensiones analíticas (centro de costo, línea, sucursal, obra) | Requisito | T15b (cuatro dimensiones), T09 (empresa absorbida = centro de costo por línea), T17c (centros y subcentros por obra) |
| Costo de un ERP pyme: decenas de miles de US$ y unos 4 meses | Referencia | T15a (US$ 38 440 y 440 h de consultoría), T17d (unos S/ 9 300 en módulos), frente a T11 (US$ 5 M y 1,5 años, tier 1) |

**Advertencia metodológica.** Casi todas las cifras de antes y después (T17a–d, A1) vienen de informes de suficiencia profesional escritos por quien implementó, sin grupo de control. Sirven como orden de magnitud, no como evidencia causal.

## Lecciones para un equipo que construye ERP

1. **La localización es el foso competitivo.** El GAP de G4S (detracción por socio en SAP B1) y los ajustes de tipo de cambio en Odoo (A2) muestran que los ERP extranjeros fallan en lo peruano. Conviene modelar desde el inicio:
   - la detracción por **bien o servicio** (artículo y tipo de operación), y no solo por proveedor;
   - las retenciones y percepciones;
   - el tipo de cambio de SUNAT por fecha;
   - la conciliación contra la propuesta del SIRE (A3);
   - los libros PLE del Apéndice A de T15b como lista de chequeo.
2. **Hay que vender a quien tiene el dolor tributario.** Los detonantes reales son las multas, el PLE con macros y los cierres tardíos (T17a, T17c, T17d). El mensaje comercial debería ser "cierre en 2 días y cero multas", con KPIs como los de T17b y T17d.
3. **El estudio contable es un segmento propio.** Necesita multiempresa, acceso remoto, importación masiva desde Excel y PLE/SIRE por cliente (T16, T17a). El importador de Excel con validación es una funcionalidad de primer nivel, no un extra.
4. **La migración es parte del producto.** Hace falta un asistente de saldos iniciales con conciliación contra libros y EEFF previos (T17b, T15b); si se hace mal, el proyecto se atasca.
5. **El despliegue debe ir por fases.** Orden sugerido: compras/ventas → bancos → diario/cierre → activos/planillas, con el primer valor visible en la conciliación bancaria (T17b, T17d).
6. **La adopción es tan importante como el software.** Hay que incluir capacitación por rol, ayuda en contexto y "usuarios capacitadores" internos (T05, T06, A4), y prever al contador resistente, sobre todo en la micro y pequeña empresa (T04: 31 % de FCE).
7. **Las dimensiones analíticas deben ser genéricas.** Centro de costo, línea, sucursal y obra/proyecto, sin código rígido (T15b, T09, T17c). Así se cubren construcción, servicios y grupos empresariales con el mismo modelo.
8. **Referencias de diseño reutilizables:**
   - T15a, Cuadros 4.14–4.32 (pp. 102–136): campos por documento comercial, para validar el modelo de datos.
   - T15b, Apéndices A, C, D y E (pp. 93–112): libros, dimensiones, GAPs y set de pruebas.
   - A5, C4 y flujo GRE con token (pp. 35–53): arquitectura del módulo de CPE/GRE.
   - T17c, Tablas 3–8: KPIs del vertical de construcción.
9. **Brecha confirmada.** No apareció ninguna tesis peruana con un modelo entidad-relación explícito de un ERP contable-tributario. El modelo de datos tendrá que salir de la normativa (PLE, SIRE, UBL) y de las listas de campos de T15a, no de la academia.
10. **Pendientes de verificación manual en un navegador** (Anubis o SPA): T02 y T09 (diagramas), T08 (UUID de PUCP), T12 (UTP), T04 (PDF de U. La Salle), T14 (Woden), y A1–A3 (texto completo en Cybertesis).
