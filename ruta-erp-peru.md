# Ruta para construir un ERP en Perú

**TWNSTUDIOS · versión 1.1 · 2026-12-04 · borrador para revisión de Sagar**

Para vender un ERP en Perú hay que cumplir diez exigencias legales que un ERP genérico no trae. Esta ruta explica cuáles son, propone cómo construirlas y en qué orden, y dice qué falta decidir.

## Resumen ejecutivo

- **El problema.** En Perú, un sistema de gestión debe emitir comprobantes electrónicos que valida la autoridad tributaria, llevar los registros de compras y ventas en sus plataformas, calcular tres pagos anticipados del impuesto a las ventas, liquidar una planilla con muchos beneficios y adaptarse a cambios legales casi cada mes.
- **La oportunidad.** Solo 1 de cada 10 empresas formales usa un sistema de este tipo. Los productos más conocidos (Odoo y SAP Business One) dejan sin cubrir parte de lo peruano: retenciones, percepciones, registros automáticos, depósitos masivos y planilla.
- **La propuesta.** Construir primero un núcleo que concentre todo lo que cambia con la ley (tasas por fecha, catálogos oficiales, validaciones y archivos para el Estado) y conectarlo a la base que se elija.
- **Lo que ya existe.** 26 fichas documentan la norma con casos de prueba; 5 de 12 módulos tienen lo necesario para programar sus cálculos. Ninguna ficha está validada todavía por un contador.
- **Lo que se necesita de Sagar.** Elegir un cliente piloto, la plataforma, un contador aliado y el canal de emisión de comprobantes. Sin esas cuatro decisiones no conviene escribir código.

## Cómo leer este documento

El documento tiene tres partes. Si tienes dos minutos, lee el resumen ejecutivo; si tienes diez, agrega las secciones 1, 7 y 10.

| Parte | Secciones | Responde a |
| --- | --- | --- |
| I. El problema | 1. Qué hace distinto a un ERP peruano · 2. El mercado | ¿Qué hay que resolver y para quién? |
| II. La solución | 3. Arquitectura · 4. Estado de cada módulo · 5. Calendario de cambios | ¿Cómo se construye y qué tan listo está el conocimiento? |
| III. El plan | 6. Plataforma · 7. Fases · 8. Riesgos · 9. Pendientes · 10. Decisiones | ¿Qué hacemos, en qué orden y qué se decide? |

**Qué es una ficha.** Cada tema legal está documentado en una ficha con código (por ejemplo, CPE-002 = ficha 002 de facturación electrónica). La ficha cita la norma exacta, explica la regla, dice qué debe hacer el ERP y trae casos de prueba calculados. Hay 26 en `knowledge/` y 14 planificadas; el estado de cada una está en `docs/registro-fichas.md` y el índice, al final. Para la estructura del repo, ver `README.md`.

**Cómo se marca la confianza en un dato.** A = norma oficial; B = documentación de un ERP adoptado; C = repositorio maduro (Greenter, OpenUBL); D = especialistas, usuarios y tesis de caso; E = fuente secundaria (prensa, blogs). [NV] = no verificado todavía contra la norma; [INFERENCIA] = conclusión propia que valida el contador.

## Glosario

| Sigla | Significa | Para qué importa en el ERP |
| --- | --- | --- |
| SUNAT | Superintendencia Nacional de Aduanas y de Administración Tributaria | Autoridad que recibe comprobantes, registros y declaraciones |
| CPE | Comprobante de pago electrónico (factura, boleta, notas) | Cada venta genera uno |
| UBL 2.1 | Formato XML internacional que SUNAT exige para los CPE | Lo que el ERP genera y firma |
| OSE / PSE | Operador que valida los CPE por SUNAT / proveedor que los emite por el contribuyente | Canales posibles para enviar comprobantes |
| CDR | Constancia de recepción que devuelve SUNAT o el OSE | Prueba de que el comprobante es válido |
| GRE | Guía de remisión electrónica | Documento obligatorio para trasladar mercadería |
| SIRE | Sistema de registros de ventas y compras de SUNAT, por API | Reemplaza esos dos registros del PLE |
| PLE | Programa de libros electrónicos (archivos TXT) | Diario, mayor, inventarios, activos, kardex |
| SOL | Clave SUNAT Operaciones en Línea | Credencial del contribuyente para enviar archivos |
| IGV | Impuesto general a las ventas (18 % general) | Se calcula en cada comprobante |
| UIT | Unidad impositiva tributaria (S/ 5 500 en 2026) | Topes y tramos se expresan en UIT |
| RMV | Remuneración mínima vital (S/ 1 230 desde octubre de 2026) | Base de varios conceptos de planilla |
| PCGE | Plan contable general empresarial | Plan de cuentas oficial obligatorio |
| PLAME / AFPnet | Planilla mensual que se declara a SUNAT / portal de aportes a las AFP | Archivos que exporta la planilla |
| CTS | Compensación por tiempo de servicios | Beneficio que se deposita dos veces al año |
| Núcleo de cumplimiento | Módulo propuesto que concentra todo lo que cambia con la norma peruana | Idea central de la arquitectura (sección 3) |

---

## 1. Qué hace distinto a un ERP peruano

Un ERP genérico hace ventas, compras, inventario, contabilidad y planilla. En Perú, además, debe cumplir estas diez cosas, y es ahí donde fallan los productos extranjeros y donde puede diferenciarse uno local.

| # | Particularidad | Por qué importa | Fichas |
|---|---|---|---|
| 1 | **Cada venta es un comprobante electrónico** validado por SUNAT o un OSE (XML UBL 2.1 firmado), con plazos cortos: la factura se envía en 3 días; si no, no existe | Sin CPE no se puede facturar. Es lo primero que pide un cliente | CPE-002, CPE-003, CPE-004, CPE-001 |
| 2 | **Los registros de ventas y compras se llevan en el SIRE**: SUNAT propone el registro y el contribuyente lo completa por API (OAuth2, tickets asíncronos) | Desde octubre de 2026 todo obligado lo usa | ACC-001, ACC-004 |
| 3 | **Los demás libros van en el PLE** (TXT con nombre y estructura fijos) y su obligación depende de los ingresos en UIT | El tramo cambia de año a año y suma libros nuevos | ACC-001, ACC-005 |
| 4 | **Tres sistemas de anticipo del IGV**: detracciones (depósito en el Banco de la Nación), retenciones (3 %) y percepciones | Afectan el comprobante, el pago, el crédito fiscal y la tesorería. Ni Odoo Enterprise cubre retenciones y percepciones | TAX-001, TAX-002, TAX-012, TRE-002 |
| 5 | **Los parámetros cambian por fecha**: UIT, RMV, tasas de IGV especiales, primas de AFP, catálogos SUNAT | Un valor fijo en el código produce errores en cuanto cambia la norma. En 2027 cambian al menos cinco | LAB-001, LAB-003, TAX-011 |
| 6 | **El régimen tributario de cada empresa** (NRUS, RER, RMT, General) define pagos a cuenta, libros y obligaciones | Un mismo ERP sirve a empresas con reglas distintas | TAX-010, TAX-003 |
| 7 | **El plan de cuentas es oficial** (PCGE 2019) y cambia al PCGE 2026, obligatorio el 1-1-2028, sin tabla de equivalencias oficial | La migración de cuentas hay que diseñarla desde el inicio | ACC-002, ACC-003 |
| 8 | **La planilla peruana es compleja**: gratificaciones, CTS, vacaciones, quinta categoría, regímenes MYPE y agrario, PLAME y AFPnet | Es la zona de más errores de cálculo y multas laborales | LAB-001 a LAB-006 |
| 9 | **El tipo de cambio oficial es el de la SBS**, con reglas distintas para IGV y renta | Toda operación en dólares lo necesita por fecha | TRE-001 |
| 10 | **Hay archivos sin API**: TXT de detracciones, PLAME, AFPnet y pagos bancarios | Exportadores versionados, uno por formato | TRE-002, LAB-002 |

---

## 2. El mercado

- **Solo el 9,6 % de las empresas** con ventas desde 50 UIT usa un ERP (INEI, TIC en las Empresas 2023, nivel A). El espacio está en pymes que hoy funcionan con un facturador, un contador externo y hojas de cálculo.
- El 20 % de las grandes empresas y el 17,5 % de las medianas desarrollaron su propio software (INEI). Ahí está el segmento natural de una software factory.
- **En las tesis peruanas (27 revisadas) se repiten estos patrones:**
  - Los proyectos fracasan por la resistencia del contador o de los usuarios.
  - Lo que más ayuda es capacitar y contar con el apoyo de la gerencia.
  - Depurar los saldos iniciales es el paso crítico.
  - Lo que lleva a comprar un ERP son las multas y los libros electrónicos fallidos.
- **Competencia:**
  - **Odoo Enterprise** cubre CPE, GRE, PLE y kardex, pero su documentación no trata retenciones, percepciones, SIRE por API, pago masivo de detracciones ni planillas, y resuelve los anticipos con un rodeo manual.
  - **SAP Business One** depende de add-ons de partners. Según una tesis, maneja la detracción por proveedor y no por bien.
  - Detalle en `research/casos-industria/` y `research/academico/`.

---

## 3. Arquitectura de referencia

La idea central: **separar un núcleo de cumplimiento peruano del resto del ERP.** El núcleo concentra todo lo que cambia con la norma y puede conectarse a cualquier base (Odoo Community, Odoo Enterprise o un producto propio).

```
┌────────────────────────── ERP (base elegida) ──────────────────────────┐
│ Ventas · Compras · Inventario · Tesorería · Contabilidad · Planilla    │
└───────────────┬────────────────────────────────────────────────────────┘
                │ eventos de negocio (venta emitida, pago, cierre, planilla)
┌───────────────▼──────────── Núcleo de cumplimiento Perú ───────────────┐
│ 1. Parámetros con vigencia (UIT, RMV, IGV, tasas, primas, cronogramas) │
│ 2. Catálogos y padrones versionados (SUNAT, ubigeo, RUC, agentes)      │
│ 3. Motor de reglas: tasa por fecha + empresa + línea; régimen          │
│ 4. Validador local (reglas del Excel SUNAT) antes de enviar            │
│ 5. Generadores: UBL, SIRE, PLE, TXT detracciones, PLAME, AFPnet, bancos│
│ 6. Cola de envíos con estados, tickets y reintentos idempotentes       │
│ 7. Calendario: feriados, plazos, vencimientos por dígito de RUC        │
└──────┬──────────────┬──────────────┬──────────────┬────────────────────┘
       │ SOAP         │ REST OAuth2  │ REST         │ archivos
   OSE / SUNAT     SIRE / GRE      BCRP (TC)    BN · bancos · PLAME · AFPnet
```

### Integraciones por mecanismo

| Destino | Mecanismo | Particularidad | Ficha |
|---|---|---|---|
| CPE factura y notas | SOAP síncrono (sendBill), respuesta CDR | Plazo de 3 días; numeración rechazada no se reutiliza | CPE-002, CPE-004 |
| Resumen diario y bajas | SOAP asíncrono con ticket (98 en proceso, 0 listo, 99 con error) | Resumen hasta el 7.º día | CPE-003 |
| Canal de emisión | Directo, OSE o PSE | Principales contribuyentes y agentes **solo por OSE** (RS 239-2018): hacen falta adaptadores intercambiables | CPE-004 |
| SIRE ventas y compras | REST OAuth2, tickets, carga TUS de ZIP | La API llega hasta el preliminar; la generación sigue siendo manual en SOL | ACC-004 |
| GRE | REST OAuth2 asíncrono | No tiene ambiente beta | CPE-004 [NV parcial] |
| Tipo de cambio | REST BCRP (series PD04639PD y PD04640PD) | Los feriados llegan como "n.d."; usar el último publicado | TRE-001 |
| Detracciones | TXT de ancho fijo (68 y 107 bytes) por SOL | Instructivo de 2015 con tablas desactualizadas | TRE-002 |
| PLAME y T-Registro | Archivos delimitados por pipe, 13 extensiones | Versionar por PDT (4.7) | LAB-002 |
| AFPnet | Texto de 141 posiciones o Excel | Códigos de documento distintos a SUNAT | LAB-002 |
| Bancos | TXT propietarios por banco | Formatos no públicos; se piden al banco o al cliente | Pendiente |

### Modelo de datos: lo que la norma obliga a tener

- **Tabla de parámetros con vigencia:** concepto, valor, desde, hasta, norma y fecha de verificación. Cubre UIT, RMV, IGV general y especial, tasas de detracción por código, retención, percepciones, primas y comisiones de AFP, RMA y bases mínimas.
- **Empresa por ejercicio:** régimen, ingresos brutos del año anterior, UIT de referencia, condición de principal contribuyente o de agente, libros exigidos y método de valuación.
- **Catálogos versionados por fuente y fecha del Excel:** CPE frente a GRE, por ejemplo Cat. 07 de afectación, 51 de operación y 09/10 de motivos.
- **Comprobante:** tipo, serie, número, CAR (clave de enlace con el SIRE), estado de envío, ticket, CDR, canal y forma de pago con cuotas.
- **CUO (código único de operación):** enlaza el Diario 5.1, el kardex 12.1/13.1 y los activos 7.1.
- **Línea:** afectación del IGV ligada al impuesto, código de detracción **por bien o servicio** (no por proveedor), UNSPSC o GTIN, ICBPER e ISC.
- **Activo:** doble libro (contable NIC 16 y tributario del art. 22 del Reglamento LIR), mes de inicio y régimen especial.
- **Trabajador:** régimen laboral, sistema de pensiones, tipo de comisión AFP con vigencia (flujo, mixta o saldo desde 2027) y conceptos PLAME.
- **Plan de cuentas versionado** con mapeo 2019 → 2026 hecho a mano.

### Principios de diseño

Son los 12 principios de la sección 3 del plan. Los cinco que más pesan:
1. Todo parámetro tiene vigencia; ningún valor regulatorio se escribe fijo en el código.
2. Toda regla cita su norma y su fecha de verificación.
3. Los catálogos se versionan por fuente y por fecha.
4. Lo que se deriva (asignación familiar, topes, mínimos) se calcula, no se guarda.
5. Se valida localmente antes de enviar: cada reintento cuesta, tanto en créditos de OSE como en riesgo de rechazo.

---

## 4. Estado de cada módulo

Resumen al 2026-12-08. La versión al día, con lo que bloquea cada módulo y su criterio de terminado, está en [`docs/matriz-modulos.md`](docs/matriz-modulos.md); si difieren, manda la matriz.

| Estado | Qué significa |
| --- | --- |
| Listo para programar | Las fichas traen estructuras exactas, fórmulas y casos de prueba. Falta solo la validación del contador |
| Listo para diseñar | Las fichas permiten escribir historias de usuario, pero faltan formatos o reglas exactas |
| Incompleto | Hay fichas, pero falta un tema que el MVP necesita |
| Sin investigar | No hay ficha todavía: hay que investigarlo antes de diseñar |

| Módulo | Qué exige Perú | Fichas | Estado | Qué falta |
| --- | --- | --- | --- | --- |
| Ventas y facturación | Factura y boleta UBL, notas, baja, resumen, cuotas, anticipos, exportación; cambios 2027 | CPE-001 a 004 | Listo para programar | Fijar el modo de redondeo (DEC-007; la tolerancia de SUNAT es ± 1,00, ya confirmada) y cargar los ajustes de validación del 1-1-2027 (CPE-001) |
| Impuestos | Régimen, pago a cuenta, IGV mensual (formulario 621), prorrata, retenciones, IGV MYPE | TAX-001, 002, 003, 010, 011, 012 | Listo para programar, salvo percepciones | Percepciones en venta interna e importación (TAX-013); TAX-012 está incompleta |
| Activos fijos | Depreciación tributaria, doble libro, bienes de menor cuantía | AF-001 | Listo para diseñar | Entidades y doble libro (contable y tributario) poco desarrollados |
| Planilla | RMV, regímenes, gratificaciones, CTS, vacaciones, quinta, liquidación, aportes, PLAME, AFPnet | LAB-001 a 006 | Listo para programar | T-Registro y boleta de pago digital |
| Libros electrónicos | SIRE y PLE (diario, mayor, caja, inventarios, activos, kardex) | ACC-001, 004, 005 | Listo para programar | Texto de la tabla 13 tras la RS 042-2018 (el resto del Anexo 3 ya está en local) |
| Datos de referencia | Catálogos SUNAT, padrón RUC, agentes, ubigeo, dígito del RUC | REF-001 | Incompleto | Padrón RUC (REF-002) y ubigeo (REF-003) |
| Tesorería | Tipo de cambio SBS, detracciones en el Banco de la Nación, pagos masivos, ITF, CCI | TRE-001, TRE-002 | Incompleto (TC y detracciones, listos para programar) | Formatos de bancos e ITF (TRE-003) y CCI (TRE-004) |
| Compras | Crédito fiscal, anotación en el registro de compras, bancarización, detracción | TAX-003, TAX-001, ACC-004 | Listo para diseñar | Norma que activa el D. Leg. 1669 |
| Contabilidad | PCGE, asientos tipo, diferencia de cambio, cierre, declaración anual, participación | ACC-002, ACC-003 | Listo para diseñar | Revisión contable del borrador de equivalencias 2019 → 2026 (`reference-data/pcge/`, DEC-008) |
| Inventarios | Kardex según UIT, valuación, mermas y desmedros | ACC-001, ACC-005, INV-002 | Incompleto | Kárdex (INV-001) y costeo de importaciones (IMP-001) |
| Guía de remisión (GRE) | Guía electrónica de remitente y transportista | — | Sin investigar | Ficha completa (PE-GRE-001) |
| Datos personales | Ley 29733: registro de bancos de datos, seguridad, plazos | — | Sin investigar | Ficha completa (PE-DAT-001) |

---

## 5. Calendario regulatorio que el diseño debe absorber

| Fecha | Cambio | Ficha |
|---|---|---|
| 1-1-2027 | Cambios CPE de la RS 048-2026 (DOAE, penalidades, lotes de 1 000, nuevos plazos) | CPE-001 |
| 1-1-2027 | IGV MYPE de restaurantes y hoteles: 12 % (15 % con IPM) | TAX-011 |
| 1-1-2027 | Prima del seguro AFP baja de 1,37 % a 1,12 % (hasta el 31-12-2028) | LAB-003 |
| 1-4-2027 | Designación de nuevos emisores (RS 048-2026) | CPE-001 |
| Hasta 14-5-2027 | Ventana de cambio de comisión AFP flujo → saldo; aplica desde junio de 2027 | LAB-003 |
| 1-6-2027 | Nueva administradora para afiliados nuevos (octava licitación) | LAB-003 |
| 1.er semestre 2027 | RMV a S/ 1 300 (requiere un D.S. aún no publicado) | LAB-001 |
| Por definir | Reforma de detracciones y retenciones (anunciada en septiembre de 2026, sin norma) | TAX-001 |
| Por definir | RS que activa la nueva anotación del crédito fiscal (D. Leg. 1669) | TAX-003 |
| Por definir | Reglamento de la Ley 32353 (nueva Ley MYPE) | LAB-004 |
| 1-1-2028 | PCGE 2026 obligatorio | ACC-002 |

La vigilancia de estos cambios se registra en `regulations/changelog.md`. Próxima revisión: semana del 11-12-2026.

---

## 6. Opciones de plataforma

| Opción | Resumen | A favor | En contra |
|---|---|---|---|
| **A. Odoo Community + módulos peruanos propios** | La base (contabilidad, inventario, permisos, multiempresa) ya está; se construye CPE, SIRE, PLE y lo que falta | Menos núcleo que construir; lo que Odoo no cubre es justo nuestro diferencial | Se compite con el Enterprise del propio Odoo; Python y ORM de Odoo fuera del stack actual; LGPL-3 requiere revisión |
| **B. Implementar Odoo Enterprise + extensiones** | Se vende la implementación y los módulos que faltan | Menor riesgo de certificación | Licencia por usuario (sin cifra con fuente); código no auditable; margen de servicio, no de producto |
| **C. Producto propio con Greenter (MIT) u OpenUBL (Apache-2.0)** | Control total del modelo con vigencia desde el día uno | Licencias sin fricción; Greenter es PHP | Hay que construir todo el núcleo contable: el camino más largo |
| D. Desde cero, incluida la firma | — | — | Reimplementa lo que ya resuelven librerías maduras. Descartada |

Las opciones A, B y C pueden delegar el envío de CPE a un OSE o PSE con API (costo recurrente por cliente).

**Recomendación:** empezar por el **núcleo de cumplimiento** de la sección 3, que sirve con A, B o C, y decidir la base con un cliente piloto concreto. Detalle en `research/auditorias/preparacion-tecnica.md`.

---

## 7. Ruta por fases

| Fase | Qué se hace | Entregables | Depende de |
|---|---|---|---|
| **0. Decisiones** | Sagar define cliente piloto, plataforma, contador aliado, canal de emisión y horas | Acta de decisiones | — |
| **1. Validación** | El contador revisa las 26 fichas, empezando por CPE, TAX y LAB, y resuelve las preguntas abiertas | Fichas en estado `validada` | Fase 0 (contador) |
| **2. Producto** | Mapa de procesos del cliente piloto; backlog del MVP (10–20 historias que citan fichas); qué queda fuera | Visión, backlog, `docs/alcance-mvp.md` | Fase 0 |
| **3. Datos de referencia** | Carpeta `reference-data/` con parámetros con vigencia, catálogos y padrones de ejemplo | Datos versionados con norma | Descargas manuales (sección 9) |
| **4. Arquitectura** | 8 ADR: plataforma, modelo de vigencia, multiempresa, motor de reglas, colas, canal CPE, custodia de certificados y credenciales SOL, ingesta de datos | ADR + diagrama de contexto + modelo lógico v0 | Fases 0 y 2 |
| **5. Calidad** | Los casos de prueba de las fichas, pasados a fixtures ejecutables con datos sintéticos | Suite de pruebas regulatorias | Fases 1 y 3 |
| **6. Prueba técnica** | Emitir una factura y un resumen en el ambiente beta de SUNAT con la librería elegida | Informe de la prueba | Fase 4 |
| **7. Primer incremento** | Núcleo de parámetros y catálogos + tasa de IGV por fecha y empresa + TXT de detracciones | Código con pruebas en verde, revisado por el contador | Fases 3 a 6 |
| **8. MVP** | CPE completo con cola y validación local → SIRE ventas y compras → liquidación mensual (621) → planilla | Incrementos por módulo | Fase 7 |

**El cuello de botella son las decisiones de la fase 0 y el contador de la fase 1, no el código.**

---

## 8. Riesgos

| Riesgo | Mitigación |
|---|---|
| Cambio normativo constante (en 2027 cambian al menos 10 parámetros o reglas) | Parámetros con vigencia, vigilancia semanal y fichas con fecha de verificación |
| Fichas no validadas por un especialista | Fase 1 obligatoria antes de codificar cálculos |
| Fuentes oficiales tras protección anti-bot (Cloudflare en cpe.sunat, Incapsula en SBS y MEF) | Descarga manual registrada en `sources/urls-manual.txt` |
| Dependencia de una librería CPE (Greenter en transición a v6, OpenUBL en alfa) | Adaptador propio sobre la librería; fijar versiones |
| GRE sin ambiente de pruebas | Simulador propio o prueba con un contribuyente real |
| Resistencia del contador o de los usuarios (patrón de las tesis) | Involucrar al contador desde la fase 1; capacitación; despliegue por fases |
| Datos personales de trabajadores y clientes | Diseño conforme a la Ley 29733; datos sintéticos en todas las pruebas |

---

## 9. Lo que falta

**Temas sin ficha**, en orden de prioridad para un MVP (IDs y prioridad en `docs/registro-fichas.md`):
1. GRE completa (PE-GRE-001).
2. Bancarización en cuentas por pagar (PE-TAX-014) y pagos masivos por banco (PE-TRE-003).
3. Padrón RUC local (PE-REF-002).
4. Ley 29733 aplicada al ERP (PE-DAT-001).
5. Percepciones en venta interna e importación (PE-TAX-013).
6. Kárdex (PE-INV-001) y costeo de importaciones (PE-IMP-001).
7. T-Registro y boleta de pago digital (PE-LAB-007).

**Descargas manuales pendientes** (`sources/urls-manual.txt`):
- Las guías UBL (aportan poco: manda el Excel de validaciones, que ya está en local).
- El manual de GRE y el Excel de validaciones GRE.
- Las tablas de la SBS.
- El ubigeo del INEI.
- El reglamento del RMT.

Ya obtenidos el 2026-12-08: Excel de validaciones CPE (v25-11-2026), PCGE 2019, Anexo 3 del PLE y anexo de la RSNATI 039-2023.

**Puntos [NV] más sensibles:**
- La RS que activa el D. Leg. 1669.
- Tasa vigente del ICBPER.
- Texto de la tabla 13 del PLE tras la RS 042-2018.

Resueltos el 2026-12-08: tolerancias de redondeo del CPE (± 1,00), tablas 5, 6, 10, 12 y 14 del PLE, y la tabla de equivalencias PCGE (borrador en `reference-data/pcge/`, pendiente del contador). Cada ficha lista los suyos en "Preguntas abiertas".

---

## 10. Decisiones para Sagar

Las decisiones, con responsable y lo que bloquean, están en [`docs/decisiones/backlog-decisiones.md`](docs/decisiones/backlog-decisiones.md). Las de Sagar:

1. Cliente piloto o segmento (DEC-001).
2. Plataforma: A, B o C (DEC-002).
3. Canal de emisión de CPE: directo, OSE o PSE (DEC-003).
4. Contador aliado y horas de validación (DEC-004).
5. Alcance del MVP, incluidos los procesos genéricos (DEC-005).
6. Repositorio de código y qué no se versiona (DEC-006).

---

## Índice de fichas

| Dominio | Fichas |
|---|---|
| Facturación electrónica | [PE-CPE-001](knowledge/electronic-invoicing/PE-CPE-001-cambios-2027-rs048.md) cambios 2027 · [PE-CPE-002](knowledge/electronic-invoicing/PE-CPE-002-factura-boleta-vigente.md) factura y boleta · [PE-CPE-003](knowledge/electronic-invoicing/PE-CPE-003-notas-baja-y-resumen.md) notas, baja y resumen · [PE-CPE-004](knowledge/electronic-invoicing/PE-CPE-004-canales-emision-ose-pse.md) canales OSE/PSE |
| Tributación | [PE-TAX-001](knowledge/taxation/PE-TAX-001-detracciones-calculo.md) detracciones · [PE-TAX-002](knowledge/taxation/PE-TAX-002-retenciones-igv.md) retenciones · [PE-TAX-003](knowledge/taxation/PE-TAX-003-liquidacion-mensual-igv-renta.md) liquidación mensual · [PE-TAX-010](knowledge/taxation/PE-TAX-010-regimenes-y-pagos-a-cuenta.md) regímenes · [PE-TAX-011](knowledge/taxation/PE-TAX-011-igv-mype-restaurantes-hoteles.md) IGV MYPE · [PE-TAX-012](knowledge/taxation/PE-TAX-012-percepciones-entidades-exceptuadas.md) percepciones |
| Contabilidad y libros | [PE-ACC-001](knowledge/accounting/PE-ACC-001-libros-obligatorios-y-sire.md) libros por tramo · [PE-ACC-002](knowledge/accounting/PE-ACC-002-pcge-estructura-y-dinamica.md) PCGE y asientos · [PE-ACC-003](knowledge/accounting/PE-ACC-003-cierre-y-declaracion-anual.md) cierre y DJ anual · [PE-ACC-004](knowledge/accounting/PE-ACC-004-sire-api-rvie-rce.md) SIRE API · [PE-ACC-005](knowledge/accounting/PE-ACC-005-ple-formatos-y-tablas.md) PLE |
| Tesorería | [PE-TRE-001](knowledge/treasury/PE-TRE-001-tipo-de-cambio-sbs-bcrp.md) tipo de cambio · [PE-TRE-002](knowledge/treasury/PE-TRE-002-detracciones-pago-masivo.md) pago masivo de detracciones |
| Planilla | [PE-LAB-001](knowledge/payroll/PE-LAB-001-rmv-y-conceptos-derivados.md) RMV · [PE-LAB-002](knowledge/payroll/PE-LAB-002-plame-y-afpnet-archivos.md) PLAME y AFPnet · [PE-LAB-003](knowledge/payroll/PE-LAB-003-aportes-afp-onp-essalud.md) aportes · [PE-LAB-004](knowledge/payroll/PE-LAB-004-regimenes-laborales.md) regímenes · [PE-LAB-005](knowledge/payroll/PE-LAB-005-gratificaciones-cts-vacaciones.md) gratificaciones, CTS y vacaciones · [PE-LAB-006](knowledge/payroll/PE-LAB-006-quinta-categoria-y-liquidacion.md) quinta y liquidación |
| Inventario y activos | [PE-INV-002](knowledge/inventory/PE-INV-002-mermas-y-desmedros.md) mermas y desmedros · [PE-AF-001](knowledge/fixed-assets/PE-AF-001-depreciacion-tributaria.md) depreciación |
| Referencia | [PE-REF-001](knowledge/reference-data/PE-REF-001-catalogos-y-padrones.md) catálogos, padrones y RUC |

**Documentos de apoyo:**
- [Plan de investigación](plan-investigacion-erp-peru.md).
- [Informe de mercado](research/informes/conocimiento-erp-mercado-peruano/informe.md).
- [Vigilancia normativa](regulations/changelog.md).
- [Auditorías de las fichas](research/auditorias/) (las del 2026-12-04 son históricas).
- [Registro de fichas](docs/registro-fichas.md), [matriz de módulos](docs/matriz-modulos.md) y [decisiones](docs/decisiones/backlog-decisiones.md).
- Tesis y benchmark en `research/`.
