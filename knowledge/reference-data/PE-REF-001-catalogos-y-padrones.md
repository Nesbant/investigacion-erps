---
id: PE-REF-001
titulo: Catálogos CPE/GRE versionados, padrones SUNAT, ubigeo, tipos de documento de identidad y dígito verificador del RUC
dominio: datos-de-referencia
modulos: [maestros, ventas, compras, facturacion-electronica, guias, tesoreria]
normas:
  - RS 097-2012/SUNAT, Anexo 8 (catálogos CPE) y modificatorias
  - Excel "Reglas de validación de los comprobantes electrónicos" 26.08.2026 (SUNAT)
  - Excel "Validaciones de la guía de remisión electrónica" 06.11.2026 (SUNAT)
  - RS 000112-2021/SUNAT, Anexo 1, tablas 1 y 5 (tipos de documento y módulo 11)
  - RS 000040-2022/SUNAT, Anexo, tabla 12
vigente_desde: 2026-08-26   # versión del Excel CPE inventariada
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/repos/thegreenter_sunat-catalog (inventario; nivel C)
  - sources/oficial/padron-agentes-retencion.zip
  - sources/oficial/padron-buenos-contribuyentes.zip
  - sources/texto/rs-112-2021-anexo.txt
  - sources/texto/rs-040-2022-anexo.txt
  - research/informes/conocimiento-erp-mercado-peruano/notas/datos_referencia_y_open_source.md (secundario)
---

Uso: validaciones de [[PE-ACC-004]] (RUC con módulo 11, tipos de documento) y tablas de [[PE-ACC-005]]. Obligados al SIRE: [[PE-ACC-001]]. Cambios de catálogos de 2027: [[PE-CPE-001]].

## Definición funcional

Datos maestros que el ERP debe tener localmente, con versión y fecha de corte:

1. Catálogos de CPE y GRE de SUNAT.
2. Padrón reducido del RUC (estado y condición de domicilio).
3. Padrones de agentes de retención, percepción y buenos contribuyentes.
4. Ubigeo.
5. Tipos de documento de identidad y la validación del RUC.

## Ámbito y condiciones

### 1. Catálogos CPE y GRE

- Siguen siendo el **Anexo 8 de la RS 097-2012/SUNAT**; la versión operativa está en los Excel de reglas de validación de cpe.sunat.gob.pe (notas de investigación, nivel A/C).
- cpe.sunat.gob.pe responde 403 con desafío de Cloudflare a la descarga automatizada (comprobado el 2026-12-04 con `cpe.sunat.gob.pe/estructura-de-archivos`). La descarga es **manual** (ver `sources/urls-manual.txt`).
- Inventario tomado de `greenter/sunat-catalog` v1.0.0, generado desde los Excel (nivel C):

| Fuente | Archivo de SUNAT | Versión | SHA-256 del Excel (según Greenter) | Catálogos |
|---|---|---|---|---|
| CPE | `Reglas de validación 26.08.2026.xlsx` | 26.08.2026 | `cb5e871cfe3b81ab…` | 41 |
| GRE | `ValidacionesGREv20261106_publicacion_v1.0.xlsx` | 06.11.2026 | `5e1aed6df969afaf…` | 14 |

Catálogos CPE (Excel 26.08.2026): 01 tipo de documento (41 códigos) · 02 monedas (ISO 4217) · 03 unidades de medida (UN/ECE Rec. 20 rev. 13) · 04 países (ISO 3166-1) · 05 tributos (10) · 06 documento de identidad (13) · 07 afectación del IGV (19) · 08 sistema ISC (3) · 09 tipo de NC (13) · 10 tipo de ND (6) · 11 valor de venta en resumen (9) · 12 documentos relacionados tributarios (11) · 13 ubigeo (referencia INEI) · 14 otros conceptos (12) · 15 elementos adicionales (45) · 16 tipo de precio (3) · 17 tipo de operación (20) · 18 modalidad de transporte (2) · 19 estado del ítem (3) · 20 motivo de traslado (13) · 21 documentos relacionados GRE (6) · 22 percepciones (3) · 23 retenciones (2) · 24 tarifa de servicios públicos (49) · 25 producto SUNAT (UNSPSC v14_0801) · 26 tipo de préstamo (3) · 27 primera vivienda (4) · 51 tipo de operación (31) · 52 leyendas (15) · 53 cargos y descuentos (22) · 54 bienes y servicios sujetos a detracción (44) · 55 concepto tributario (115) · 56 servicio público (7) · 57 telecomunicaciones (4) · 58 tipo de medidor (2) · 59 medios de pago (22) · 60 tipo de dirección (5) · 61 documentos de transporte (26) · 63 puertos (21) · 64 aeropuertos (31) · 65 unidades para GRE con DAM/DS (97).

Catálogos GRE (Excel 06.11.2026): 01 (40), 03, 06 (12), 13, 18 (2), 20 (14), 25 (UNSPSC nivel 3), 52 (15), 55 (120), 61 (31), 63 (21), 64 (31), 65 (276), D-37 entidades que autorizan traslados especiales (13).

Fuente: `sources/repos/thegreenter_sunat-catalog/README.md` y `resources/{cpe,gre}/source.php`.

**El mismo número de catálogo cambia según la fuente** (por ejemplo, el 20 tiene 13 códigos en CPE y 14 en GRE; el 65 tiene 97 y 276). Los catálogos 25.1–25.3 y 62 no están publicados en el inventario.

### 2. Padrón reducido del RUC

| Dato | Valor | Fuente |
|---|---|---|
| URL | `http://www2.sunat.gob.pe/padron_reducido_ruc.zip` (y `padron_reducido_local_anexo.zip` para locales anexos) | Página SUNAT citada en notas de investigación (A) |
| Tamaño comprimido | 396 043 854 bytes (~396 MB) | Cabecera HTTP, 2026-12-04 |
| Tamaño descomprimido | 1 585 746 224 bytes (~1,6 GB), un solo archivo `padron_reducido_ruc.txt` | Cabecera local del ZIP leída con descarga parcial, 2026-12-04 |
| Frecuencia | Diaria (`Last-Modified: Fri, 04 Dec 2026 07:42:12 GMT`) | Cabecera HTTP |
| Formato | TXT separado por `|` con `|` al final, salto LF, codificación compatible con Latin-1 | Lectura parcial **[INFERENCIA]** sobre la codificación |
| Columnas (15) | RUC, nombre o razón social, **estado del contribuyente**, **condición de domicilio**, ubigeo, tipo de vía, nombre de vía, código de zona, tipo de zona, número, interior, lote, departamento, manzana, kilómetro | Cabecera del TXT |
| Sin datos | `-` | Lectura parcial |
| No trae | CIIU, régimen tributario, condición de agente | notas de investigación (A) |

Valores observados en las primeras ~409 000 filas (muestra, no el universo). **Vienen truncados a 20 caracteres**:

- Estado: `ACTIVO`, `BAJA DE OFICIO`, `BAJA DEFINITIVA`, `SUSPENSION TEMPORAL`, `BAJA MULT.INSCR. Y O`, `BAJA PROV. POR OFICI`, `ANULACION - ERROR SU`, `ANUL.PROVI.-ACTO ILI`, `OTROS OBLIGADOS`.
- Condición: `HABIDO`, `NO HABIDO`, `NO HALLADO` y variantes (`NO HALLADO CERRADO`, `NO HALLADO SE MUDO D`, `NO HALLADO NO EXISTE`, `NO HALLADO FALLECIO`, `NO HALLADO DESTINATA`, `NO HALLADO RECHAZADO`, `NO HALLADO NRO.PUERT`, `NO HALLADO OTROS MOT`), `NO APLICABLE`, `PENDIENTE`, `POR VERIFICAR`.

El padrón contiene datos de personas naturales (RUC 10 con nombres). Tratarlo como dato personal: acceso restringido y sin copiarlo a logs (Ley 29733; el detalle no se revisó aquí **[NV]**).

### 3. Otros padrones

| Padrón | URL | Archivo | Registros | Fecha del archivo | Campos |
|---|---|---|---|---|---|
| Agentes de retención | `https://www.sunat.gob.pe/descarga/AgentRet/AgenRet_TXT.zip` | `AgenRet_TXT.txt` (532 884 bytes) | 7 212 | 02-02-2026 | `Ruc|Nombre/Razon|A partir del|Resolucion|` |
| Buenos contribuyentes | `https://www.sunat.gob.pe/descarga/BueCont/BueCont_TXT.zip` | `BueCont_TXT.txt` (3 859 354 bytes) | 50 716 | 10-07-2025 | Mismos campos |
| Agentes de percepción | No confirmada (la ruta por convención dio 404) | — | — | — | **[NV]** |

Fuente: ZIP locales en `sources/oficial/` (descargados el 2026-12-04). Las líneas terminan en **CR** (no LF) y la fecha "A partir del" va en `DD/MM/AAAA`. La columna de resolución mezcla formatos (`RS R.S.229-2024`, `RS 0230050312833`).

### 4. Ubigeo

- SUNAT exige en CPE y GRE el **ubigeo del INEI**: el catálogo 13 lo define como "Catálogo de ubigeos del INEI" y apunta al dataset del INEI en datosabiertos.gob.pe (`resources/cpe/catalogs/13.php` de Greenter, tomado del Excel 26.08.2026).
- SUNAT usa cortes anuales del INEI (por ejemplo, "códigos de Ubicación Geográfica del INEI al 2022") (notas de investigación, A).
- **RENIEC usa otra codificación**, no totalmente equivalente a la del INEI. Solo hay fuentes secundarias: el repositorio jmcastagnetto/ubigeo publica tablas de equivalencia por departamento, provincia y distrito. **[NV]** Ejemplos que se suelen citar, sin verificar: Lima es 15 en INEI y 14 en RENIEC; Callao es 07 en INEI y 24 en RENIEC. **[NV]**
- El ubigeo del padrón reducido no dice qué codificación usa. **[NV]** [INFERENCIA]: es INEI, por coherencia con el catálogo 13.
- Consecuencia: guardar el ubigeo INEI como clave, con la fecha de corte, y una tabla de equivalencias RENIEC solo si se integra con datos del DNI.

### 5. Tipos de documento de identidad

| Código | Descripción | CPE cat. 06 (26.08.2026) | GRE cat. 06 (06.11.2026) | SIRE tabla 1 | Longitud y tipo (SIRE tabla 5) |
|---|---|---|---|---|---|
| 0 | Doc. tributario no domiciliado sin RUC | Sí | Sí | Sí | Hasta 15, alfanumérico |
| 1 | DNI | Sí | Sí | Sí | 8 fijo, numérico |
| 4 | Carné de extranjería | Sí | Sí | Sí | Hasta 12, alfanumérico |
| 6 | RUC | Sí | Sí | Sí | 11 fijo, numérico, **módulo 11** |
| 7 | Pasaporte | Sí | Sí | Sí | Hasta 12, alfanumérico |
| A | Cédula diplomática | Sí | Sí | Sí | 15 fijo, numérico |
| B | Doc. de identidad del país de residencia (no domiciliado) | Sí | Sí | Sí | Hasta 15, alfanumérico |
| C | TIN (personas naturales) | Sí | Sí | Sí | Hasta 15 |
| D | IN (personas jurídicas) | Sí | Sí | Sí | Hasta 15 |
| E | Tarjeta Andina de Migración | Sí | Sí | Sí | Hasta 15 |
| F | Permiso Temporal de Permanencia (PTP) | Sí | Sí | Sí | Hasta 15 |
| G | Salvoconducto | Sí | Sí | No | — |
| H | Carné de Permiso Temporal de Permanencia (CPP) | Sí | **No** | No | — |

Fuentes: Greenter `resources/cpe/catalogs/06.php` y `resources/gre/catalogs/06.php`; RS 112-2021, Anexo 1, tablas 1 y 5; RS 040-2022, tabla 12 (igual a la del RVIE).

## Excepciones

- Un CPP (H) válido en una factura no se puede anotar con ese código en el RVIE según la tabla 1 de 2021. Revisar si una versión posterior lo agregó. **[NV]**
- Documento tipo 0 o B: no se valida dígito.
- Padrón reducido: estados truncados; no usar igualdad exacta con textos largos.

## Fórmulas y parámetros (con vigencia)

### Dígito verificador del RUC (módulo 11)

La tabla 5 de la RS 112-2021 marca el RUC con "M: Módulo 11 — Aplica", pero no publica los pesos. Los pesos vienen de la práctica:

```
pesos  = 5, 4, 3, 2, 7, 6, 5, 4, 3, 2   (sobre los 10 primeros dígitos)
suma   = Σ dígito_i × peso_i
resto  = suma mod 11
dv     = (11 − resto) mod 10           # resto 0 → 11 → 1 ; resto 1 → 10 → 0
válido = longitud 11, solo dígitos, prefijo admitido y dv == dígito 11
```

Verificación hecha el 2026-12-04 con un script propio:

| RUC | Origen | Suma | Resto | DV calculado | ¿Coincide? |
|---|---|---|---|---|---|
| 20131312955 | RUC real que figura en el anexo de la RS 037-2002 (`sources/texto/rs-037-2002.txt`, línea 2558) | 94 | 6 | 5 | Sí |
| 20100176450 | RUC de los ejemplos del Manual API SIRE Ventas v32 | 100 | 1 | 0 | Sí |
| 20999999990 | Sintético | 298 | 1 | 0 | — |
| 10123456781 | Sintético | 143 | 0 | 1 | — |
| 20123456786 | Sintético | 148 | 5 | 6 | — |

- **Greenter y OpenUBL no implementan esta validación**: no se encontró código de módulo 11 ni de pesos en `sources/repos/` (Greenter, OpenUBL Java y Rust, Lycet, Odoo). La regla queda respaldada por la norma (aplica módulo 11) y por la verificación con RUC reales; los pesos son **[NV]** frente a un documento oficial.
- Prefijos: 10 (persona natural), 15 y 17 aparecen en el padrón (muestra); 20 (persona jurídica). El 16 se cita en fuentes secundarias. **[NV]** Validar el prefijo como lista configurable.
- El dígito correcto no prueba que el RUC exista: cruzar con el padrón reducido.

### Versionado

- Catálogos: clave compuesta `(fuente CPE|GRE, catálogo, versión del Excel DD.MM.AAAA)`; guardar el SHA-256 del Excel.
- Tablas PLE/SIRE: `(régimen PLE|SIRE, n.° de tabla, resolución de origen)` (notas de investigación, inferencia).
- Padrones: fecha `Last-Modified` + hash del ZIP; recarga diaria del reducido y semanal (o por cambio de `Last-Modified`) de los demás **[INFERENCIA]**.

## Entidades y estados

- `CatalogoVersion` (fuente, id, versión, sha256, fecha de carga) y `CatalogoItem` (código, descripción, atributos, vigente_desde según la versión del Excel).
- `ContribuyentePadron` (RUC, razón social, estado, condición, ubigeo, fecha del padrón).
- `PadronEspecial` (tipo: retención | percepción | buen contribuyente; RUC; desde; resolución; fecha del padrón).
- `Ubigeo` (código INEI, nombres, corte) y `UbigeoEquivalencia` (INEI ↔ RENIEC) si hace falta.
- Estado derivado del tercero: `activo_habido`, `activo_no_habido`, `no_activo` [INFERENCIA].

## Integraciones (mecanismo)

| Dato | Mecanismo | Automatizable |
|---|---|---|
| Excel CPE/GRE | Descarga manual (Cloudflare) y carga al repositorio como fixture versionado | No |
| Padrón reducido | ZIP HTTP; descarga completa diaria (~396 MB) o por cabecera `Last-Modified` | Sí |
| Retención y buenos contribuyentes | ZIP HTTP pequeño | Sí |
| Ubigeo INEI | Dataset en datosabiertos.gob.pe | Por confirmar **[NV]** |
| DNI | Convenio con RENIEC (con costo); los privados hacen scraping (notas de investigación, E) | Fuera de alcance |

## Impacto contable (cuentas PCGE 2019 / 2026)

No genera asientos. Efectos indirectos:

- Proveedor **no habido** o **no activo**: riesgo de reparo del crédito fiscal (cuenta 40111) y del gasto; bloquear o advertir en compras. La norma concreta sobre el crédito fiscal con proveedores no habidos no se revisó aquí. **[NV]**
- Proveedor **agente de retención** o cliente buen contribuyente: cambia si corresponde retener o percibir IGV (cuenta 4011x, subcuentas de retenciones y percepciones). Ver [[PE-TAX-012]].
- Catálogo 54: define la detracción y su cuenta de control. Ver [[PE-TRE-002]].

## Casos de prueba (datos sintéticos)

| # | Entrada | Resultado esperado |
|---|---|---|
| 1 | RUC `20999999990` | Válido (DV 0; resto 1) |
| 2 | RUC `20999999991` | Inválido (DV esperado 0) |
| 3 | RUC `10123456781` | Válido (DV 1; resto 0) |
| 4 | RUC `2099999999` (10 dígitos) | Inválido por longitud |
| 5 | RUC `30999999995` | Inválido por prefijo (si 30 no está en la lista) |
| 6 | Doc. tipo 1 `1234567` | Inválido: DNI exige 8 dígitos |
| 7 | Doc. tipo H en una guía | Rechazar: el catálogo 06 GRE no tiene H |
| 8 | Línea del padrón `20999999990|EMPRESA SINTETICA SAC|ACTIVO|NO HALLADO SE MUDO D|150101|…` | Estado activo; condición "no hallado" (no habido para efectos de alerta) |
| 9 | Catálogo 20 código `19` con fuente CPE | No existe en CPE; existe en GRE ("Traslado de mercancía extranjera") |
| 10 | Excel CPE nuevo 01.12.2026 | Crea una versión nueva sin borrar la 26.08.2026 |
| 11 | Línea de AgenRet terminada en CR | Parser acepta CR, LF y CRLF |

## Preguntas abiertas para el especialista

- Documento oficial con los pesos del módulo 11 del RUC y lista de prefijos válidos.
- URL oficial del padrón de agentes de percepción.
- Codificación del ubigeo del padrón reducido (INEI o RENIEC) y fuente oficial de equivalencias.
- ¿La tabla 1 del SIRE vigente ya incluye G (salvoconducto) y H (CPP)?
- Tratamiento de datos personales del padrón reducido en una réplica local (Ley 29733).
