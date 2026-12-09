# Implementaciones open source de SIRE (RVIE/RCE) y PLE en Perú — estado al 2026-12-08

Método: metadatos y árboles de archivos con la API de GitHub (`gh api`, sin clonar), lectura de archivos fuente puntuales, npm/PyPI/crates.io, fichas de apps.odoo.com y búsqueda web. Las fechas de "último commit" salen del endpoint `commits` de cada repo el 2026-12-08. Las estrellas son las de GitHub ese día. No pude descargar los manuales oficiales SIRE v32/v29: cpe.sunat.gob.pe devolvió 403 (WAF) a WebFetch y a curl. Por eso la conformidad con los manuales se verificó solo contra lo que dicen los propios repos.

## 1. Inventario: URL, lenguaje, licencia, último commit, estrellas y cobertura

### Takeaway
No hay ninguna implementación madura ni con comunidad: el repo SIRE más popular tiene 106 estrellas y el resto tiene entre 0 y 7. Ninguno declara seguir el manual SIRE Ventas v32 ni el Compras v29. Las referencias más útiles son `crafter-research/sunat-cli` (TUS + tickets, MIT), `yefrinoscar/sunat-sire` (descarga de propuesta + tickets, bien testeado, pero sin licencia) y `contaperu/contaperu` (describe la API como datos y genera TXT SIRE y PLE 5.1/5.3, MIT).

### Cited Findings

**Manuales oficiales vigentes**
- En el portal CPE de SUNAT están publicados "Manual de servicios Web Api - SIRE_Ventas v32" y "SIRE_Compras v29", ambos en la carpeta `2026-10`. También aparecen las versiones RVIE v30 (2026-06) y v31_1 (2026-09) — [Ventas v32](https://cpe.sunat.gob.pe/sites/default/files/2026-10/Manual%20de%20servicios%20Web%20Api%20-%20SIRE_Ventas%20v32.pdf); [Compras v29](https://cpe.sunat.gob.pe/sites/default/files/2026-10/Manual%20de%20servicios%20Web%20Api%20-%20SIRE_Compras%20v29.pdf); [RVIE v31_1](https://cpe.sunat.gob.pe/sites/default/files/2026-09/Manual%20del%20servicio%20API%20del%20Registro%20de%20Ventas%20e%20Informaci%C3%B3n%20Electr%C3%B3nica.%20v31_1.pdf)

**Pistas conocidas**
- `yefrinoscar/sunat-sire`: TypeScript (Bun, con UI Astro en Cloudflare Workers). **Sin licencia.** Último commit el 2026-08-25 ("Cursor: Apply local changes for cloud agent (#6)"), 1 estrella, creado el 2026-08-23. El README lo define como "GET-only CLI for SUNAT SIRE RVIE ingresos". Tiene tests unitarios por módulo: `sire.test.ts`, `ticket.test.ts`, `rvie-file.test.ts`, `rce-file.test.ts`, `periodo.test.ts` y `worker.test.ts` — [repo](https://github.com/yefrinoscar/sunat-sire)
  - Endpoints en `src/sire.ts`:
    - token `.../v1/clientessol/{clientId}/oauth2/token/` con `grant_type: "password"`
    - `rvierce/padron/web/omisos/{codLibro}/periodos`
    - `rvie/propuesta/web/propuesta/{periodo}/exportapropuesta?codTipoArchivo=0`
    - `rce/propuesta/web/propuesta/{periodo}/exportacioncomprobantepropuesta?codTipoArchivo=0&codOrigenEnvio=2`
    - polling en `rvierce/gestionprocesosmasivos/web/masivo/consultaestadotickets?numTicket=...`
    - descarga en `rvierce/gestionprocesosmasivos/web/masivo/archivoreporte`
  - Reintenta ante HTTP 429 y corta el polling a los 5 minutos — [src/sire.ts](https://github.com/yefrinoscar/sunat-sire/blob/main/src/sire.ts)
- `ruizsanchezmonica/sunat-pysire`: Python (paquete `uv`/`pyproject`) con frontend en TypeScript. **GPL-3.0.** Último commit el 2026-04-10; `pushed_at` 2026-06-09; 1 estrella. Es un "cliente local" que sincroniza las propuestas de compras y ventas y, opcionalmente, el detalle CPE y la descarga de PDF/XML. Trae API en `127.0.0.1` sin autenticación, UI web y CLI (`--period`, `--range`, `--only sales`, `--enqueue-files`). Tiene tests solo del frontend (`*.test.ts`). No tiene carga, aceptación ni preliminar — [repo](https://github.com/ruizsanchezmonica/sunat-pysire)
- `SwodLore/API-SIRE`: Go (resty). **Sin licencia.** Último commit el 2025-12-28 (docs), 4 estrellas, 1 fork. Es la API REST que cubre más endpoints RVIE y RCE:
  - propuesta: `exportapropuesta`, `aceptapropuesta`, `complementoindividual`, `eliminacomprobante`, `retiracomprobante`
  - preliminar: `registrapreliminar`, `eliminapreliminar`, `reportepreliminar`
  - reemplazo: `eliminarreemplazo`
  - reportes: no incluidos, inconsistencias, casillas, CAR, resumen, estadístico, omisos, constancia
  - RCE: ajustes posteriores y no domiciliados
  - carga: `receptorpropuesta/.../upload`, `receptorpreliminar/.../upload`, `receptorajustesposteriores/.../upload`
  - No tiene tests — [repo](https://github.com/SwodLore/API-SIRE); [VENTAS/services](https://github.com/SwodLore/API-SIRE/blob/main/VENTAS/services/services.go)

**Otros repos SIRE encontrados**
- `crafter-research/sunat-cli`: TypeScript. **MIT.** 106 estrellas; último commit el 2026-08-30. Es un "Agent-first CLI for SUNAT tax automation" y su comando `sire` cubre RVIE y RCE.
  - Archivos: `src/sunat-rest/sire.ts`, `src/sunat-rest/tus.ts`, `SIRE-RESEARCH.md`; tests `sire.test.ts` y `tus.test.ts`; script `smoke-sire-propuesta.sh`.
  - Su `LIMITATIONS.md` dice: "All endpoints follow Manual de Servicios Web Api SIRE Ventas v22 (March 2024)", "Never tested against real SIRE" y que tiene un cliente TUS 1.0.0 con 15 tests unitarios — [repo](https://github.com/crafter-research/sunat-cli); [LIMITATIONS.md](https://github.com/crafter-research/sunat-cli/blob/main/packages/cli/LIMITATIONS.md)
- `contaperu/contaperu`: Python. **MIT.** 7 estrellas, 3 forks; último commit el 2026-12-06; CI con GitHub Actions (`tests.yml`) y muchos tests con fixtures golden.
  - **No es un cliente de red:** "El motor no sale a la red y no va a salir: esto NO es un cliente, es la descripción de una API ajena". `datos/sunat/sire_api.json` describe rutas, métodos, parámetros, TUS y estados de ticket, con `actualizado_al` 2026-11-01. Las fuentes que cita son "SIRE_Compras v28 (13-ago-2025)" y "SIRE_Ventas v29 (17-feb-2026)".
  - Genera el TXT de reemplazo RVIE/RCE (driver `sire`), no domiciliados 080500 y el PLE 5.1/5.3 — [repo](https://github.com/contaperu/contaperu); [sire_api.json](https://github.com/contaperu/contaperu/blob/main/contaperu/datos/sunat/sire_api.json)
- `Cesarius1970/sunat_sire`: Rust (crate `sunat_sire` 0.2.1 en crates.io, actualizado el 2026-09-22, 41 descargas). **MIT o Apache-2.0.** 0 estrellas.
  - Módulos: auth OAuth, RVIE/RCE (propuesta, generador), tickets (polling), TUS, nomenclatura de 33 caracteres, ZIP con SHA-256.
  - No se ve carpeta `tests/` en el árbol — [repo](https://github.com/Cesarius1970/sunat_sire); [crates.io](https://crates.io/crates/sunat_sire)
  - Existe además un port a Dart, `Cesarius1970/sunat_sire_dart` (MIT, push el 2026-12-01) — [repo](https://github.com/Cesarius1970/sunat_sire_dart)
- `Jauya/sunat-go`: Go. **MIT.** 0 estrellas; último commit el 2026-11-21. Cubre OAuth2, UBL y SOAP. Su `sire/client.go` solo implementa `GetPeriods` — [repo](https://github.com/Jauya/sunat-go); [sire/client.go](https://github.com/Jauya/sunat-go/blob/main/sire/client.go)
- `Mathyu-s-Solutions/sunat-api`: TypeScript. **MIT.** Es el SDK de un servicio de pago de terceros (`sunat.mathyusolutions.com`), no habla con SUNAT directamente: `sunat.sire.purchases/sales({period})` — [repo](https://github.com/Mathyu-s-Solutions/sunat-api)
- Repos C# de 2023, triviales: `vega012/conexion_SIRE` y `vega012/ListarPeriodoSIRE` (0 estrellas) — [conexion_SIRE](https://github.com/vega012/conexion_SIRE)

**Odoo**
- `martinezint/odoo18-peru-localization`: Python, Odoo 18 CE. **AGPL-3.0.** 3 estrellas; último commit el 2026-05-19 ("feat(l10n_pe_ple): PLE 12.1 + 13.1 Inventario Permanente + 9.1 Activos Fijos").
  - Incluye `l10n_pe_sire` y `l10n_pe_ple`, además de EDI, GRE, retenciones y detracciones.
  - `l10n_pe_sire` (`services/sunat_sire_rest.py`) usa:
    - `grant_type: "client_credentials"` para el token SIRE
    - la ruta RVIE `.../exportarpropuesta` (los demás repos usan `exportapropuesta`)
    - el ticket en `/{libro}/propuesta/web/consultaticket/{ticket}`
    - un host beta `api-sire-beta.sunat.gob.pe`
  - Tiene tests por módulo — [repo](https://github.com/martinezint/odoo18-peru-localization); [sunat_sire_rest.py](https://github.com/martinezint/odoo18-peru-localization/blob/main/addons/l10n_pe_sire/services/sunat_sire_rest.py)
- `confluxperu/odoo_edi_conflux`: rama 16.0, último commit el 2024-01-16, **sin licencia**. Solo tiene módulos PSE de facturación electrónica; no encontré archivos SIRE ni PLE en su árbol — [repo](https://github.com/confluxperu/odoo_edi_conflux)
- `odoope`: no aparece como organización activa. Solo hay repos sueltos y viejos (`Marroco93/odoope_ruc_validation` de 2016, un mirror de `odoope_toponyms` de 2020) — [búsqueda GitHub, ejemplo](https://github.com/csantv/odoope_toponyms)
- Odoo Apps, todos **OPL-1, de pago y propietarios**:
  - `l10n_pe_sunat_sire` (Pokutsoft, USD 150.77, Odoo 18/19, actualizado el 2026-07-02): token OAuth2, polling asíncrono de tickets, aceptar y reemplazar RVIE, registro RCE; no menciona TUS — [ficha](https://apps.odoo.com/apps/modules/18.0/l10n_pe_sunat_sire)
  - `aerya_pe_sire` (Aerya, USD 86.41, Odoo 17–20): genera TXT/ZIP RVIE (33 campos) y RCE (41 campos), pero no envía por API; además PLE 5.1, 6.1, 5.3 y 3.17 — [ficha](https://apps.odoo.com/apps/modules/18.0/aerya_pe_sire)
  - `l10n_pe_ple_reports` (OPerú, USD 63.99, Odoo 15–19): genera TXT/XLSX sin detallar los códigos de libro y pide créditos si un libro supera 30 registros — [ficha](https://apps.odoo.com/apps/modules/18.0/l10n_pe_ple_reports)
  - `flexigo_peru_sunat_sire_rvie_rce_reconciliation_module` (conciliación, v19) — [ficha](https://apps.odoo.com/apps/modules/19.0/flexigo_peru_sunat_sire_rvie_rce_reconciliation_module)
- La documentación oficial de Odoo para Perú menciona `l10n_pe_reports` con PLE 5.1, 6.1, 1.1 y 1.2. Esto viene del resumen de un buscador; no abrí la página — [Odoo docs Perú](https://www.odoo.com/documentation/18.0/es/applications/finance/fiscal_localizations/peru.html)

**ERPNext**
- Solo hay localizaciones abandonadas: `liberorbis/erpnext-peru` (GPL-2.0, último push en 2015) y `Blaiberg-Desarrollador/ERPNextPeru` (GPL-3.0, 2019). Ninguna tiene SIRE — [erpnext-peru](https://github.com/liberorbis/erpnext-peru)

**Paquetes**
- PyPI: los nombres `sunat-sire`, `sire-sunat`, `pysire`, `sunat-pysire`, `sunatsire`, `python-sire` y `sunat-ple` devuelven 404 — [PyPI](https://pypi.org/)
- npm: la búsqueda "sunat sire" no devuelve ningún paquete dedicado a SIRE Perú. `@ramiidv/arca-sire` es del SIRE argentino de ARCA, no confundir — [npm](https://www.npmjs.com/package/@ramiidv/arca-sire)
- Postman: no encontré colecciones públicas verificables.

### Inferences
- El ecosistema es muy joven: casi todo es de 2026, de 0–7 estrellas y de un solo autor. Varios repos se escribieron con asistentes de IA (commits de "Cursor" en yefrinoscar; carpetas `.agents`/`graphify` en Cesarius1970). Hay que tratarlos como borradores, no como librerías probadas.
- Para un ERP propio, lo más sensato es escribir el cliente nosotros contra el manual v32/v29 y usar estos repos como contraste de rutas y casos borde.

### Gaps
- No pude leer los manuales v32 y v29 (403), así que no puedo confirmar qué rutas o parámetros cambiaron frente a v22/v28/v29, que es lo que citan los repos.
- No verifiqué los endpoints de `ruizsanchezmonica/sunat-pysire` (no aparecieron en los archivos que revisé: `downloads.py`, `extractors/sire.py`).
- No confirmé el contenido exacto de `l10n_pe_reports` (Enterprise) en la página de Odoo.

## 2. ¿Quién implementa bien la carga TUS y el polling de tickets?

### Takeaway
Las implementaciones TUS reales (POST/HEAD/PATCH, metadata en base64) son dos: `crafter-research/sunat-cli` (TS, MIT, con tests, nunca probada en vivo) y `Cesarius1970/sunat_sire` (Rust). Para tickets, la ruta que coincide entre repos (`consultaestadotickets` + `archivoreporte`) la usan yefrinoscar, contaperu, crafter y SwodLore. Cesarius, martinezint y Jauya usan rutas que no coinciden con el resto, y SwodLore "sube" sin TUS.

### Cited Findings
- **crafter-research/sunat-cli**:
  - Cliente TUS 1.0.0 propio con 15 tests unitarios (POST/PATCH/HEAD, chunking, metadata base64) y chunk de 8 MB por defecto.
  - Límite de 6 GB "per SUNAT spec (Manual error 1346)".
  - Claves requeridas: `filename, filetype, perTributario, codOrigenEnvio (=2), codProceso, codTipoCorrelativo (=01), nomArchivoImportacion, codLibro`.
  - Advierte: "ticket extraction from the upload Location URL is best-effort… If numTicket comes back empty… the operator must poll consultaestadotickets manually".
  - Avisa que SUNAT no permite consumir la API SIRE desde un cliente web (CORS) — [LIMITATIONS.md](https://github.com/crafter-research/sunat-cli/blob/main/packages/cli/LIMITATIONS.md)
- **contaperu** (sin cliente) documenta TUS 1.0.0:
  - Mismas 9 claves de metadata; `filetype` `application/zip`; `codTipoCorrelativo` "01".
  - "Los valores de la metadata van en base64 y las claves en claro; si falta una, la subida se acepta y el ticket termina en error".
  - Reenviar un nombre de archivo ya enviado responde 1024, lo que funciona como idempotencia.
  - El manual afirma que el cliente TUS "debe ser desarrollado en JAVA", y contaperu lo refuta — [sire_api.json](https://github.com/contaperu/contaperu/blob/main/contaperu/datos/sunat/sire_api.json)
- **contaperu**, estados de ticket: "El anexo documenta del 01 al 06; en producción se han observado 07, 08 y 10 que no figuran en ninguno". Un código desconocido se trata como "seguir sondeando", no como error, porque "no hay webhooks" — [contaperu/sunat/tickets.py](https://github.com/contaperu/contaperu/blob/main/contaperu/sunat/tickets.py)
- **yefrinoscar/sunat-sire**, polling:
  - `consultaestadotickets?numTicket=` lee `codEstadoProceso` o `detalle.codEstadoEnvio`.
  - Estado "04" + archivo = listo; también trata "06" y los reportes vacíos.
  - Timeout de 5 minutos y reintento ante 429; luego descarga por `archivoreporte` con `nomArchivoReporte`/`codTipoArchivoReporte`.
  - No sube archivos — [src/ticket.ts](https://github.com/yefrinoscar/sunat-sire/blob/main/src/ticket.ts); [src/sire.ts](https://github.com/yefrinoscar/sunat-sire/blob/main/src/sire.ts)
- **Cesarius1970/sunat_sire**:
  - TUS 1.0.0 completo (POST con `Upload-Length`/`Upload-Metadata`, `Location` relativo o absoluto, HEAD de offset, PATCH `application/offset+octet-stream`, chunks de 5 MB, reintentos).
  - Su metadata incluye `hash` y `numRuc` además de `filename`, `filetype` y `perTributario`; no comprobé si envía las 9 claves que exige SUNAT según crafter y contaperu.
  - El polling consulta `/rvierce/gestionprocesos/web/procesos/consulta/proceso?numTicket=`, distinto de `consultaestadotickets`.
  - El README usa un ambiente `PruebasBeta` — [sire_cliente_tus.rs](https://github.com/Cesarius1970/sunat_sire/blob/main/src/sire_tus/sire_cliente_tus.rs); [sire_polling_ticket.rs](https://github.com/Cesarius1970/sunat_sire/blob/main/src/sire_tickets/sire_polling_ticket.rs)
- **SwodLore/API-SIRE**:
  - Las "cargas" (`receptorpreliminar/.../upload`, `receptorpropuesta/.../upload`) hacen un POST `application/x-www-form-urlencoded` con los campos de metadata como formulario. **No envían los bytes del archivo ni usan TUS.**
  - El ticket se consulta una sola vez (`consultaestadotickets?perIni&perFin&page&perPage&numTicket`), sin bucle — [COMPRAS/services](https://github.com/SwodLore/API-SIRE/blob/main/COMPRAS/services/services.go)
- **martinezint `l10n_pe_sire`**:
  - Token con `client_credentials`, aunque contaperu sostiene que el SIRE "exige la Clave SOL en cada pase (`password`)" y yefrinoscar, crafter y SwodLore usan `password`.
  - Ticket en `.../{libro}/propuesta/web/consultaticket/{ticket}`.
  - No tiene carga — [sunat_sire_rest.py](https://github.com/martinezint/odoo18-peru-localization/blob/main/addons/l10n_pe_sire/services/sunat_sire_rest.py); [sire_api.json](https://github.com/contaperu/contaperu/blob/main/contaperu/datos/sunat/sire_api.json)
- **Jauya/sunat-go**: periodos en `{base}/{libro}/rvierce/padron/v1/periodos/{codLibro}`; los otros repos usan `rvierce/padron/web/omisos/{codLibro}/periodos` — [sire/client.go](https://github.com/Jauya/sunat-go/blob/main/sire/client.go)

### Inferences
- Reutilizable como diseño para TUS: crafter (`tus.ts` + tests) y la descripción de contaperu (claves, base64, idempotencia por nombre, error 1024).
- Reutilizable para el polling: la máquina de estados de yefrinoscar (04/06/vacío/timeout/429) combinada con la regla de contaperu de seguir sondeando ante códigos desconocidos (07/08/10).
- La obtención del `numTicket` después de una carga TUS sigue sin resolverse en todos los repos.
- martinezint, Cesarius y Jauya no deben tomarse como referencia de rutas sin validarlas contra el manual v32/v29.

### Gaps
- Sin el manual v32/v29 no puedo afirmar cuál ruta de ticket es la canónica hoy. La coincidencia entre 4 repos independientes es evidencia indirecta.
- No hay registro público de una carga TUS exitosa en producción en ningún repo.

## 3. Generadores PLE: qué formatos cubren y cuán confiables son

### Takeaway
La cobertura PLE open source es parcial:
- **5.1 y 6.1:** solo martinezint (AGPL), con tests.
- **5.1 y 5.3:** contaperu (MIT), en producción según su autor.
- **1.1 y 1.2 (caja y bancos):** no hay implementación abierta; solo Odoo Enterprise.
- **7.1 (activos):** nadie lo implementa; martinezint rotula activos como 9.1/090100.
- **3.x:** martinezint 3.1; Aerya 3.17 (propietario).
- **12.1 y 13.1:** martinezint.

### Cited Findings
- **martinezint `l10n_pe_ple`**:
  - Generadores `ple_3_1_inventario`, `ple_5_1_diario`, `ple_6_1_mayor`, `ple_8_1_compras`, `ple_9_1_activos`, `ple_12_1_inv_fisico`, `ple_13_1_inv_valorizado`, `ple_14_1_ventas` y `ple_filename`, cada uno con su test.
  - Códigos de libro: 140100, 080100, 080200, 050100, 050300, 060100, 030100, **090100 (activos)**, 120100, 130100.
  - El docstring arma el nombre `LE<RUC><AÑO><MES><DIA><LIBRO><OPER><INDOPS><MONEDA><MIX>.txt` con el ejemplo de 33 caracteres `LE20131312955202604001401000111111.txt` — [ple_filename.py](https://github.com/martinezint/odoo18-peru-localization/blob/main/addons/l10n_pe_ple/services/ple_filename.py)
  - Contradicción interna: el `README.rst` del módulo dice "Estado: ⚪ Placeholder. Implementación pendiente", pero el último commit agrega 12.1/13.1/9.1 — [README.rst](https://github.com/martinezint/odoo18-peru-localization/blob/main/addons/l10n_pe_ple/README.rst)
  - Su generador "9.1 Activos Fijos" usa una "versión esencial, 18 columnas" y depende de `account_asset_management` (OCA) o de `account_asset` (Enterprise) — [ple_9_1_activos.py](https://github.com/martinezint/odoo18-peru-localization/blob/main/addons/l10n_pe_ple/services/ple_9_1_activos.py)
- **contaperu**: drivers `ple` (Libro Diario 5.1, código 050100) y `ple_plan` (5.3, detalle del plan contable). El README dice: "el motor lleva un año generando el Excel de CONCAR y el TXT del SIRE de empresas reales" — [README](https://github.com/contaperu/contaperu); [drivers/ple/txt.py](https://github.com/contaperu/contaperu/blob/main/contaperu/drivers/ple/txt.py)
- **Cesarius1970/sunat_sire**: genera nombres de 33 caracteres para SIRE, por ejemplo `LE2012345678920260900140400021112.txt` (RVIE 140400) — [README](https://github.com/Cesarius1970/sunat_sire)
- **HectorWatanabe/sunat-ple**: PHP, MIT, último commit el 2026-07-01. Registros `RegistroCompras81/82` y `RegistroVentas141/142`; solo tiene tests de 8.1 — [repo](https://github.com/HectorWatanabe/sunat-ple)
- **lyscont/simulador-ple**: simulador académico que valida TXT de los formatos 3.1 y 3.20 (HTML) — [repo](https://github.com/lyscont/simulador-ple)
- **Generadores antiguos**: `dyland30/LibrosElectronicos` (JS, 2013), `dyland30/LibElectSunat` (Java, 2014) y `Carlos-Macedo/sunatple` (Ruby, 2016); todos obsoletos — [LibrosElectronicos](https://github.com/dyland30/LibrosElectronicos)
- **aerya_pe_sire** (OPL-1): PLE 5.1, 6.1, 5.3 y 3.17 con estructuras "PLE 5.0" según RS 286-2009 y RS 361-2015; excluye las correcciones de estado 9 y los otros formatos de Inventarios y Balances — [ficha](https://apps.odoo.com/apps/modules/18.0/aerya_pe_sire)

### Inferences
- Que martinezint use el código 090100 para activos fijos parece un error: en la tabla PLE, el Registro de Activos Fijos es el formato 7.1 (070100) y el 9.1 corresponde a otro registro. Lo infiero de mi conocimiento de la tabla de libros PLE; no lo verifiqué en esta sesión contra el anexo oficial. Hay que confirmarlo antes de usar ese código.
- Sobre caja 1.1/1.2, Inventarios y Balances 3.2–3.20 completos y activos 7.1: no hay código abierto confiable, así que habrá que implementarlos desde los anexos de la RS 286-2009 y sus modificatorias.

### Gaps
- No verifiqué campo por campo ninguno de los generadores contra los anexos oficiales.
- No encontré generadores abiertos de 1.1, 1.2 ni 7.1.

## 4. Diseño de referencia vs. código reutilizable (licencias)

### Takeaway
Solo se puede copiar código de los repos MIT/Apache:
- crafter-research/sunat-cli
- contaperu
- Cesarius1970/sunat_sire
- Jauya/sunat-go
- HectorWatanabe/sunat-ple

Los repos sin licencia (yefrinoscar, SwodLore, conflux) son "todos los derechos reservados" y sirven solo como lectura. La GPL-3.0 (pysire) obliga a liberar el código si se distribuye. La AGPL-3.0 (martinezint) obliga también si se ofrece como servicio en red. Los módulos OPL-1 de Odoo Apps no se pueden redistribuir.

### Cited Findings
- Licencias verificadas con la API de GitHub el 2026-12-08:
  - **MIT:** contaperu, crafter-research/sunat-cli, Jauya/sunat-go, HectorWatanabe/sunat-ple, Mathyu-s-Solutions/sunat-api.
  - **MIT o Apache-2.0:** Cesarius1970/sunat_sire (el repo declara Apache-2.0; los archivos llevan `SPDX: MIT OR Apache-2.0`).
  - **GPL-3.0:** ruizsanchezmonica/sunat-pysire.
  - **AGPL-3.0:** martinezint/odoo18-peru-localization.
  - **Sin licencia:** yefrinoscar/sunat-sire, SwodLore/API-SIRE, confluxperu/odoo_edi_conflux.
  - Fuentes: [contaperu](https://github.com/contaperu/contaperu); [sunat-pysire](https://github.com/ruizsanchezmonica/sunat-pysire); [martinezint](https://github.com/martinezint/odoo18-peru-localization); [yefrinoscar](https://github.com/yefrinoscar/sunat-sire)
- La licencia OPL-1 de OPerú limita el uso a licencias compradas y prohíbe publicar, distribuir, sublicenciar o vender copias — [ficha l10n_pe_ple_reports](https://apps.odoo.com/apps/modules/18.0/l10n_pe_ple_reports)
- contaperu se presenta como "Licencia MIT. Se dona a la comunidad contable peruana" y publica un contrato HTTP (OpenConta, OpenAPI 3.1) — [README](https://github.com/contaperu/contaperu)

### Inferences
- Para un ERP SaaS propio, la recomendación es:
  - Copiar o adaptar de crafter (TUS), contaperu (catálogos SIRE/PLE, estados de ticket) y Cesarius (nomenclatura, ZIP+SHA-256), conservando el aviso de copyright MIT/Apache.
  - Usar yefrinoscar y SwodLore solo como referencia de rutas y casos borde, sin copiar código.
  - No incorporar código AGPL de martinezint, que solo se puede incorporar si el ERP se publica bajo AGPL.
- Ningún repo reemplaza la lectura del manual v32/v29. Conviene pedir los PDF desde un navegador (el WAF bloqueó el acceso automatizado) y fijar en el código la versión del manual contra la que se valida.

### Gaps
- No hay asesoría legal. Las implicancias de las licencias son la lectura estándar de cada licencia, no un análisis jurídico.
