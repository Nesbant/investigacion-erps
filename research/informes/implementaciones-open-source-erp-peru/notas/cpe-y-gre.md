# Implementaciones open source de CPE (UBL 2.1, SOAP, CDR) y GRE (API REST SUNAT) — estado al 2026-12-08

Método: metadatos (estrellas, licencia, fechas) tomados de la API de GitHub (`gh api repos/...` y `.../commits?per_page=1`) el 2026-12-08; descargas de Packagist, npm, PyPI, crates.io y NuGet consultadas el mismo día. "Último commit" = fecha del commit más reciente en la rama por defecto. Las páginas de SUNAT (cpe.sunat.gob.pe) devolvieron HTTP 403 a la consulta automatizada, así que no se verificaron directamente.

## 1. Estado actual de los repos ya clonados (Greenter v5→v6, OpenUBL)

### Takeaway
Greenter sigue siendo la referencia más usada y está en plena transición: la última versión publicada es v5.5.0 (2026-11-27, con deprecaciones de transición), y `master` ya es v6 (PHP 8.1, un namespace por paquete, gre-api 2.0, xmldsig 6.0), sin tag v6 todavía. OpenUBL reescribió su ecosistema alrededor de un núcleo Rust (xhandler-rust) con bindings Java, Python y Go. Todos están en v6.0.0-alpha.2 (2026-11-16); ublhub está abandonado y xhandler-ui, archivado.

### Cited Findings
**Greenter (PHP, MIT)**
- thegreenter/greenter: MIT, unas 379 estrellas, último commit 2026-12-03 ("Limpieza de plantillas: solo UBL 2.1 y guía de remisión 2022 (#314)") — [GitHub API repos/thegreenter/greenter](https://github.com/thegreenter/greenter)
- Releases: v5.5.0 (2026-11-27), v5.4.0 (2026-11-10), v5.3.0 (2026-06-08), v5.2.0 (2026-02-25), v5.1.2 (2025-06-15). No hay tag v6. Ramas: `master` (v6) y `5.x` — [Releases](https://github.com/thegreenter/greenter/releases)
- Commits de `master` del 28-11 al 03-12-2026: "v6: PHP 8.1, dependencias seguras, eliminar deprecaciones y TLS default (#301)", "v6: contrato de errores en el API GRE, GreSender por composición (#302)", "v6: un namespace por paquete (#303)", "v6: propiedades tipadas en los modelos y PHPStan nivel 6 (#304)", "v6: greenter/gre-api 2.0 y greenter/xmldsig 6.0 (#305)", "v6: eliminar greenter/data… (#306)", "v6: eliminar greenter/htmltopdf (#308)", "v6: eliminar greenter/xcodes; report usa greenter/sunat-catalog (#310)", "ws: vigencia por defecto del token GRE si SUNAT omite expires_in (#250) (#312)" — [commits master](https://github.com/thegreenter/greenter/commits/master)
- El `composer.json` de master exige `php >=8.1`, `greenter/gre-api ^2.0`, `greenter/sunat-catalog ^1.0`, `greenter/xmldsig ^6.0`, `symfony/validator ^6.4 || ^7.4.23` y `twig/twig ^3.31.1`. Es un monorepo con `packages/{core,lite,cpe-validator,report,validator,ws,xml,xml-parser,xml-utils}` — [composer.json](https://github.com/thegreenter/greenter/blob/master/composer.json)
- UPGRADE-6.0.md: "Las APIs eliminadas en v6 están deprecadas desde 5.5". Cambian los namespaces: `Greenter\Api\ApiFactory`, `GreSender` e `InMemoryStore` pasan a `Greenter\Ws\Api\*`, y los parsers a `Greenter\XmlParser\*`. Los modelos (`Greenter\Model\*`) y `Greenter\See` no cambian — [UPGRADE-6.0.md](https://github.com/thegreenter/greenter/blob/master/UPGRADE-6.0.md)
- Notas de v5.5.0: alineación con el "excel de validaciones SUNAT (26.08.2026)" para retención, percepción y resumen diario; Incoterm; detracción de transporte de carga; GRE con georreferencia y GTIN; "reportar el HTTP 401 de SUNAT como error 0102"; DocumentProcessor e inyección de dependencias — [Release v5.5.0](https://github.com/thegreenter/greenter/releases/tag/v5.5.0)
- Descargas en Packagist: greenter/greenter, 62 655 en total y 6 491 al mes; greenter/lite, 102 792 en total y 19 339 al mes; greenter/gre-api, 116 243 y 20 770; greenter/xmldsig, 1 039 104 y 49 737. xmldsig ya publicó v6.0.0 — [Packagist API](https://packagist.org/packages/greenter/greenter)
- Ecosistema thegreenter (todo MIT salvo xmldsig, que es BSD-3-Clause): `ws` (SOAP), `xml` (plantillas Twig UBL), `xmldsig` (40★), `report` (PDF/HTML), `xml-parser`, `cpe-validator` (reglas de validación SUNAT con XSL), `ubl-validator` (XSD), `beatose` ("[Experimental] OSE Server", último push 2026-11-14), `docs` (33★, actualizado el 2026-12-08), `F001-1` (guía FE-Primer). Archivados: `htmltopdf`, `xcodes` y `data` — [org thegreenter](https://github.com/thegreenter)
- thegreenter/sunat-catalog: MIT, último commit 2026-12-02; ubl-validator: MIT, 16★, último commit 2026-09-02; thegreenter/xml: MIT, 11★, último commit 2026-11-27 — [org thegreenter](https://github.com/thegreenter)
- giansalex/lycet (API REST sobre Greenter y Symfony): MIT, 106★, último commit 2026-11-27. Se configura por empresa con `FE_URL`, `RE_URL`, `GUIA_URL`, `AUTH_URL`, `API_URL`, `CLIENT_ID` y `CLIENT_SECRET`, y documenta que las URLs se pueden apuntar a un OSE (`https://my-ose.com/billService`). El PDF usa wkhtmltopdf — [README lycet](https://github.com/giansalex/lycet)
- codersfree/laravel-greenter: integración de Greenter con Laravel ("Enviarlos a SUNAT (SEE o API REST)", CDR, PDF). 33★, sin licencia declarada en GitHub, último commit 2026-10-05, sin tests — [README](https://github.com/codersfree/laravel-greenter)

**OpenUBL (Apache-2.0)**
- project-openubl/xhandler-rust: Apache-2.0, 22★, último commit 2026-12-07 (dependabot). Releases v6.0.0-alpha.1 (2026-11-15) y v6.0.0-alpha.2 (2026-11-16). Cubre `Invoice`, `CreditNote`, `DebitNote`, `DespatchAdvice`, `Perception`, `Retention`, `SummaryDocuments`, `VoidedDocuments` y `Reversion`, con una CLI `xhandler create/sign/send/verify-ticket` y crate `xhandler-wasm` — [README](https://github.com/project-openubl/xhandler-rust)
- xhandler-rust implementa GRE REST: `SECURITY_API_URL = "https://api-seguridad.sunat.gob.pe"`, el token en `.../v1/clientessol/client/oauth2/token/` con `grant_type=password&scope=https://api-cpe.sunat.gob.pe` y el envío de guías a `https://api-cpe.sunat.gob.pe/v1/contribuyente/gem` — [xhandler/src/xsender/rest.rs](https://github.com/project-openubl/xhandler-rust/blob/main/xhandler/src/xsender/rest.rs), [models.rs](https://github.com/project-openubl/xhandler-rust/blob/main/xhandler/src/xsender/models.rs) (verificado en el clon local)
- project-openubl/xhandler-java: Apache-2.0, 28★, último commit 2026-12-07. Última versión estable en Maven Central: 5.1.1 (release 2026-01-23). La 6.0.0 se anuncia como "la próxima versión" (alphas del 15 y 16 de noviembre de 2026). Exige Java 25 o superior y trae extensiones para Quarkus, Spring Boot y Jakarta EE, compatibles con GraalVM native — [README](https://github.com/project-openubl/xhandler-java)
- xhandler-java tiene un cliente GRE REST (`SunatClient`, `SunatClientGreTest`, propiedad `xsender.security-api-url=https://api-seguridad.sunat.gob.pe`) y fixtures de conformidad compartidos (`testdata/conformance/request/token.json`, `send_file_rest.json`, `verify_ticket_rest.json`, `parse/verify_ticket_rest_in_progress.json`) — [xsender/core](https://github.com/project-openubl/xhandler-java/tree/main/xsender) (verificado en el clon local)
- Repos nuevos de OpenUBL: xhandler-python (sin licencia detectada por la API de GitHub, aunque el badge del README dice Apache; todavía no está en PyPI según el README, aunque PyPI tiene `xhandler` 6.0.0a1 y 6.0.0a2) y xhandler-go (`go get github.com/project-openubl/xhandler-go/v6`, "Go puro, sin cgo"). Los dos con último commit el 2026-12-07 y 0★. xhandler-go "download core.sh from xhandler-rust" — [xhandler-python](https://github.com/project-openubl/xhandler-python), [xhandler-go](https://github.com/project-openubl/xhandler-go), [PyPI xhandler](https://pypi.org/project/xhandler/)
- project-openubl/ublhub (servidor TypeScript/Java): último commit 2024-09-14, sin actividad. xhandler-ui (Rust): archivado. xbuilder-server: archivado, "reemplazado por ublhub" — [org project-openubl](https://github.com/project-openubl)
- crates.io `xhandler` 6.0.0-alpha.2: 243 descargas — [crates.io](https://crates.io/crates/xhandler)

### Inferences
- Para el ERP: si se reutiliza Greenter conviene apuntar directamente a la API v6 (o a v5.5 sin usar APIs deprecadas), porque v6 cambia namespaces y requisitos (PHP 8.1, gre-api 2.0). Hay que vigilar la publicación del tag v6.0.0.
- Las dependencias `wasmtime` en xhandler-python y el `core.sh` descargado desde xhandler-rust en xhandler-go sugieren que esos bindings ejecutan el núcleo Rust compilado a WASM. Es una inferencia por los nombres de dependencias y commits; no leí su código.
- OpenUBL v6 está en alpha y con pocas estrellas: buena referencia de diseño y de fixtures de conformidad, pero arriesgado como dependencia de producción hasta tener release estable.

### Gaps
- No verifiqué si existe un tag v6 en `greenter/lite` ni la fecha prevista del release v6 de Greenter (no hay roadmap público con fecha).
- No ejecuté los tests de ningún proyecto.

## 2. Inventario por lenguaje (fuera de lo ya clonado)

### Takeaway
Fuera de PHP casi no hay bibliotecas maduras. Lo más sólido por lenguaje es: .NET con GasperSoft.SUNAT (MIT, en NuGet, mantenido); Java con xhandler-java; Rust con xhandler-rust y, como alternativa nueva, cpeforge (MIT, con tests); JS/TS con fractuyo (ISC) y el SDK multi-lenguaje de Kembec (MIT, RC); Go con villano14/sunat-go (MIT, muy nuevo). Python no tiene una opción madura: hay paquetes recientes con casi ninguna adopción y un módulo Odoo 18 bajo AGPL. Gran parte de los repos de 2026 son muy recientes (semanas), con 0 a 8★, y conviene tratarlos con cautela.

### Cited Findings
**.NET / C#**
- GasperSoft/GasperSoft.SUNAT: MIT, 36★, creado el 2024-11-19, último commit 2026-08-29. Genera XML de factura, boleta, NC, ND, resumen diario, comunicación de baja, retenciones y GRE remitente/transportista (XSD → clases C# con UblXsdToCS → DTOs `CPEType`, `CREType`, `GREType` → XML firmado). Soporta .NET Framework 3.5 a 4.8.1, .NET Standard 2.0 y .NET 6 a 9. Trae proyecto de pruebas con XML de ejemplo — [README](https://github.com/GasperSoft/GasperSoft.SUNAT)
- GasperSoft incluye `ClientGRE.cs` con `EnviarDocumento(byte[] archivo, string nombreArchivo)`, `ObtenerEstado(string ticket)`, generación de token con `scope=https://api-cpe.sunat.gob.pe` y `ValidadorCPE/CRE/GRE`. En el árbol de la librería no encontré un cliente SOAP para sendBill — [ClientGRE.cs](https://github.com/GasperSoft/GasperSoft.SUNAT/blob/master/GasperSoft.SUNAT/ClientGRE.cs)
- NuGet: GasperSoft.SUNAT 1.0.23 (6 901 descargas), GasperSoft.SUNAT.DTO 1.0.18 (10 366), GasperSoft.SUNAT.UBL 1.0.11 (5 594). Otros paquetes: Greeva.Sunat.GRE 1.0.5 (2 053), FacturacionElectronica.GeneradorXml 1.0.14 (20 816), OpenInvoicePeru.UBL21 3.0.1 (18 512) — [NuGet search](https://www.nuget.org/packages?q=sunat)
- erickorlando/openinvoiceperu: Apache-2.0, 44★, **archivado**, último commit 2022-03-20. API REST que generaba XML UBL 2.1 (factura, boleta, NC, ND, resumen, baja, retención, percepción, guía), firmaba, enviaba (beta y producción) y leía el CDR — [README](https://github.com/erickorlando/openinvoiceperu)
- giansalex/homologadorSunat (C#, 15★, 2021) y LibreTitan/facturacionelectronicasunat (MIT, 2016): históricos — [GitHub search](https://github.com/search?q=sunat+language%3AC%23)

**Java**
- Fuera de OpenUBL solo hay proyectos viejos o pequeños: joedayz/joefact (GPL-3.0, 2018), giansalex/sunat-sfs (archivado, 2018), elpandape/quipu-java-lite (MIT, último commit 2026-07-28, 0★), YeremiTech/PeruBilling (sin licencia, 2026-09-23, 0★) — [GitHub search](https://github.com/search?q=sunat+language%3AJava)

**Rust**
- alvarez25leo/cpeforge: MIT, 8★, creado el 2026-10-19, último commit 2026-11-11. Son 13 crates: XML UBL, firma XMLDSig, envío, lectura del CDR y representación impresa. Incluye `cpeforge-gre-api` con "caché de tokens de la API de guías" separada por empresa y ambiente. Dice tener más de 370 pruebas, CI con Rust 1.85, 1.88 y estable, y 43/43 comprobantes aceptados en SUNAT beta frente a una implementación PHP. Crates: cpeforge 0.5.0 (124 descargas) y cpeforge-gre-api 0.2.1 (154) — [README](https://github.com/alvarez25leo/cpeforge), [crates.io](https://crates.io/crates/cpeforge)
- Kembec/facturacion-electronica-sunat-sdk: MIT, 3★, creado el 2026-10-15, último commit 2026-11-28. Un núcleo Rust con bindings para JS/TS (npm, 549 descargas el último mes), Python (PyPI 1.0.0rc9), PHP (Packagist beta) y Swift, más CLI. Cubre 01/03/07/08 con sendBill y getStatusCdr, RC y RA con sendSummary y getStatus, liquidación 04, reversión RR, "Guía de remisión remitente (09)… envía por la API REST de la SUNAT" y retención 20. Firma RSA-SHA1 con C14N inclusiva y clasifica el CDR — [README](https://github.com/Kembec/facturacion-electronica-sunat-sdk), [npm](https://www.npmjs.com/package/@kembec/facturacion-electronica-sunat-sdk)
- CarlosBranty/xml2pdf (MIT, 2026-11-24): XML UBL 2.1 a PDF — [GitHub](https://github.com/CarlosBranty/xml2pdf)

**Go**
- villano14/sunat-go: MIT, 2★, creado el 2026-10-31, último commit 2026-11-13, "inspired by Greenter". Cubre 01/03, 07/08, RC/RA con polling de estado, liquidación 04, reversión RR, retención 20 y percepción 40 (billService de otros CPE), "Despatch/GRE 09/31 … REST + OAuth2" (`GREClient.SendDespatch`, `DespatchStatus`), billConsultService (`QueryStatus`, `QueryCDR`) y lectura del CDR. Advierte que "this is not SUNAT production certification" y que HTTP y PDF quedan para después — [README](https://github.com/villano14/sunat-go)
- Jauya/sunat-go (MIT, 2026-11-21): APIs SUNAT con OAuth2 y SIRE, no CPE. henrybravos/sunatlib (MIT, 3★) — [GitHub search Go](https://github.com/search?q=sunat+language%3AGo)

**Node / TypeScript / JavaScript**
- efectibit/fractuyo: ISC, 6★, creado el 2022-08-02, último commit 2026-10-11, npm `fractuyo` 0.5.12 (140 descargas el último mes). Factura, boleta, NC, ND y despatch (remitente y transportista), firma, CDR (`handleCdr`), ticket para despatch (`handleTicket`), endpoint de token configurable (`Endpoint.INDEX_TOKEN`). No genera PDF. Tiene tests (algunos de XSD desactivados con `return`) — [README](https://github.com/efectibit/fractuyo), [npm](https://www.npmjs.com/package/fractuyo)
- alonso804/sunat-sdk (TypeScript): MIT, 1★, creado el 2026-11-03, último commit 2026-11-16. "GRE remitente: XML UBL 2.1 + firma + API REST (token OAuth, ticket, CDR) ✅ probada en producción". Factura 01 y NC 07 probadas solo en beta. Se declara "en construcción" — [README](https://github.com/alonso804/sunat-sdk)
- madmarin/xml-gen-fee (TS, MIT, 21★): último commit 2024-07-05, 8 commits, sin tests; el paquete `@marin/xml-gen-fee` no existe en npm — [README](https://github.com/madmarin/xml-gen-fee), [npm registry](https://registry.npmjs.org/@marin/xml-gen-fee)
- davcito/sunat-cpe (JS, MIT, 2026-10-03, 0★): emisor sin PSE con firma RSA-SHA1, RC con sendSummary → getStatus, facturas con sendBill, PDF de ticket 80 mm con QR, SQLite — [README](https://github.com/davcito/sunat-cpe)
- project-openubl/ublhub (TS, Apache-2.0, 24★): sin commits desde 2024-09-14 — [GitHub](https://github.com/project-openubl/ublhub)
- Mathyu-s-Solutions/sunat-api y angelitosystems/SDK-VISIONER7 son clientes de APIs comerciales de terceros, no implementaciones del protocolo SUNAT — [README sunat-api](https://github.com/Mathyu-s-Solutions/sunat-api)

**Python**
- No encontré una biblioteca Python madura. Lo más cercano:
  - Giovanniedu/sunat-ubl (MIT, PyPI 0.2.0, último commit 2026-10-31): solo factura y boleta, firma y lectura del CDR, sin envío SOAP según el README. Firma con RSA-SHA256 y exc-c14n — [README](https://github.com/Giovanniedu/sunat-ubl)
  - Xpertik/xfep-* (licencia "other/NOASSERTION", 2 commits, abril de 2026, PyPI xfep-gre 0.1.0). Ojo: el README de xfep-gre dice OAuth2 `client_credentials`, mientras que los demás clientes usan `grant_type=password` — [xfep-gre](https://github.com/Xpertik/xfep-gre)
  - DarwinGalindo/sunat-cpe-core (app Django, MIT, 2026-07-21) — [GitHub](https://github.com/DarwinGalindo/sunat-cpe-core)
  - wlizama/SUNAT-Billing-Status-SOAP-Client (MIT, 2022): solo consulta de estado y CDR — [GitHub](https://github.com/wlizama/SUNAT-Billing-Status-SOAP-Client)
  - dpalominop/eInvoice (GPL-3.0, 2016): histórico — [GitHub](https://github.com/dpalominop/eInvoice)
- martinezint/odoo18-peru-localization: **AGPL-3.0**, 3★, último commit 2026-05-19. Incluye `l10n_pe_edi` (UBL 2.1 con firma vía python-xmlsec), `l10n_pe_edi_gre` ("GRE 2.0 REST + OAuth2 + DespatchAdvice UBL + cron + stock.picking"), SIRE, PLE, retenciones y percepciones, PDF con QR, y crons de polling de tickets RC (10 min) y GRE (15 min). La GRE transportista (31) está pendiente — [README](https://github.com/martinezint/odoo18-peru-localization)
- Opciones multi-lenguaje con Python: Kembec (PyPI `facturacion-electronica-sunat-sdk` 1.0.0rc9) y OpenUBL xhandler-python (alpha) — ver arriba.

**PHP (además de Greenter)**
- jaimecx/f72x (MIT, último commit 2024-07-24), elpandape/quipu-php-lite (MIT, 2026-07-21, 0★), luissince/syssoft-integra-cpe-sunat (MIT) — [GitHub search](https://github.com/search?q=sunat+cpe)
- thegreenter/consulta-cpe (MIT, 8★, 2021) y su especificación OpenAPI de la Consulta Integrada de CPE — [consulta-cpe](https://github.com/thegreenter/consulta-cpe), [consulta-cpe-openapi](https://github.com/thegreenter/consulta-cpe-openapi)

**Documentación técnica**
- greenter.dev y fe-primer.greenter.dev responden (HTTP 200) y son las guías públicas más completas sobre el flujo CPE — [greenter.dev](https://greenter.dev/), [FE Primer](https://fe-primer.greenter.dev/)
- thegreenter/docs (33★, actualizado el 2026-12-08) y thegreenter/reglas-validacion-sunat (2026-12-05) — [org thegreenter](https://github.com/thegreenter)
- Manual oficial de servicios GRE, citado por gre-api: `https://cpe.sunat.gob.pe/sites/default/files/inline-files/Manual_Servicios_GRE.pdf` (devolvió 403 a la consulta automatizada) — [README gre-api](https://github.com/thegreenter/gre-api)
- xhandler-rust incluye `guia-homologacion-gem-anexo1.md` en la raíz — [xhandler-rust](https://github.com/project-openubl/xhandler-rust)

### Inferences
- Las búsquedas muestran muchos repos creados entre octubre y noviembre de 2026, con READMEs extensos, 0 a 8★ y pocas descargas (cpeforge, Kembec, sunat-go, sunat-sdk). Son útiles para comparar decisiones de diseño, pero su permanencia no está probada.
- El reparto de licencias es favorable: casi todo lo relevante es MIT, Apache-2.0, ISC o BSD-3 y se puede reutilizar. Lo copyleft, que no conviene incorporar a un ERP propietario, es el módulo Odoo de martinezint (AGPL-3.0), joefact (GPL-3.0) y eInvoice (GPL-3.0). Los repos sin licencia (laravel-greenter, PeruBilling, xhandler-python según la API) no se pueden reutilizar legalmente sin permiso.

### Gaps
- No revisé el módulo oficial `l10n_pe_edi` de Odoo ni su licencia (podría ser enterprise). Hay un clon local `odoo_l10n_pe` que otro investigador cubre.
- No hallé implementaciones CPE completas en ERPNext ni Dolibarr; no busqué en GitLab.
- La firma RSA-SHA256 de sunat-ubl (Python) frente a la RSA-SHA1 de los demás no la contrasté con la especificación vigente de SUNAT.
- No verifiqué las cifras de pruebas que declaran cpeforge y Kembec (son afirmaciones del propio README).

## 3. ¿Quién implementa GRE REST (token, envío, consulta de ticket)?

### Takeaway
GRE REST con token OAuth (`api-seguridad.sunat.gob.pe/v1/clientessol/{client_id}/oauth2/token/`), envío y consulta de ticket a `api-cpe.sunat.gob.pe/v1/contribuyente/gem` está implementado en: thegreenter/gre-api (PHP, MIT, el más usado), xhandler-rust y xhandler-java (Apache-2.0), GasperSoft.SUNAT `ClientGRE` (C#, MIT), villano14/sunat-go (Go, MIT), cpeforge-gre-api (Rust, MIT), Kembec SDK (solo remitente 09), fractuyo (JS, ISC), alonso804/sunat-sdk (TS, remitente, "probada en producción"), Xpertik/xfep-gre (Python) y el módulo Odoo 18 de martinezint (AGPL).

### Cited Findings
- thegreenter/gre-api: MIT, 6★, último commit 2026-11-29, tags v2.0.0, v1.1.0 y v1.0.x. "Cliente PHP para la nueva plataforma de Guías de Remisión Electrónica (GRE) de SUNAT", PHP 8.1 o superior. `AuthApi::getToken('password', 'https://api-cpe.sunat.gob.pe', client_id, client_secret, RUC+usuarioSOL, clave)`, `CpeApi` con `CpeDocument` (`nomArchivo`, `arcGreZip` en base64, `hashZip` SHA-256). Incluye `openapi.yaml`, guía UPGRADE-2.0 y CI. Packagist: 116 243 descargas en total y 20 770 al mes — [README gre-api](https://github.com/thegreenter/gre-api), [Packagist](https://packagist.org/packages/greenter/gre-api)
- Greenter integra GRE vía `Greenter\Api\ApiFactory` / `GreSender` (en v6 pasan a `Greenter\Ws\Api\*`) y en v6 corrige la vigencia del token si SUNAT omite `expires_in` — [UPGRADE-6.0.md](https://github.com/thegreenter/greenter/blob/master/UPGRADE-6.0.md), [commit #312](https://github.com/thegreenter/greenter/commits/master)
- Lycet expone `AUTH_URL`, `API_URL`, `CLIENT_ID` y `CLIENT_SECRET` por empresa para GRE, con nota de pruebas en issue #605 — [README lycet](https://github.com/giansalex/lycet)
- xhandler-rust (`rest.rs`: token en api-seguridad con `grant_type=password`, scope api-cpe, envío a `/v1/contribuyente/gem`) y xhandler-java (`SunatClient` y fixtures `token.json`, `send_file_rest.json`, `verify_ticket_rest*.json`, `send_file_rest_error_code_in_header.json`) — [xhandler-rust](https://github.com/project-openubl/xhandler-rust), [xhandler-java](https://github.com/project-openubl/xhandler-java)
- GasperSoft `ClientGRE`: `EnviarDocumento`, `ObtenerEstado(ticket)`, scope `https://api-cpe.sunat.gob.pe` — [ClientGRE.cs](https://github.com/GasperSoft/GasperSoft.SUNAT/blob/master/GasperSoft.SUNAT/ClientGRE.cs)
- sunat-go: `GREClient.BuildDespatch`, `SendDespatch`, `DespatchStatus`; "REST + OAuth2"; 09 y 31 — [README](https://github.com/villano14/sunat-go)
- cpeforge: crate `cpeforge-gre-api` 0.2.1 con caché de tokens por empresa y ambiente — [README](https://github.com/alvarez25leo/cpeforge)
- alonso804/sunat-sdk afirma que "SUNAT no tiene ambiente de pruebas para la GRE" y que la probó en producción — [README](https://github.com/alonso804/sunat-sdk); en cambio, xhandler-rust y lycet sí documentan configuraciones beta y de pruebas para guías ([lycet issue #605](https://github.com/giansalex/lycet/issues/605)), así que es un punto en conflicto.
- martinezint/odoo18-peru-localization: `l10n_pe_edi_gre` "GRE 2.0 REST + OAuth2 … cron" con polling cada 15 min; la 31 está pendiente — [README](https://github.com/martinezint/odoo18-peru-localization)

### Inferences
- gre-api tiene un `openapi.yaml` y xhandler-java tiene fixtures JSON de request y response del flujo REST. Juntos son la mejor especificación ejecutable de GRE REST para escribir tests propios.
- El patrón común en todos: caché del token por RUC y ambiente con margen ante `expires_in` ausente, envío asíncrono que devuelve `numTicket` y polling programado (cron o worker). Conviene diseñarlo así en el ERP.

### Gaps
- No pude leer el Manual_Servicios_GRE.pdf oficial (403), así que no confirmé el estado actual de la beta de GRE ni el contrato exacto de errores.
- No verifiqué si fractuyo implementa la consulta de ticket GRE por REST o por otro canal; solo vi `handleTicket` y `INDEX_TOKEN` en el README.

## 4. ¿Cuáles sirven de referencia de diseño y cuáles como código reutilizable?

### Takeaway
Para reutilizar como código: Greenter (si el ERP o un microservicio usa PHP; MIT y probado en producción) y gre-api para GRE. Lycet sirve como microservicio REST listo si se acepta PHP. En la JVM, xhandler-java (Apache-2.0) cuando salga v6 estable, o 5.1.1 hoy. En .NET, GasperSoft.SUNAT (MIT). Como referencia de diseño: OpenUBL v6 (núcleo único con bindings y fixtures de conformidad), los modelos, plantillas y cpe-validator de Greenter v6, y cpeforge y sunat-go por su tratamiento de errores, estados tributarios y seguridad. Lo AGPL o GPL (Odoo de martinezint, joefact) solo se lee, no se copia.

### Cited Findings
- Greenter: MIT, unas 379★, más de un millón de descargas de xmldsig y releases regulares en 2026 — [GitHub](https://github.com/thegreenter/greenter), [Packagist](https://packagist.org/packages/greenter/xmldsig)
- xhandler-java: Apache-2.0, en Maven Central, extensiones Quarkus, Spring y Jakarta; v6 en alpha — [README](https://github.com/project-openubl/xhandler-java)
- GasperSoft.SUNAT: MIT, en NuGet, "Proyecto en producción y con mantenimiento activo" (declaración del autor) — [README](https://github.com/GasperSoft/GasperSoft.SUNAT)
- cpeforge: `TaxStatus` (aceptado, con observaciones, rechazado, pendiente), `Decimal` en todos los importes, fechas con zona horaria de Lima, XML leído sin DTD y TLS verificado — [README](https://github.com/alvarez25leo/cpeforge)
- Kembec: "Todos los lenguajes usan el mismo motor por dentro" (Rust); reenvío del mismo XML firmado cuando no hay veredicto — [README](https://github.com/Kembec/facturacion-electronica-sunat-sdk)

### Inferences
- Recomendación de estudio, en orden: (1) Greenter v6 `packages/ws` y gre-api para los flujos SOAP y REST y el manejo del CDR; (2) los fixtures `testdata/conformance` de xhandler-java y rust como casos de prueba; (3) cpe-validator y sunat-catalog para validaciones previas; (4) cpeforge y sunat-go para el modelo de errores y estados; (5) el módulo Odoo de martinezint, solo como referencia funcional de integración ERP (crons de tickets, stock.picking a GRE), sin copiar código.
- Si el ERP no es PHP, una opción pragmática es correr Lycet o Greenter como microservicio aislado (MIT) mientras madura una librería nativa.

### Gaps
- No hay datos públicos de cuántas empresas usan cada librería en producción, más allá de las descargas en los registros.
- No evalué la cobertura de tests de Greenter ni de xhandler (no se clonó ni ejecutó nada nuevo).
