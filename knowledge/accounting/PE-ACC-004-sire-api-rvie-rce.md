---
id: PE-ACC-004
titulo: SIRE — flujo técnico del RVIE y del RCE por API (autenticación, propuesta, reemplazo, preliminar, ajustes, generación y estructuras)
dominio: contabilidad
modulos: [ventas, compras, contabilidad, integraciones]
normas:
  - RS 000112-2021/SUNAT y Anexos 1–5 (RVIE)
  - RS 000040-2022/SUNAT y su Anexo (RCE; arts. 7.3, 8.3, 8-A, 9-A; Anexos 8, 9, 10, 11)
  - Manual de Servicios Web API SIRE Ventas v32 (30-09-2026)
  - Manual de Servicios Web API SIRE Compras v29 (30-09-2026)
vigente_desde: 2022-10-01   # RCE y generación conjunta desde el período octubre de 2022 (RS 040-2022, art. 8.3)
vigente_hasta: null
fecha_verificacion: 2026-12-08
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/sire-ple/sire-manual-api-ventas-v32.pdf (texto: sources/texto/sire-manual-api-ventas-v32.txt)
  - sources/oficial/sire-ple/sire-manual-api-compras-v29.pdf (texto: sources/texto/sire-manual-api-compras-v29.txt)
  - sources/oficial/rs-112-2021-anexo.pdf (texto: sources/texto/rs-112-2021-anexo.txt)
  - sources/oficial/rs-040-2022.pdf (texto: sources/texto/rs-040-2022.txt)
  - sources/oficial/sire-ple/rs-040-2022-anexo.pdf (texto: sources/texto/rs-040-2022-anexo.txt)
  - sources/oficial/rs-000047-2026.pdf (texto: sources/texto/rs-000047-2026.txt)
  - sources/oficial/rsnati-000039-2023.pdf y anexo-rsnati-000039-2023.pdf (texto: sources/texto/rsnati-000039-2023.txt y anexo-rsnati-000039-2023.txt)
---

Quién está obligado y desde qué período: ver [[PE-ACC-001]]. Esta ficha cubre solo el mecanismo técnico. Formatos del PLE que siguen vigentes para los demás libros: ver [[PE-ACC-005]]. Catálogos y padrones usados en las validaciones: ver [[PE-REF-001]].

## Definición funcional

El SIRE pone a disposición del generador una **propuesta** mensual del Registro de Ventas e Ingresos Electrónico (RVIE) y del Registro de Compras Electrónico (RCE), armada con los CPE y declaraciones que SUNAT ya tiene. El generador la **acepta**, la **complementa** o la **reemplaza**. Con eso obtiene un **preliminar**, lo registra y luego **genera** el registro. Las correcciones de períodos ya generados van como **ajustes posteriores** (RS 040-2022, arts. 8-A y 9-A; Manual Ventas v32, §2–3).

El ERP no "presenta" un libro como en el PLE: concilia su registro con la propuesta de SUNAT y envía diferencias o un reemplazo completo.

## Ámbito y condiciones

| Paso | Regla | Fuente |
|---|---|---|
| Propuesta RCE disponible | Desde el **2.º día calendario** de cada mes; se actualiza a diario con lo recibido el día anterior | RS 040-2022, art. 8-A.1.1 |
| Preliminar RCE | Desde el **8.º día calendario del mes siguiente** al período (10.º si la propuesta es de un emisor de recibos de servicios públicos del SEE-empresas supervisadas) | RS 040-2022, art. 8-A.2.1 |
| Generación del RVIE y RCE | **Conjunta**, después de tener ambos preliminares, y **solo por SUNAT Operaciones en Línea** (opción "Generación de registros") | RS 040-2022, arts. 6 b), 8.3 |
| Constancia | Al generar se deposita en el buzón SOL una constancia por cada registro con fecha, hora, RUC, período, nombre de archivo(s), cantidad de documentos y firma digital de SUNAT | RS 040-2022, art. 8.3 |
| Acceso por API | Por "servicio web API SUNAT" con credenciales y clave SOL; especificaciones en el Anexo 6 | RS 040-2022, art. 7.3 b) y c) |
| Propuesta RVIE: tipo de cambio | Venta SBS de la fecha de emisión; para el tipo 14, fecha de vencimiento; para NC/ND, fecha del documento modificado | RS 112-2021, Anexo 2, nota 3 |
| Plazos de la propuesta y preliminar RVIE | No releídos (art. 8 de la RS 112-2021 no está en local) | **[NV]** |

**Consecuencia para el ERP:** la API llega hasta el **preliminar registrado** (servicio "registrar preliminar"). El último clic, "Generar registro", lo hace una persona en SUNAT Operaciones en Línea (Manual Ventas v32, §5.9: "pueda continuar con la Generación en el portal WEB de SUNAT"; RS 040-2022, art. 8.3).

## Excepciones

- **RCE — exclusión de documentos:** se pueden excluir documentos de la propuesta, **salvo notas de crédito** (RS 040-2022, art. 8-A.2.1 a) ii) y b) iii)). El Manual Ventas v32 tiene un servicio 5.10 "exclusión definitiva de notas de crédito y facturas" para el RVIE; su alcance exacto no se leyó. **[NV]**
- **No domiciliados (RCE):** van en un archivo aparte (Anexo 9, libro 080500); la propuesta nunca los incluye (art. 8-A.1.1 d)).
- **Tipo de cambio ausente:** si SBS no publica la moneda, la propuesta lo deja vacío y el generador lo completa (RS 112-2021, Anexo 2, nota 1; RCE: archivo RCETCA, Anexo 10).
- **Contribuyente en baja definitiva:** solo puede actualizar períodos en que estuvo activo o suspendido; si ya generó, solo ajustes posteriores (Manual Ventas v32, §2, funcionalidades 2 y 3).
- **Suspensión temporal:** no se anotan operaciones del RVIE durante la suspensión; en el RCE sí (RS 040-2022, art. 11.1 a)).
- **IGV de no domiciliados y de liquidaciones de compra (RS 000047-2026, desde el 1-7-2026):** el pago y la compensación de ese IGV se vinculan al comprobante u operación, para que la **propuesta del RCE** traiga ese dato y el generador no tenga que completarlo (art. 2). Rige desde el período julio de 2026 para el art. 7.2 y el art. 8, y para los pagos o compensaciones hechos desde el 1-7-2026 (Única DCF). El ERP debe dejar de completar a mano esos campos desde julio de 2026 y conciliarlos con lo que propone SUNAT.
- **Régimen sin sanción:** la RSNATI 000041-2026-SUNAT/700000 (28-8-2026) extiende la facultad de no sancionar las infracciones del art. 175 num. 2 y 10 del Código Tributario a los períodos de agosto de 2026 a enero de 2027, si se cumplen los supuestos del anexo de la RSNATI 000039-2023-SUNAT/700000. **Plazo para subsanar** la generación del RVIE y el RCE o hacer los ajustes: **hasta el 28-2-2027** (`sources/texto/rsnati-000041-2026.txt`). El ERP no debe tratar ese plazo como permanente: guardarlo como parámetro con vigencia.
  - **Qué dice el anexo** (`sources/texto/anexo-rsnati-000039-2023.txt`): solo cubre el art. 175 **num. 2** (llevar el registro sin observar forma y condiciones; incluye no haber cerrado el registro del SLE-PLE o SLE-Portal del período anterior al inicio de la obligación) y **num. 10** (no anotar dentro del plazo máximo de atraso o anotar por montos inferiores). No cubre los arts. 174, 176 ni 177. Condición en ambos: haber generado el registro o hecho el ajuste en el SIRE por esos períodos dentro del plazo. Supuesto 1: Módulo RVIE, nov-2021 a jun-2023 (vencido el 30-4-2024). Supuesto 2: SIRE, por obligación o afiliación, desde jul-2023. Lo ya pagado no se devuelve (art. 2 de la resolución).
  - **Ampliaciones del supuesto 2** (todas en `https://www.sunat.gob.pe/legislacion/superAdjunta/rsnati/`): 005-2024 (ene–mar 2024, plazo 30-4-2024); 017-2024 (abr–jul 2024, 31-8-2024); 028-2024 (ago–dic 2024, 31-1-2025); 003-2025 (ene–jun 2025, 31-7-2025); 032-2025 (jul–dic 2025, 31-1-2026); 005-2026 (obligados a dic-2025: ene–mar 2026, 30-4-2026; nuevos obligados desde ene-2026: ene–may 2026, 30-6-2026); 019-2026 (abr–may 2026, 30-6-2026); 032-2026 (jun–jul 2026, 31-8-2026); 041-2026 (ago-2026 a ene-2027, 28-2-2027). Hasta la RSNATI 053-2026 no hay otra sobre el SIRE. Fuente: notas de investigación con los PDF oficiales; solo la 039 y la 041 están en local.
  - Modelo: `tramo_no_sancion(norma, infraccion, grupo_sujetos, periodo_desde, periodo_hasta, plazo_subsanacion)`. **[NV]** Si cada prórroga alcanza también a períodos de tramos anteriores; confirmarlo antes de que el ERP calcule riesgo de multa.
- **Validaciones del RCE sobre crédito fiscal** (aplicativo SIRE 3.41.0, 21-9-2026, y 3.42.0, 5-10-2026; `sources/texto/sire-control-cambios.txt`): 818 y 819 (errores) cuando el comprobante, o el que modifica la nota, no da derecho a crédito fiscal: los importes de los campos 15 a 25 van en los campos de libre utilización. 390 y 391 (alertas) cuando el tipo de comprobante *podría* no dar derecho. El ERP debe aplicar la misma regla al armar el reemplazo o los ajustes. Que la API aplique las mismas validaciones que el aplicativo: **[INFERENCIA]**.
- **Ajustes de períodos anteriores al SIRE:** tienen archivos propios (código de oportunidad 04 formato general y 05 simplificado) (RS 112-2021, tabla 6; RS 040-2022, tabla 13).

## Fórmulas y parámetros (con vigencia)

### Autenticación (OAuth2, grant "password")

Fuente: Manual Ventas v32, §I.1 y §5.1; Manual Compras v29, §5.1.

1. En SUNAT Operaciones en Línea: **Empresas → Credenciales de API SUNAT → Gestión Credenciales de API SUNAT**. Registrar la aplicación (nombre ≤ 50, URL ≤ 260), marcar la URI **"MIGE RCE y RVIE - SIRE"** y alcance **Desktop**. SUNAT entrega `client_id` y `client_secret`.
2. Token:

```
POST https://api-seguridad.sunat.gob.pe/v1/clientessol/{client_id}/oauth2/token/
Content-Type: application/x-www-form-urlencoded

grant_type=password
scope=https://api-sire.sunat.gob.pe
client_id={client_id}
client_secret={client_secret}
username={RUC}{USUARIO_SOL}        # RUC y usuario concatenados (el manual escribe "{RUC} {USUARIO}")
password={CLAVE_SOL}
```

3. Las llamadas a `https://api-sire.sunat.gob.pe/v1/contribuyente/migeigv/libros/...` llevan `Authorization: Bearer {token}`.

- Vigencia del token: el manual no la indica. **[NV]** Tratarla como dato de la respuesta (`expires_in`) **[INFERENCIA]**.
- Separador entre RUC y usuario: el manual muestra un espacio en la plantilla; la convención usada en la práctica es concatenar sin espacio. **[NV]**
- El manual prohíbe consumir la API desde un **cliente web** (error CORS) y pide que los clientes **TUS** (carga reanudable) se desarrollen en **Java**; trae un cliente de ejemplo (Manual Ventas v32, §5 "Importante" y Anexo VI). Que la restricción de lenguaje sea técnica o solo una recomendación: **[NV]**. Diseño sugerido: un microservicio backend con cliente TUS (Java o una librería TUS compatible) **[INFERENCIA]**.
- Las credenciales SOL y el `client_secret` son secretos del cliente final: guardarlos cifrados y por empresa **[INFERENCIA]**.

### Códigos de libro (parámetro `codLibro`)

| Código | Libro | Fuente |
|---|---|---|
| 140000 | RVIE (API) | Manual Ventas v32, §5.2 |
| 080000 | RCE (API) | Manual Compras v29, §5.3 |
| 140400 | RVIE (nombre de archivo, formato 14.4) | RS 112-2021, tabla 6 |
| 080400 | RCE (nombre de archivo, formato 8.4) | RS 040-2022, tabla 13 |
| 080500 | RCE no domiciliados (formato 8.5) | RS 040-2022, tabla 13 |

### Servicios principales del RVIE (Manual Ventas v32, §5)

| Servicio | Método y ruta (base `https://api-sire.sunat.gob.pe/v1/contribuyente/migeigv/libros`) | Respuesta |
|---|---|---|
| 5.2 Períodos habilitados | `GET /rvierce/padron/web/omisos/140000/periodos` | Ejercicios y períodos con estado |
| 5.18 Descargar propuesta | `GET /rvie/propuesta/web/propuesta/{AAAAMM}/exportapropuesta?codTipoArchivo=0` (0 txt, 1 xls; filtros opcionales por monto, fecha, RUC adquirente, CAR, tipo CP, inconsistencia) | `numTicket` |
| 5.8 Aceptar propuesta | `POST /rvie/propuesta/web/propuesta/{AAAAMM}/aceptapropuesta` | `numTicket` |
| 5.3 Reemplazar propuesta | Carga TUS a `/rvierce/receptorpropuesta/web/propuesta/upload` con metadatos `codProceso=3`, `codLibro=140000`, `codOrigenEnvio=2`, `codTipoCorrelativo=01`, `perTributario`, `nomArchivoImportacion` | `numTicket` |
| 5.4 Complementar propuesta (CP físicos) | Igual que 5.3 con `codProceso=1` y nombre `RUC-CPF-AAAAMM-NN` | `numTicket` |
| 5.5 Importar CP en preliminar | Carga TUS (requiere haber reemplazado) | `numTicket` |
| 5.6 / 5.7 Ajustes posteriores / de períodos anteriores | Carga TUS | `numTicket` |
| 5.9 Registrar preliminar | `POST /rvierce/gestionlibro/web/registroslibros/{AAAAMM}/registrapreliminar` | Vacío (terminó) o `numTicket` (esperar estado 06) |
| 5.16 Estado de tickets | `GET /rvierce/gestionprocesosmasivos/web/masivo/consultaestadotickets?perIni=&perFin=&page=&perPage=&numTicket=` | Estado y lista `archivoReporte` |
| 5.17 Descargar archivo | `GET /rvierce/gestionprocesosmasivos/web/masivo/archivoreporte?nomArchivoReporte=&codTipoArchivoReporte=&perTributario=&codProceso=&numTicket=&codLibro=` | ZIP |

El RCE tiene servicios equivalentes con más operaciones: no domiciliados (5.5, `codProceso=56`), datos complementarios (5.6), incluir/excluir (5.8), tipo de cambio (5.10), reintegro de crédito fiscal (5.11), crédito fiscal especial (5.12), **coeficiente de prorrata** (5.13), consulta FV0621 (5.14), y el reemplazo usa `codProceso=61` (Manual Compras v29, índice y §5.3).

### Tickets y archivos

- Formato del ticket: `AAAA` + 2 dígitos de tipo de correlativo + 8 dígitos de correlativo (Manual Ventas v32, §5.3).
- Tipo de correlativo (Anexo II): 01 envíos masivos, 02 operación de generación RVIE, 03 solicitud de generación de archivo, 04 carga de archivo de comparación.
- Estados (Anexo III): **01** cargado, **02** validando, **03** procesado con errores, **04** procesado sin errores, **05** en proceso, **06** terminado.
- Indicador de proceso (`codProceso`, Anexo I): 97 códigos. Los más usados: 1 importar CP-propuesta, 2 aceptar propuesta, 3 reemplazo (RVIE), 4 importar CP-preliminar, 6 ajustes posteriores, 10 exportar propuesta, 12 exportar preliminar, 39 aceptar propuesta sin movimiento, 40 carga de tipo de cambio, 56 carga no domiciliados, 61 reemplazo (RCE).
- Extensión a descargar (Anexo IV): 0 txt, 1 excel, 2 csv.
- Cargas: **ZIP** que contiene el TXT; máximo **6 GB** comprimido; no se acepta un nombre ya enviado (errores 1348, 1346, 1024 del Manual Ventas v32, §5.3).
- Las descargas son **asíncronas**: el servicio devuelve un ticket; se consulta 5.16 hasta estado 06 (o 04) y luego se baja con 5.17 el archivo "zipeado y particionado" (Manual Ventas v32, §5.17).

### Reglas de los TXT

| Regla | Valor | Fuente |
|---|---|---|
| Separador | `|` (palote) | RS 112-2021 tabla 5; RS 040-2022 tabla 12 |
| Monto negativo | `- #.##` | Ídem |
| Texto | Sin `|`, `/`, `\` | Ídem |
| Fecha | Igual (RVIE) o menor o igual (RCE) al período | Ídem |
| RUC | 11 dígitos, longitud fija, **valida módulo 11** | Ídem, "Reglas de tipo y número de documento" |
| Comprobante anulado, con baja o rechazado | Importes en 0.00 | RS 112-2021, Anexo 2, nota 4 |
| Campos de libre utilización | Si no se usan, no van ni los datos ni los palotes | RS 112-2021 Anexo 2; RS 040-2022 Anexo 8 |

### Estructura de campos (texto de las resoluciones; puede haber cambios posteriores en los manuales)

| Archivo | Campos | Fuente |
|---|---|---|
| Propuesta RVIE (lo que baja de SUNAT) | 1–40 + CLU 41–57. Los campos 34–40 (tipo de nota, estado, valor op. gratuitas, tipo de operación, inconsistencias, uso SUNAT) son informativos | RS 112-2021, Anexo 2 |
| Complemento de la propuesta RVIE | Campos 1–33 + 41–57 = **51 campos** | RS 112-2021, Anexo 2, nota 7 |
| Reemplazo RVIE | Campos 1–33 (+ CLU) | RS 112-2021, Anexo 3 |
| Propuesta RCE | 1–41 + CLU 42–80. Los campos 38–41 (detracción, tipo de nota, estado, inconsistencias) no forman parte del RCE | RS 040-2022, Anexo 8 |
| Complemento de la propuesta RCE | Campos 1–37 + 42–80 = **76 campos** | RS 040-2022, Anexo 8, nota 8 |
| Reemplazo RCE | Campos 1–37 + CLU 42–80 | RS 040-2022, Anexo 11 |
| No domiciliados RCE | 1–35 + CLU 36–45 | RS 040-2022, Anexo 9 |

Campos clave del RVIE (RS 112-2021, Anexo 2): 1 RUC, 2 razón social, 3 período, 4 CAR, 5 fecha de emisión, 6 vencimiento/pago, 7 tipo CP (tabla 3), 8 serie, 9 número, 10 número final (rango), 11–13 tipo/número/nombre del cliente, 14 valor facturado de exportación, 15 BI gravada, 16 descuento BI, 17 IGV/IPM, 18 descuento IGV, 19 exonerado, 20 inafecto, 21 ISC, 22–23 BI y IVAP, 24 ICBPER, 25 otros tributos, 26 total, 27 moneda, 28 tipo de cambio, 29–32 documento modificado, 33 identificación del contrato (operadores).

Campos clave del RCE (RS 040-2022, Anexo 8): 15–16 BI e IGV destinados a operaciones gravadas (DG), 17–18 a gravadas y no gravadas (DGNG), 19–20 a no gravadas (DNG), 21 adquisiciones no gravadas, 22 ISC, 23 ICBPER, 24 otros, 25 total, 26 moneda, 27 tipo de cambio, 28–32 documento modificado y DAM/DSI, 33 clasificación de bienes y servicios, 34–35 contrato y % de participación, 36 IMB, 37 CAR original / indicador de inclusión o exclusión.

### CAR (Código de Anotación de Registro)

`RUC emisor (11) + tipo CP (2) + serie (4) + número (10)` = 27 caracteres; se rellena con ceros a la izquierda y se trunca por la izquierda si sobra (RS 112-2021, tabla 7; RS 040-2022, Anexo 7). El Anexo 2 del RVIE le da longitud 29 al campo 4. **Conflicto sin resolver [NV]**: tomar 27 para construir y aceptar hasta 29 al leer **[INFERENCIA]**.

El CAR también se lleva al **Libro Diario** (formato 5.1, campo 20) cuando el asiento no es consolidado: así se enlaza el asiento con el registro ([[PE-ACC-005]]; RS 112-2021, Anexos A y B).

### Nombres de archivo

`LE RRRRRRRRRRR AAAA MM 00 LLLLLL CC O I M G [NN].TXT`

| Pos. | Valor | Significado |
|---|---|---|
| 1–2 | LE | Fijo |
| 3–13 | RUC | Generador |
| 14–17 | AAAA | Año |
| 18–19 | MM | Mes |
| 20–21 | 00 | Día (siempre 00 en RVIE/RCE) |
| 22–27 | 140400 / 080400 / 080500 | Libro |
| 28–29 | CC | 00 no domiciliados; 01 acepta; 02 reemplaza; 03 ajustes posteriores; 04 ajustes de períodos anteriores al SIRE (general); 05 ídem (simplificado); 06 ídem no domiciliados (solo RCE) |
| 30 | O | 0 cierre por baja de RUC; 1 operativa; 2 cierre del libro por no estar obligado |
| 31 | I | 1 con información; 0 sin información |
| 32 | M | 1 soles; 2 dólares |
| 33 | G | **2** = generado por el SIRE (en el PLE es 1) |
| 34–35 | NN | Correlativo, solo en ajustes posteriores |

Fuente: RS 112-2021, tabla 6; RS 040-2022, tabla 13.

Archivos de complemento (sin prefijo LE): `RUC-CPF-AAAAMM-NN.txt` (RVIE, comprobantes físicos), `RUC-CP-AAAAMM-NN.txt` (RCE), `RUC-RCECOM-AAAAMM-NN.txt` (datos complementarios), `RUC-RCEINEX-AAAAMM-NN.txt` (incluir/excluir), `RUC-RCETCA-AAAAMM-NN.txt` (tipo de cambio) (RS 112-2021 tabla 6; RS 040-2022 tabla 13.2–13.3).

En la API el ZIP lleva el mismo nombre base que el TXT, con extensión `.zip` (ejemplos codificados en base64 del Manual Ventas v32, §5.3–5.4) **[INFERENCIA]**.

## Diferencias con el PLE

| Aspecto | PLE (formatos 14.1 y 8.1) | SIRE (14.4 y 8.4/8.5) |
|---|---|---|
| Origen de los datos | El contribuyente arma todo el libro | SUNAT propone; el contribuyente acepta, complementa o reemplaza |
| Herramienta | Programa de Libros Electrónicos (escritorio) que valida el TXT y envía | Portal SOL, aplicativo SIRE o API REST con tickets |
| Nombre | `...140100...`, `...080100...`; posición 33 = 1 | `...140400...`, `...080400...`, `...080500...`; posición 33 = 2 |
| Clave de enlace | CUO del software contable (campo 2) | CAR generado por SUNAT a partir del comprobante |
| Campos | 14.1: 35 + CLU 36–70; 8.1: 42 + CLU 43–84 (texto de la RS 108-2020) | RVIE: 51 al complementar; RCE: 76 al complementar |
| Estado de la operación | Campo de estado (1, 8, 9, etc.) en el propio registro | Período y ajustes posteriores con archivos y correlativo NN propios |
| Generación | Constancia del PLE por cada libro | Generación conjunta RVIE + RCE en SOL |
| Uso en 2026 | Ya no se admite para RVIE/RCE desde el período octubre de 2026 ([[PE-ACC-001]]) | Obligatorio |

Fuentes: RS 108-2020, Anexo II (8.1, 14.1); RS 112-2021, Anexos A, B, tabla 6; RS 040-2022, tabla 13.

## Entidades y estados

- `SirePeriodo` (empresa, libro 140000/080000, período, estado SUNAT del período, estado local).
- Estados locales sugeridos **[INFERENCIA]**: `propuesta_descargada → conciliada → (aceptada | complementada | reemplazada) → preliminar_registrado → generado_en_sol (manual) → constancia_recibida`, y `ajuste_posterior_enviado` con correlativo NN.
- `SireTicket` (numTicket, codProceso, estado 01–06, archivos de reporte, errores).
- `SireArchivo` (nombre LE…, hash, ZIP, período, CC, NN).
- `AnotacionRegistro` (CAR, CUO local, asiento del Diario, origen: propuesta / complemento / ajuste).

## Integraciones (mecanismo)

1. Token OAuth2 por empresa (caché hasta su vencimiento).
2. `GET` períodos habilitados.
3. Pedir la propuesta (ticket) → consultar ticket → bajar ZIP → descomprimir TXT.
4. Conciliar con las ventas y compras del ERP por CAR (RUC emisor + tipo + serie + número).
5. Según el resultado: aceptar, complementar (CPF o RCECOM/RCEINEX/RCETCA) o reemplazar (archivo LE…02…), siempre por TUS y con ticket.
6. Revisar el reporte de inconsistencias (ilustrativo, no forma parte del registro: RS 040-2022, art. 8-A.2.1).
7. Registrar el preliminar.
8. Avisar al usuario que debe generar en SOL; luego bajar la constancia y el registro generado (servicios 5.26 y 5.27) para archivarlos.

Reintentos: el TUS permite reanudar cargas; ante el error 1024 (nombre repetido) hay que cambiar el nombre o el correlativo **[INFERENCIA]**.

## Impacto contable (cuentas PCGE 2019 / 2026)

La API no genera asientos, pero condiciona el registro contable:

- **Crédito fiscal (cuenta 40111 IGV):** se ejerce en el período en que el comprobante se anota en el RCE. La anotación tardía mueve el crédito de período (estados de oportunidad del RCE y del PLE 8.1). Conciliar el saldo de la 40111 con la casilla de crédito del preliminar RCE.
- **Débito fiscal (40111 / 401111 según el plan de la empresa):** conciliar con las casillas 100–101 del RVIE (Anexo V del Manual Ventas v32).
- **Diferencia de cambio (676/776):** si se reemplaza el tipo de cambio propuesto, la diferencia con el registrado en el ERP debe explicarse.
- **Prorrata (RCE 5.13):** el coeficiente afecta la parte del IGV que va a costo o gasto.
- Enlace Diario ↔ registro mediante CAR en el campo 20 del formato 5.1 ([[PE-ACC-005]]).

Las subcuentas exactas por empresa dependen del plan; los códigos citados son del PCGE a nivel de cuenta. **[NV]** contra el PCGE 2026.

## Casos de prueba (datos sintéticos)

RUC sintético **20999999990** (dígito verificador 0 calculado con módulo 11, ver [[PE-REF-001]]; antes de usarlo en pruebas, confirmar que no exista en el padrón).

| # | Caso | Resultado esperado |
|---|---|---|
| 1 | Reemplazo RVIE octubre 2026, operativa, con datos, soles | `LE2099999999020261000140400021112.TXT` (33 caracteres) |
| 2 | Aceptación RVIE octubre 2026 | `LE2099999999020261000140400011112.TXT` |
| 3 | Primer ajuste posterior RVIE de octubre 2026 | `LE209999999902026100014040003111201.TXT` (35 caracteres) |
| 4 | Reemplazo RCE octubre 2026 | `LE2099999999020261000080400021112.TXT` |
| 5 | No domiciliados RCE octubre 2026 | `LE2099999999020261000080500001112.TXT` |
| 6 | RCE aceptado sin información | `LE2099999999020261000080400011012.TXT` (I = 0) |
| 7 | Complemento RVIE con boletas físicas, primer envío | `20999999990-CPF-202610-01.txt` dentro de un ZIP |
| 8 | Línea con `|` dentro de la razón social | Rechazar antes de enviar (regla de texto) |
| 9 | Factura anulada con baja comunicada | Importes 0.00 |
| 10 | CAR de la factura F001-123 emitida por 20999999990 | `20999999990` + `01` + `F001` + `0000000123` = `2099999999001F0010000000123` (27) |
| 11 | Ticket en estado 03 | Bajar reporte de errores y no registrar el preliminar |
| 12 | Registrar preliminar responde vacío | Proceso terminado; pedir al usuario la generación en SOL |
| 13 | Mismo nombre de archivo reenviado | Error 1024 esperado |
| 14 | Pedido de token | `grant_type=password`, `scope=https://api-sire.sunat.gob.pe`, `username` = RUC + usuario SOL (manual Ventas v32 §5.1). Con `client_credentials` debe fallar: no es el flujo del manual |
| 15 | Descarga de propuesta RVIE | Ruta con `exportapropuesta` (manual v32). `exportarpropuesta` no existe |
| 16 | Carga de archivo | Envío TUS con los bytes del ZIP y la metadata del manual; un formulario urlencoded sin archivo es incorrecto |
| 17 | Ticket que no termina en el primer intento | Consultar varias veces hasta un estado final (03 con errores, 04 o 06), con espera y reintento ante 429; una sola consulta es incorrecta |

## Preguntas abiertas para el especialista

- ¿Existe ya un servicio API para **generar** el registro, o sigue siendo solo por SOL? (Los manuales vigentes no lo muestran.)
- Plazos de la propuesta y del preliminar del RVIE (art. 8 de la RS 112-2021 vigente).
- Longitud del CAR: 27 (tabla 7) o 29 (campo 4 del Anexo 2).
- ¿Cambiaron los anexos de estructura después de 2022 (por ejemplo, la RS 000138-2023)? Esta ficha usa el texto de 2021–2022. La RS 000047-2026 ya está integrada en Excepciones.
- Resuelto el 2026-12-08: el "Manual del servicio API del RVIE v31_1" es la **versión anterior** del mismo manual. El control de cambios de ambos es idéntico hasta la v31 (28-9-2026). La v32 (30-9-2026) solo actualiza el servicio prerrequisito (alcance web a desktop). Rige la v32.
- Vigencia del token y límites de uso (tasa, tamaño de página).
