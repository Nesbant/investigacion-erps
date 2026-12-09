# Preparación técnica: ¿puede el equipo empezar a construir el ERP?

> **Histórico (2026-12-04).** Evaluó las 9 fichas que existían ese día; varias conclusiones ya no aplican. El estado actual está en `docs/registro-fichas.md` y `docs/matriz-modulos.md`.

- **Fecha:** 2026-12-04
- **Mirada:** arquitecto de software y tech lead de una software factory pequeña.
- **Insumos leídos:** `plan-investigacion-erp-peru.md` (v0.3), las 9 fichas de `knowledge/`, `regulations/changelog.md`, `research/casos-industria/benchmark-odoo-enterprise-y-sap-b1-peru.md`, `research/academico/tesis-erp-peru.md` (patrones y lecciones) e inspección superficial de `sources/repos/` (licencias, estructura, README). No se ejecutó código de esos repositorios.
- **Advertencia:** ninguna ficha está validada por un contador (`validado_por: null` en las 9). Lo que sigue evalúa la preparación de ingeniería, no la exactitud tributaria.

---

## 1. Veredicto

**No se puede empezar a construir un ERP todavía. Sí se puede empezar a construir un componente acotado en 2–4 semanas si se toman tres decisiones.**

La investigación es buena como **base de conocimiento normativo**: tiene vigencias, normas exactas, nivel de evidencia, implicancias de diseño y casos de prueba. Pero un equipo no construye con fichas normativas. Faltan los artefactos que convierten ese conocimiento en trabajo asignable:

| Falta | Por qué bloquea |
|---|---|
| Cliente objetivo y alcance del MVP | Sin eso no se puede priorizar ni un módulo. La decisión 4 del plan ("¿qué cliente define P1?") sigue abierta |
| Decisión build / buy / extender | Cambia el lenguaje, el modelo de datos, el equipo y el costo. Ningún documento la plantea |
| Requisitos e historias de usuario | No existe ninguna. Las fichas dicen qué exige la norma, no qué hace el usuario |
| Modelo de datos | No existe. La tesis confirma que la academia no lo aporta (lección 9) |
| ADR de arquitectura | No existe. Los principios 1–12 del plan son requisitos de arquitectura sin diseño |
| Contador validador | Sin él, ningún caso de prueba tiene un oráculo confiable |

El riesgo mayor no es técnico: es empezar a codificar un "ERP genérico" sin cliente, sin decidir si se extiende Odoo y sin quien valide los cálculos.

---

## 2. Qué existe hoy

| Artefacto | Estado | Utilidad para construir |
|---|---|---|
| Plan v0.3 con 12 principios de diseño | Borrador para Sagar | Alta: son requisitos no funcionales de arquitectura (vigencia, catálogos versionados, padrones consultados, mecanismo de integración explícito) |
| 9 fichas normativas (CPE 2027, libros y SIRE, detracciones TXT, IGV MYPE, percepciones, PLAME/AFPnet, aportes, depreciación, mermas) | Borrador, nivel A en su mayoría, 0 validadas | Alta para reglas y casos; cubren 9 de las 23 fichas candidatas de la sección 5.1 |
| 39 casos de prueba con datos sintéticos en las fichas | Texto libre | Media: derivables a pruebas, pero sin oráculo validado y varios marcados [NV] |
| Vigilancia normativa (`regulations/changelog.md`) | Una revisión hecha | Alta: es el embrión del proceso de mantenimiento |
| Benchmark Odoo 19 / SAP B1 | Hecho | Alta: identifica huecos (retenciones, percepciones, SIRE por API, TXT de detracciones, anticipos) |
| Tesis peruanas (22) | Hecho | Media: patrones de adopción y fases; ningún modelo E-R |
| Repos de referencia clonados (`sources/repos/`) | Clones superficiales, un commit cada uno | Ver sección 3.1 |
| `reference-data/` y `specifications/` | **No existen** (el plan los menciona como destino) | — |
| Excel de validaciones CPE/GRE, padrón OSE/PSE vigente, anexo del D.S. 205-2026-EF | **No descargados** (pendiente 3 del plan) | Son insumo directo del validador local |

---

## 3. Evaluación por dimensión

### 3.1 Build vs buy vs extender

**Qué hay en los repositorios de referencia (verificado en `sources/repos/`):**

| Repositorio | Licencia (archivo `LICENSE`) | Qué cubre | Madurez observada | Reutilización |
|---|---|---|---|---|
| `odoo_l10n_pe` (odoo/odoo 19.0, solo `l10n_pe` y `l10n_pe_pos`) | LGPL-3 | Plan de cuentas (`account.account-pe.csv`, ~1 228 filas), 69 impuestos, distritos, bancos, tipos de documento | Mantenido por Odoo S.A. y Vauxoo | Base contable y datos de referencia. **No trae CPE, GRE, PLE ni SIRE**: son Enterprise |
| `thegreenter_greenter` (monorepo: core, xml, ws, validator, cpe-validator, report, xml-parser, lite) | MIT | XML UBL 2.1, firma, envío SOAP y GRE por API, CDR, validación, PDF | v5.5.0, `UPGRADE-6.0.md` documenta una v6 con cambios incompatibles (PHP ≥ 8.1, namespaces nuevos) | **La opción más completa para CPE**. Riesgo: migración 5 → 6 en curso y dependencia de un mantenedor principal (el plan cita ~21 contribuidores) |
| `thegreenter_sunat-catalog` | MIT | Catálogos CPE y GRE versionados por fecha del Excel (`resources/cpe`, `resources/gre`) | Commit del 2-dic-2026 | Fuente práctica para `reference-data/catalogos`, cumple el principio 9 |
| `thegreenter_ubl-validator` | MIT | Validación XSD | v2.3.0 | Validación previa al envío |
| `giansalex_lycet` | MIT | API REST sobre Greenter (Symfony) | v1.4.0; el README aún pide PHP 7.4 y muestra un demo en Heroku | Útil como patrón para exponer Greenter a un stack no PHP; parece menos mantenido que Greenter |
| `project-openubl_xhandler-java` | Apache-2.0 | Crear, firmar y enviar UBL; extensiones Quarkus, Spring, Jakarta | README anuncia 6.0.0 como "próxima"; publicada 5.1.1 con API anterior; pide Java 25 | Alternativa JVM; API en transición |
| `project-openubl_xhandler-rust` | Apache-2.0 | Lo mismo + CLI + WASM; percepción, retención, resúmenes, bajas | `v6.0.0-alpha` según el plan | Interesante por la CLI y por traer `guia-homologacion-gem-anexo1.md` (casos de homologación). Alfa: no para producción |
| OCA/l10n-peru | AGPL-3 | — | Inactivo desde 2020 (plan) | Descartado |

**Opciones:**

| Opción | A favor | En contra | Licencia |
|---|---|---|---|
| **A. Odoo Community + módulos propios peruanos** | Contabilidad, inventario, compras, ventas, usuarios, permisos, multiempresa y multimoneda ya resueltos. `l10n_pe` da plan de cuentas e impuestos. Los huecos que ni Enterprise cubre (retenciones, percepciones, SIRE por API, TXT de detracciones, anticipos, PLAME) son justo el diferencial que identificó el benchmark | Hay que construir el equivalente de `l10n_pe_edi` (CPE) y `l10n_pe_reports` (PLE/SIRE), que Odoo ya vende en Enterprise: se compite contra el propio Odoo. Migración de módulos en cada versión anual. Python y el ORM de Odoo no están en el stack documentado del equipo (`estandar-desarrollo-web.md` es Astro, Tina, WordPress). `l10n_pe` solo trae IGV 18 % (PE-TAX-011) | LGPL-3: los módulos propios pueden distribuirse con licencia propia si solo usan Odoo como biblioteca; **requiere confirmación legal y decisión de Sagar** (principio 12) |
| **B. Revender/implementar Odoo Enterprise + extensiones** | CPE, GRE, PLE y kardex PLE ya existen. Menor riesgo de certificación. TWNSTUDIOS vende implementación y los módulos que faltan | Costo de licencia por usuario sin fuente en el repo (no se estima). Código Enterprise no auditable. El cliente queda atado a Odoo S.A. y a Digiflow vía IAP. Margen de servicio, no de producto | Propietaria (Enterprise) + módulos propios |
| **C. Producto propio con librería CPE abierta (Greenter u OpenUBL)** | Control total del modelo de datos con vigencia desde el día uno. Licencias MIT/Apache sin fricción. Greenter es PHP, el único lenguaje de servidor que el equipo ya opera | Hay que construir todo lo que no es CPE: contabilidad de partida doble, inventario, permisos, multiempresa, cierre, reportes. Es el camino más largo y el que más mantenimiento exige a un equipo pequeño | MIT / Apache-2.0 |
| **D. Desde cero, incluida la capa CPE** | Ninguno relevante | Reimplementar firma XMLDSig, UBL, SOAP y GRE ya resueltos por librerías maduras | — |
| **E. Delegar la capa CPE a un OSE/PSE con API (p. ej. Nubefact, desde S/ 70/mes según el plan)** combinable con A o C | Quita firma, certificado y envío del alcance; API JSON | Costo recurrente por cliente; dependencia de terceros; sigue habiendo que validar antes de enviar | Contrato comercial |

**Postura del tech lead (para discutir, no decidida):** descartar D; no empezar por C completo. Lo razonable para una software factory pequeña es **construir primero un núcleo de cumplimiento peruano independiente del ERP** (parámetros con vigencia, catálogos versionados, validador local, generadores de archivos SIRE/PLE/detracciones/PLAME, motor de tasas) y conectarlo a A o B, o venderlo como servicio. Así el trabajo sirve con cualquiera de las tres opciones y ataca el diferencial que el benchmark encontró. La elección final depende del cliente objetivo (sección 3.2).

**Decisión que bloquea:** A, B o C. Sin ella no hay lenguaje, ni modelo de datos, ni estimación.

### 3.2 Producto y alcance

| Pregunta | Estado |
|---|---|
| ¿Cliente objetivo? | **No definido.** Las tesis sugieren tres segmentos: pyme con dolor tributario (multas, PLE con macros, cierre tardío), estudio contable (multiempresa, importación desde Excel, PLE/SIRE por cliente) y verticales con analíticas (construcción, servicios). El INEI da 9,6 % de adopción de ERP en empresas con ventas ≥ 50 UIT |
| ¿Régimen tributario del cliente? | No definido. Cambia todo: un RER lleva 2 registros; uno de más de 1 700 UIT, contabilidad completa (PE-ACC-001) |
| ¿MVP? | No existe. El plan define fases de investigación, no de producto |
| ¿Requisitos o historias? | **Ninguno.** No hay roles, flujos de usuario ni criterios de aceptación |
| ¿Indicadores de éxito? | Solo sugeridos por las tesis ("cierre en 2 días, cero multas", conciliación bancaria) |
| ¿Migración de saldos? | Las tesis la marcan como paso crítico; no está en ningún alcance |

**Decisión que bloquea:** segmento y primer cliente (o cliente piloto). Con un cliente concreto se fija régimen, tramo de libros, módulos y si emite CPE propio o vía OSE.

### 3.3 Modelo de datos

**No existe.** Pero las fichas ya permiten derivar un primer modelo lógico. Entidades que salen de la normativa:

| Grupo | Entidad | Origen |
|---|---|---|
| Parámetros con vigencia | `parametro_regulatorio(codigo, valor, vigente_desde, vigente_hasta, norma, fecha_verificacion)` para UIT, RMV, IGV, ITF, tasas | Plan 2.2, principios 1 y 8 |
| | `tasa_igv(tipo, tasa_igv, tasa_ipm, vigente_desde, vigente_hasta, norma)` + calificación mensual de la empresa | PE-TAX-011 |
| | `tasa_spp(administradora, tipo_comision, concepto, tasa, devengue_desde, devengue_hasta)` y `rma(trimestre)` | PE-LAB-003 |
| | `tasa_depreciacion(categoria, tasa_max, regimen, norma, vigencia)` | PE-AF-001 |
| | `tasa_detraccion(codigo_bien_servicio, tasa, vigencia)` (por bien o servicio, no por proveedor) | PE-TRE-002, benchmark |
| Catálogos versionados | `catalogo(fuente CPE/GRE/PLE/PLAME/AFPnet, version_excel, fecha)` + `catalogo_item` | Principios 4 y 9, PE-LAB-002 |
| | Equivalencias entre codificaciones (DNI = 0 en AFPnet, 01 en PLAME) | PE-LAB-002 |
| | `cuenta_contable` versionada por plan (PCGE 2019, 2026) + equivalencias | Plan 2.1, principio 6 |
| Padrones | `padron(tipo, fecha_carga)` + `padron_item(ruc)` para agentes de retención, buenos contribuyentes, entidades exceptuadas de percepción, RUC reducido | Principio 3, PE-TAX-012 |
| Empresa y ejercicio | `empresa_ejercicio(regimen, ingresos_brutos_anterior, ingresos_netos, uit_referencia, principal_contribuyente, metodo_valuacion)` → libros exigidos | PE-ACC-001 |
| | Activación de reglas por empresa y fecha (designaciones 1-abr-2027) | PE-CPE-001 |
| Comprobantes | `comprobante(tipo, serie, numero, fecha_emision, moneda, tipo_operacion cat. 51, estado_envio, cdr)` + líneas con afectación IGV (cat. 07) | PE-CPE-001, benchmark |
| | `lote_envio` (máx. 1 000, misma fecha y RUC, estado por documento), `resumen_diario`, `comunicacion_baja`, `declaracion_contingencia` | PE-CPE-001 |
| | Comprobantes recibidos, incluidos DAE 56 y DOAE 25 | PE-CPE-001 |
| Tributos indirectos | Detracción por comprobante (código, cuenta BN, constancia, fecha); lote de pago masivo con correlativo anual no reutilizable | PE-TRE-002 |
| | Percepción y retención (comprobantes 40 y 20) | PE-TAX-012, plan |
| Inventario | Movimiento con documento de sustento real (tipo, serie, número, tabla 12), almacén, establecimiento | Principio 10 |
| | Evento de desmedro: comunicación, destrucción, vía (informe/notarial), acumulado anual | PE-INV-002 |
| Activos | Activo con doble libro (NIC 16 y tributario), mes de inicio, régimen especial, bloqueo por ejercicio cerrado | PE-AF-001 |
| Planillas | Trabajador, afiliación con vigencia, concepto interno ↔ Tabla 22, periodo de devengue | PE-LAB-002, PE-LAB-003 |
| Transversales | Calendario de días hábiles (feriados), tipo de cambio SBS por fecha (API BCRP), dimensiones analíticas genéricas, registro de accesos a datos personales | PE-INV-002, plan 2.6, tesis lección 7, plan 2.9 |

**Falta:** el modelo lógico consolidado, las claves, la política de vigencia (¿bitemporal o solo fecha de negocio?), la estrategia multiempresa (base por cliente o esquema compartido) y la lista de campos por documento. La tesis T15a (cuadros 4.14–4.32) sirve para contrastar campos.

### 3.4 Arquitectura

Ningún ADR existe. Lo que las fichas ya exigen:

| Requisito | Origen | Estado |
|---|---|---|
| Multiempresa | Estudios contables (tesis lección 3), padrones y lotes por RUC | Sin diseño |
| Multimoneda con TC SBS por fecha | Plan 2.6 (API BCRP), art. 34 Reglamento LIR | Sin diseño; la fuente está identificada |
| Parámetros con vigencia, cambio sin despliegue | Principios 1 y 8; PE-TAX-011 (10,5 % → 15 % → 18 %) | Requisito claro, sin diseño |
| Motor de reglas tributarias que resuelva tasa por fecha, empresa y línea | PE-TAX-011, PE-CPE-001 (activación por fecha y cliente) | Sin decidir si es tabla de decisión, código versionado o motor externo |
| Integración CPE: SOAP síncrono (factura) y asíncrono con ticket (resúmenes, bajas) | Plan 2.6 | Cubierto por Greenter/OpenUBL |
| GRE: REST asíncrono OAuth2, **sin ambiente beta** | Plan 2.5; README de xhandler-rust | Sin diseño; obliga a probar con contribuyente real o simulador propio |
| SIRE: REST OAuth2, manuales que cambian de versión seguido (Ventas v32, Compras v29) | Plan 2.3 | **No hay librería**: construir. Adaptador versionado |
| Archivos sin API: detracciones TXT, PLAME, AFPnet, bancos | PE-TRE-002, PE-LAB-002, plan 2.10 | Exportadores versionados; layouts bancarios no públicos |
| Colas asíncronas y reintentos idempotentes | Benchmark (estados por enviar/enviado/por anular), lotes con rechazo parcial | Sin diseño |
| Validación local antes de enviar (reglas del Excel SUNAT) | Benchmark lección 2 | Depende de descargar el Excel |
| Plazos con alertas y bloqueo (3 días, 7 días, 2 días hábiles) | PE-CPE-001, PE-INV-002 | Requiere planificador y calendario |
| Protección de datos (Ley 29733): accesos, minimización, retención | Plan 2.9, PE-LAB-002 | Sin diseño |
| Ingesta de datos regulatorios (Excel tras Cloudflare, zip de padrones, anexos MEF) | Resumen del plan | Manual hoy; sin pipeline ni responsable |

**ADR mínimos antes de codificar:** (1) plataforma A/B/C; (2) modelo de vigencia; (3) tenancy multiempresa; (4) motor de reglas; (5) capa de integración y colas; (6) emisión directa SUNAT vs OSE vs PSE; (7) custodia de certificados y credenciales SOL; (8) ingesta y versionado de `reference-data/`.

### 3.5 Certificación y operación

| Tema | Qué se sabe | Qué falta |
|---|---|---|
| Homologación | Existe en el repo la "Guía de Homologación GEM, Anexo 1" (dentro de xhandler-rust): grupos FF11–FF50 y BB11–BB50 con casos de factura, boleta, notas y resumen. El plan cita un manual de homologación OSE de 2017 marcado "antiguo" | **No está verificado qué proceso de homologación o validación exige hoy SUNAT a un sistema propio (SEE-Del) ni a un PSE.** [NV]. Es la primera pregunta de la fase de certificación |
| Modalidad de emisión | Odoo documenta tres vías: IAP con Digiflow, Digiflow directo, SUNAT directo. Nubefact es OSE y PSE | Decidir si TWNSTUDIOS emite por SUNAT directo, vía OSE contratado o se registra como PSE. El padrón OSE/PSE vigente no está descargado |
| Certificado digital | Necesario para SUNAT directo y OSE directo; el IAP de Odoo lo incluye. El DOAE exige firma con certificado propio, no del PSE (PE-CPE-001) | Quién lo compra (cliente o TWNSTUDIOS), dónde se custodia, renovación. Sin fuente de costo en el repo |
| Ambiente beta | SOAP de CPE tiene beta (xhandler `--beta`). **GRE no tiene beta** (README de xhandler-rust). SIRE: no investigado | Estrategia de pruebas para GRE y SIRE; credenciales de prueba |
| Operación | Plazos de envío de 1, 3 y 7 días (PE-CPE-001); contingencia con declaración jurada | Monitoreo, alertas, soporte, respaldo de XML y CDR (conservación), runbook de rechazos |
| Hito externo | Vigencia de la RS 048 el **1-ene-2027** y designaciones el **1-abr-2027** | Si el primer incremento emite CPE, nace ya con las reglas de 2027 |

### 3.6 Calidad

- **Existen 39 casos de prueba** en 7 fichas (CPE 7, libros 7, detracciones 6, IGV MYPE 5, PLAME/AFPnet 5, depreciación 5, mermas 4). PE-LAB-003 y PE-TAX-012 no tienen casos.
- Son **derivables directamente a pruebas de tabla** (entrada → salida esperada): por ejemplo, boleta de S/ 105 al 10,5 % → base 95,02 e IGV 9,98; laptop de S/ 4 800 al 25 % desde marzo → S/ 1 000; línea AFPnet de 141 posiciones.
- La guía GEM aporta un set de homologación de comprobantes listo para automatizar.
- **Faltan:**
  - Oráculo validado: varios casos dependen de reglas [NV] (redondeo de detracciones, tasa en notas de crédito de otro año, prorrateo del mes de inicio).
  - Formato ejecutable común (fixtures YAML o CSV) independiente del lenguaje, para que sobreviva a la decisión de plataforma.
  - Generador de datos sintéticos (RUC con dígito verificador, DNI, trabajadores) acorde al principio 7.
  - Pruebas de regresión normativa: re-ejecutar casos de fechas pasadas cuando cambia una tabla.
  - Pruebas contra beta SUNAT en CI y estrategia para GRE sin beta.

### 3.7 Equipo, riesgo y costo

| Riesgo | Evidencia | Mitigación propuesta |
|---|---|---|
| Sin contador validador | Decisión 2 del plan abierta; 0 fichas validadas | Contratar horas acotadas a validar los casos de prueba del primer incremento, no las fichas completas |
| Equipo con un practicante y sin horas asignadas | Decisión 3 abierta | Fijar horas y un responsable técnico antes de la fase de construcción |
| Stack ajeno al de la casa | El estándar del equipo es web (Astro, Tina, WordPress/PHP); Odoo exige Python y su ORM | Pesa a favor de Greenter (PHP) o de un núcleo independiente con API |
| Mantenimiento normativo continuo | 2026: RMV, PLAME 4.7, IGV MYPE, percepciones, SIRE, CPE y catálogos cambiaron; reforma SPOT anunciada sin norma | Presupuestar vigilancia semanal como costo fijo del producto, no del proyecto |
| Dependencia de un mantenedor (Greenter) y APIs en transición (OpenUBL 6.0) | `UPGRADE-6.0.md`; README de xhandler-java | Encapsular la librería CPE detrás de una interfaz propia |
| Licencias | LGPL-3 (Odoo), AGPL (OCA, descartado) | Decisión explícita de Sagar (principio 12) y, si se elige Odoo, consulta legal |
| Adopción y resistencia del contador del cliente | Tesis T05, T17b, T04 | Capacitación y migración de saldos dentro del alcance |
| Datos personales de planillas | Ley 29733, D.S. 016-2024-JUS | Diseño de accesos desde el primer modelo |

**Costo:** no hay en el repositorio cifras de costo de desarrollo, de licencias Odoo Enterprise ni de certificados. Las únicas referencias con fuente son Nubefact (desde S/ 70/mes), Siigo (USD 200–1 200/año), el IAP de Odoo (22 EUR por 1 000 créditos) y una implementación SAP B1 de 2015 (US$ 38 440, 440 h). No se estima costo propio.

---

## 4. Decisiones que bloquean (en orden)

| # | Decisión | Quién | Desbloquea |
|---|---|---|---|
| 1 | Segmento y cliente piloto (con su régimen y tramo de ingresos) | Sagar / comercial | Alcance, MVP, prioridad de fichas P1 |
| 2 | Plataforma: A (Odoo Community + módulos), B (Odoo Enterprise + extensiones) o C (producto propio con Greenter/OpenUBL) | Sagar, con este documento | Lenguaje, modelo de datos, estimación |
| 3 | Licencias aceptables (LGPL-3 de Odoo) | Sagar | Opción A |
| 4 | Contador aliado y horas de validación | Sagar | Oráculo de pruebas |
| 5 | Modalidad de emisión CPE: SUNAT directo, OSE contratado o PSE | Tech lead + Sagar | Certificación, costos recurrentes |
| 6 | Horas del equipo y responsable técnico | Sagar | Cronograma real |

---

## 5. Secuencia mínima: de investigación a primer incremento construible

El primer incremento propuesto es **independiente de la plataforma**: un núcleo de cumplimiento con parámetros con vigencia, catálogos y uno o dos generadores ya cubiertos por fichas (por ejemplo, TXT de detracciones y tasa de IGV por fecha y empresa). Sirve con A, B o C y no toca producción ni SUNAT.

| Paso | Entregables | Esfuerzo cualitativo | Depende de |
|---|---|---|---|
| **0. Decisiones** | Acta con las decisiones 1–6; cliente piloto nombrado | Bajo (reuniones) | — |
| **1. Producto** | Visión de una página; mapa de procesos del cliente piloto; backlog del MVP con 10–20 historias y criterios de aceptación que citan fichas; lista de "fuera de alcance" | Bajo–medio | Paso 0 |
| **2. Datos de referencia** | Carpeta `reference-data/` con UIT, RMV, IGV (incl. MYPE), tasas de detracción vigentes, catálogos CPE/GRE (desde `greenter/sunat-catalog` o el Excel bajado a mano), padrones de ejemplo; formato con vigencia y norma | Medio (descarga manual por Cloudflare y SBS) | Paso 0 |
| **3. Arquitectura** | ADR 1–8 (sección 3.4); diagrama de contexto (ERP, OSE/SUNAT, SIRE, BCRP, bancos, SOL manual); modelo lógico de datos v0 a partir de la tabla 3.3 | Medio | Pasos 0 y 1 |
| **4. Calidad** | Los 39 casos convertidos a fixtures ejecutables; generador de datos sintéticos; casos de la guía GEM seleccionados; lista de casos [NV] enviada al contador | Medio | Pasos 2 y 3; contador para el oráculo |
| **5. Espiga técnica** (*spike*) | Prueba aislada: generar, firmar y enviar a beta SUNAT una factura y un resumen con la librería elegida, con certificado de prueba; registro de lo aprendido. Confirmar el proceso vigente de homologación/validación | Bajo–medio | Paso 3 (ADR 1 y 6) |
| **6. Primer incremento** | Núcleo de parámetros y catálogos con vigencia + motor de tasa IGV por fecha y empresa + exportador TXT de detracciones, con los casos de PE-TAX-011 y PE-TRE-002 en verde y revisados por el contador | Medio | Pasos 2–5 |
| **7. Siguiente incremento** | CPE de venta (factura, boleta, notas, resumen, baja) con reglas 2027, cola de envío y estados, validación local; luego SIRE ventas | Alto | Paso 6 y decisión 5 |

Estimación cualitativa por fase:

- **Pasos 0–1:** bajo en ingeniería, alto en dependencia de Sagar y del cliente. Es el cuello de botella.
- **Pasos 2–4:** medio. Mucho trabajo manual de datos y de redacción; adecuado para el practicante con revisión del tech lead.
- **Paso 5:** bajo si se usa Greenter u OpenUBL; el riesgo está en credenciales y certificado, no en el código.
- **Paso 6:** medio. Acotado y sin integraciones en línea.
- **Paso 7 en adelante:** alto y continuo. La certificación, las colas y el mantenimiento normativo dominan el esfuerzo; con la opción C se suma todo el núcleo contable.

---

## 6. Conclusión

El conocimiento normativo está por delante de la ingeniería. Lo que falta no es investigación tributaria, sino **decisiones de producto y plataforma**, un **modelo de datos con vigencia** y un **oráculo validado por un contador**. Con las decisiones 1, 2 y 4 tomadas, el equipo puede tener un primer incremento construible y probado sin tocar SUNAT ni producción; sin ellas, cualquier código que se escriba corre el riesgo de rehacerse.
