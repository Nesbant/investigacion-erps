---
id: PE-CPE-004
titulo: Canales de emisión (SEE-Del contribuyente, SEE-OSE, PSE) y servicios web de SUNAT — decisión de arquitectura del ERP
dominio: facturacion-electronica
modulos: [facturacion-electronica, ventas, compras, integraciones, seguridad]
normas:
  - RS 097-2012/SUNAT (SEE-Del contribuyente), anexo 6 (envío por servicio web) [NV: PDF escaneado; anexo 6 conocido solo a través de la RS 000048-2026]
  - RS 117-2017/SUNAT (SEE-OSE), arts. 1, 4 a 13 y 32; anexos B y C
  - RS 239-2018/SUNAT (uso obligatorio de SEE-OSE y/o SEE-SOL para PRICO y agentes)
  - RS 340-2017/SUNAT (proceso de pruebas del OSE ante nuevos documentos o requisitos)
  - RS 199-2015/SUNAT (Registro de PSE) [NV: no descargada]
  - DS 052-2008-PCM (Reglamento de la Ley de Firmas y Certificados Digitales), citado en la RS 117-2017, art. 1.17
vigente_desde: 2019-03-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A (canales, obligación de OSE, requisitos) / B (endpoints, métodos SOAP y credenciales de beta, de Greenter y Lycet)
estado: borrador
validado_por: null
fuente_local:
  - sources/texto/cpe-vigente-rs-117-2017.txt
  - sources/texto/cpe-vigente-rs-239-2018.txt
  - sources/texto/cpe-vigente-rs-340-2017.txt
  - sources/repos/thegreenter_greenter/packages/ws/src/Ws/Services/ (SunatEndpoints.php, BillSender.php, SummarySender.php, ExtService.php, ConsultCdrService.php)
  - sources/repos/thegreenter_greenter/packages/ws/src/Ws/Api/ApiFactory.php
  - sources/repos/giansalex_lycet/README.md
  - research/informes/cpe-2027-rs-048-y-143/notas/anexo_parte2_see_y_otros.md (anexo 6 y anexos B y C, tal como los reproduce la RS 048)
relacionadas: [PE-CPE-001, PE-CPE-002, PE-CPE-003]
---

## Definición funcional

Un emisor electrónico puede emitir factura, boleta y notas por varios sistemas del SEE. Para un ERP importan tres:

| Canal | Quién valida y emite la CDR | Quién envía | Norma |
|---|---|---|---|
| **SEE-Del contribuyente** | **SUNAT** | El sistema del contribuyente (o su PSE) envía directo a los servicios web de SUNAT | RS 097-2012 |
| **SEE-OSE** | El **OSE** contratado, que reenvía a SUNAT cada CDR y su documento a más tardar en **1 hora** (RS 117-2017, art. 7.5) | El sistema del contribuyente (o su PSE) envía al OSE | RS 117-2017 |
| **PSE** (no es un canal) | | Tercero inscrito que puede hacer **cualquier actividad** de la emisión en nombre del emisor (generar, firmar, enviar) en SEE-Del o SEE-OSE | RS 117-2017, art. 1 (definición de PSE); RS 199-2015 |

- **SEE-SOL** (portal de SUNAT) y **SEE-SFS** (facturador gratuito de SUNAT) existen, pero no son integrables con un ERP **[INFERENCIA]**.
- **OSE:** persona jurídica inscrita en el Registro OSE. Sus obligaciones (RS 117-2017, arts. 5 y 7):
  - certificado de **2048 bits** de uso exclusivo;
  - carta fianza;
  - disponibilidad del **99.96 %** al año;
  - **ISO/IEC 27001** desde el segundo año;
  - canales de recepción por **servicio web**, con usuario y contraseña definidos por el OSE (art. 7.9);
  - conservar los documentos y las CDR **1 mes** (art. 7.12);
  - pasar el proceso de pruebas de SUNAT cada vez que se agregan documentos o requisitos (RS 340-2017, art. 7.1).

## Ámbito y condiciones

### Quién puede usar SEE-Del (dato crítico)

- Desde el **2019-03-01**, los emisores que al 31-12-2018 eran **principales contribuyentes** (nacionales, de Lima o regionales) o **agentes de retención o percepción del IGV** solo pueden emitir factura, boleta y notas por **SEE-OSE y/o SEE-SOL**. Quien adquiere esa calidad después queda obligado desde el primer día del **cuarto mes siguiente** (RS 239-2018, artículo único).
- Un emisor del SEE-OSE "está impedido de emitir en sistemas de emisión distintos a este", salvo el SEE-SOL (RS 117-2017, art. 12.2, sustituido por la RS 239-2018).
- Si se envía a SUNAT sin estar autorizado, el rechazo es el código **1078** "El emisor no se encuentra autorizado a emitir en el SEE-Desde los sistemas del contribuyente" (nivel B).
- **Consecuencia:** SEE-Del directo solo sirve para emisores que no son PRICO ni agentes, es decir, MYPE y medianas sin esas calidades.

### Requisitos para emitir desde un software propio

| Requisito | SEE-OSE (A) | SEE-Del (fuente) |
|---|---|---|
| RUC activo, no "no habido", afecto a renta de 3.ª categoría si la genera | Art. 9.1.2 | Análogo **[NV: art. de la RS 097-2012]** |
| Calidad de emisor electrónico (por designación o por elección en SOL) | Arts. 9 y 10 | |
| **Certificado digital** vigente registrado en SOL (Modalidad I) | Art. 9.1.3 a.i y art. 32.1 | |
| Contenido del certificado: nombres o razón social y RUC del titular; si es persona natural, también tipo y número de documento | Art. 1.17 (firma digital según el DS 052-2008-PCM) | **[INFERENCIA]** Igual en SEE-Del |
| Correo para recibir comprobantes como adquirente | Art. 9.1.3 a.ii | |
| **Modalidad II:** se autoriza a uno o más **PSE** en SOL; el emisor puede usar su propio certificado si además quiere hacer actividades él mismo | Art. 9.1.3 b | En SEE-Del, si se usa PSE, las credenciales del servicio web son las del PSE (anexo 6, num. 6.1.2, según la reproducción de la RS 048; nivel A para 2027, **[NV]** hoy) |
| Registrar en SOL al **OSE contratado**; surte efecto al **día siguiente** | Arts. 9.2 y 10 | No aplica |
| Alta o baja posterior de un OSE o PSE en SOL. Si se revoca un PSE, puede seguir actuando hasta el 7.º día calendario del mes siguiente | Art. 11 | |
| Boletas: elegir entre resumen diario o envío individual, con fechas desde y hasta | Art. 15.2 | |

### Homologación y ambiente de pruebas

- **OSE:** sí hay un proceso formal de pruebas para inscribirse, de **25 días hábiles** (RS 117-2017, art. 6), y uno nuevo cada vez que cambian los requisitos (RS 340-2017).
- **Emisor con software propio en SEE-Del:**
  - Hubo un proceso de "homologación" con casos de prueba. En el repositorio está la guía GEM, anexo 1, con 14 grupos de casos con series `FF11`, `BB11`, etc.: `sources/repos/project-openubl_xhandler-rust/guia-homologacion-gem-anexo1.md`.
  - **[NV]** No se encontró norma que la exija hoy. Por conocimiento general, se eliminó y hoy basta con obtener la calidad de emisor y registrar el certificado en SOL. **Confirmar con SUNAT.**
- **Ambiente beta de SUNAT** (Greenter `SunatEndpoints.php`; Lycet README; nivel B):
  - facturas, boletas, notas y resúmenes: `https://e-beta.sunat.gob.pe/ol-ti-itcpfegem-beta/billService`;
  - retención y percepción: `https://e-beta.sunat.gob.pe/ol-ti-itemision-otroscpe-gem-beta/billService`;
  - usuario de prueba: RUC + `MODDATOS`, clave `moddatos`. **No requiere certificado real** **[NV]**.
- **Producción SEE-Del:** `https://e-factura.sunat.gob.pe/ol-ti-itcpfegem/billService`.
- **Consulta de CDR:** `https://e-factura.sunat.gob.pe/ol-it-wsconscpegem/billConsultService` (solo producción).
- **OSE:** cada OSE publica su propio endpoint y su ambiente de pruebas. **[INFERENCIA]** No hay estándar normativo de su API más allá de "servicio web según el anexo B". Muchos replican la interfaz SOAP de SUNAT, pero eso debe confirmarse con cada proveedor.

## Integraciones (mecanismo)

### Servicios SOAP de SUNAT para comprobantes (SEE-Del)

Seguridad: **WS-Security UsernameToken**. El usuario es **RUC + usuario SOL secundario** con perfil de envío y la contraseña es la clave SOL.

- Errores de credenciales y perfil: 0102, 0111 "No tiene el perfil para enviar comprobantes electrónicos", 0112 "El usuario debe ser secundario".
- Si se usa PSE, las credenciales son las del PSE (anexo 6, según la RS 048).

| Método | Uso | Respuesta | Fuente (B) |
|---|---|---|---|
| `sendBill(fileName, contentFile)` | Factura, boleta individual, NC, ND | **Síncrona**: `applicationResponse` = zip con el CDR `R-<nombre>.xml` | `BillSender.php` |
| `sendSummary(fileName, contentFile)` | Resumen diario (RC), comunicación de baja (RA), reversiones (RR) | **Ticket** | `SummarySender.php` |
| `getStatus(ticket)` | Estado del ticket | `statusCode` 98 en proceso / 0 procesado con CDR / 99 con errores, + `content` (zip del CDR) | `ExtService.php` |
| `getStatus(ruc, tipo, serie, número)` en billConsultService | Estado de un comprobante | Código de estado | `ConsultCdrService.php` |
| `getStatusCdr(ruc, tipo, serie, número)` | Recuperar el CDR de un comprobante ya enviado | CDR | `ConsultCdrService.php` |

- **Envío por lotes** (`sendPack`, hasta 1 000 XML, ID `RUC-LT-AAAAMMDD-n`): aparece en el anexo 6 que reproduce la RS 048 (régimen 2027). **[NV]** No está confirmado que esté habilitado hoy; Greenter no lo implementa.

### Nombre de los archivos

| Documento | Patrón | Ejemplo | Fuente |
|---|---|---|---|
| Comprobante o nota individual | `RUC-TT-SERIE-CORRELATIVO.zip`, con el XML de mismo nombre dentro | `20000000001-01-F001-1.zip` | Anexo 6 b.1 (RS 048, régimen 2027; el patrón es el mismo hoy según Greenter `BaseSale::getName()`) |
| Resumen diario | `RUC-RC-AAAAMMDD-n.zip` | `20000000001-RC-20261204-1.zip` | Greenter `Summary.php` |
| Comunicación de baja | `RUC-RA-AAAAMMDD-n.zip` | `20000000001-RA-20261204-1.zip` | Greenter `Voided.php` |
| Reversión (retención o percepción) | `RUC-RR-AAAAMMDD-n.zip` | | Greenter `Reversion.php` |
| CDR | `R-<nombre>.xml` dentro del zip de respuesta | `R-20000000001-01-F001-1.xml` | Anexo C (RS 048) |

- **Serie:** 4 caracteres, `F` para factura y sus notas, `B` para boleta y sus notas. Correlativo de 1 a 8 dígitos, sin ceros a la izquierda en el nombre.
- **Errores de empaquetado** (nivel B):
  - 0151: nombre del zip incorrecto;
  - 0154: el RUC no coincide con el del usuario o el PSE no está autorizado;
  - 0155, 0156, 0157: zip vacío, corrupto o sin comprobantes;
  - 0158: demasiados comprobantes;
  - 0161: el nombre del XML no coincide con el del zip.

### Servicios REST relacionados (no son de factura ni boleta)

- **GRE** (guía de remisión): API REST **asíncrona con ticket**, autenticada por OAuth2 (*grant type* `password`, `client_id`/`client_secret` creados en SOL y usuario SOL), con *scope* `https://api-cpe.sunat.gob.pe`.
  - Fuente: Greenter `ApiFactory.php` (nivel B); plan, sección 2.5.
  - Rutas según `thegreenter/gre-api` (`sources/repos/thegreenter_gre-api/openapi.yaml`, nivel C): token en `https://api-seguridad.sunat.gob.pe/v1/clientessol/{client_id}/oauth2/token/`; envío en `https://api-cpe.sunat.gob.pe/v1/contribuyente/gem/comprobantes/{filename}`; consulta en `.../contribuyente/gem/comprobantes/envios/{numTicket}`. **[NV]** contra el "Manual de servicios GRE" oficial (403, descarga manual pendiente).
- **Consulta integrada de validez de CPE** (lado compras): API REST con OAuth2 en `api-seguridad.sunat.gob.pe` (plan, sección 2.6).
- **SIRE:** API REST (PE-ACC-001).

## Excepciones

- **Empresas supervisadas por la SBS y AFP:** tienen su propio sistema (código 1080). Fuera de alcance.
- **DOAE (2027):** no admite firma del PSE: se firma con el certificado del propio emisor (PE-CPE-001).
- **Contingencia:** si cae el OSE o SUNAT, el emisor puede autorizar más de un OSE (art. 11.1) y conmutar entre ellos. La emisión física es el último recurso (PE-CPE-003).

## Entidades y estados

- **Configuración por empresa emisora:**
  - canal: `SEE-Del` | `SEE-OSE`;
  - proveedor OSE o PSE y sus credenciales, cifradas y fuera del código;
  - certificado: archivo PFX o PEM, vigencia y alerta de vencimiento;
  - usuario SOL secundario;
  - modo de boletas: `resumen` | `individual`, con fechas desde y hasta;
  - ambiente: `beta` | `producción`.
- **Bitácora de envío por documento:**
  - XML firmado y su *hash* (valor del `DigestValue`, que va en la representación impresa y el QR **[NV]**);
  - zip enviado, respuesta, CDR, `ResponseCode`, observaciones y ticket;
  - intentos y canal usado.
- **Conservación:** el OSE solo guarda 1 mes (art. 7.12). Hoy SUNAT conserva lo enviado por OSE (art. 12.5) **[NV: alcance exacto]**. El ERP debe guardar el XML y el CDR por el plazo de prescripción tributaria **[NV: plazo]**.

## Decisión de arquitectura para el ERP

1. **Capa de emisión desacoplada (puerto y adaptadores).** El dominio genera un modelo neutro del comprobante y un adaptador decide el canal:
   - `SunatDirectoAdapter` (SOAP SEE-Del);
   - `OseAdapter` (uno por OSE; varios aceptan el XML UBL firmado por SOAP);
   - `PseAdapter` (envía JSON o TXT y el PSE genera, firma y envía).

   Motivo: la RS 239-2018 obliga a los PRICO y agentes a usar OSE, y un cliente puede pasar a ser agente de retención en cualquier momento. El ERP debe poder **cambiar de canal sin tocar el dominio**, con vigencia por fecha (cuarto mes siguiente).
2. **Generación y firma del XML dentro del ERP**, con una librería probada (Greenter en PHP u OpenUBL xhandler en Java o Rust; ver plan, sección 2.11) y no con un PSE:
   - mantiene la portabilidad entre OSE;
   - el emisor conserva el XML;
   - evita depender del formato propietario de un PSE.

   El PSE queda como opción para clientes pequeños que no quieren administrar su certificado.
3. **OSE por defecto** para clientes medianos y grandes. **SEE-Del directo** solo para MYPE no PRICO ni agentes, y siempre verificando la condición en el padrón (plan, sección 2.6, padrones de agentes de retención).
4. **Procesamiento asíncrono y con reintentos:**
   - cola de envíos con reintento ante excepciones 01xx;
   - consulta de tickets con *backoff*;
   - **motor de plazos** que alerta antes del vencimiento (3 días para la factura, 7 para el RC) y bloquea al vencer, porque fuera de plazo no hay comprobante (PE-CPE-002).
5. **Idempotencia por numeración:** la serie y el correlativo se reservan de forma transaccional. Si hay un *timeout*, antes de reenviar se consulta el estado (`getStatusCdr` u otra consulta del OSE) para no duplicar (0402, 1033) ni quemar números (1032).
6. **Catálogos y códigos de error como datos versionados**, leídos de `greenter/sunat-catalog` o del Excel de SUNAT. Con su vigencia, porque el Excel del 26-08-2026 ya mezcla códigos de 2027 (Cat. 10 código 13; Cat. 11 códigos 06–09).
7. **Secretos:** el certificado y las credenciales SOL, OSE y PSE van en un almacén de secretos, nunca en el repositorio ni en logs.
8. **Ambientes:** beta de SUNAT para las pruebas de SEE-Del y *sandbox* de cada OSE. Batería de regresión basada en la guía GEM (14 grupos) y en los casos de PE-CPE-002 y PE-CPE-003.

## Impacto contable (PCGE 2019; equivalencia con PCGE 2026 **[NV]**)

| Concepto | Debe | Haber |
|---|---|---|
| Servicio mensual del OSE o PSE (gravado) | 6344 Mantenimiento y reparaciones – intangibles o 639 Otros servicios prestados por terceros **[NV: subcuenta según política]**; 40111 IGV crédito fiscal | 4212 Emitidas |
| Certificado digital (vigencia de 1 a 3 años) | 18x Gastos pagados por adelantado, y luego 63x por devengo **[INFERENCIA]** | 4212 / 104 |
| Comprobante fuera de plazo (no es comprobante) | Sin asiento de venta válido para el adquirente. Riesgo de contingencia (infracción del art. 174 del Código Tributario) **[NV]** | |

## Casos de prueba (datos sintéticos)

1. **Cambio de canal:**
   - el emisor 20000000001 aparece como agente de retención en el padrón del 2026-09-15 (sintético);
   - el ERP programa el paso obligatorio a OSE para el **2027-01-01** (primer día del cuarto mes siguiente a septiembre);
   - hasta el 2026-12-31 puede seguir en SEE-Del.
2. **Envío a SUNAT de un emisor PRICO:** respuesta 1078. El ERP lo clasifica como error de configuración, no del documento.
3. **Nombre del archivo:** la factura F001-1 del RUC 20000000001 da `20000000001-01-F001-1.zip`, con `20000000001-01-F001-1.xml` dentro; la respuesta es `R-20000000001-01-F001-1.xml`.
4. **RC del 2026-12-04, primer envío del día:** `20000000001-RC-20261204-1.zip`. Un segundo RC del mismo día lleva `-2` y sustituye al anterior.
5. ***Timeout* en `sendBill`:** el ERP no reenvía de inmediato. Consulta `getStatusCdr` y, si el comprobante existe, guarda el CDR; si no, reenvía la misma numeración.
6. **Certificado que vence el 2026-12-20:** alerta a 30, 15 y 7 días. Con el certificado vencido se bloquea la firma.
7. **Beta:** con el usuario `20000000001MODDATOS`, la factura del caso 1 de PE-CPE-002 (total 627.89) devuelve un CDR con `ResponseCode` 0.

## Preguntas abiertas para el especialista

1. ¿La homologación sigue siendo obligatoria para SEE-Del por elección? ¿Hay otro requisito además del certificado en SOL?
2. ¿Hoy está disponible `sendPack` (lotes) o solo desde 2027?
3. ¿Qué OSE usan o usarán los clientes? ¿Su API es compatible con el SOAP de SUNAT o es propietaria?
4. ¿La consulta `billConsultService` devuelve también los comprobantes emitidos por OSE?
5. ¿Qué subcuentas del PCGE 2026 se usan para el servicio de OSE o PSE y para el certificado?
6. ¿Cuánto tiempo deben conservar el XML y el CDR el emisor y el ERP?
