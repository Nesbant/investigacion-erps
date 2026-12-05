# Investigación: cómo construir un ERP para el mercado peruano

Base de conocimiento para diseñar y construir un ERP que cumpla la normativa peruana: facturación electrónica, libros electrónicos, impuestos, planilla, tesorería y contabilidad. Verificada al 2026-12-04.

> No es asesoría legal ni tributaria. Las fichas están en borrador y deben validarse con un contador antes de usarse en producción.

## Por dónde empezar

1. [`ruta-erp-peru.md`](ruta-erp-peru.md): **documento principal para revisión**. La ruta completa (resumen ejecutivo, glosario, arquitectura, estado por módulo, calendario normativo y fases).
2. [`knowledge/`](knowledge/): 26 fichas normativas, una por tema, con norma exacta, regla, implicancias para el ERP y casos de prueba.
3. [`regulations/changelog.md`](regulations/changelog.md): vigilancia de cambios normativos.

## Estructura

| Carpeta | Contenido |
| --- | --- |
| `knowledge/` | Fichas por dominio: `electronic-invoicing`, `taxation`, `accounting`, `treasury`, `payroll`, `inventory`, `fixed-assets`, `reference-data` |
| `regulations/` | Registro de cambios normativos revisados |
| `research/` | Tesis peruanas, casos de industria (INEI, Odoo, SAP Business One) y contraste de cobertura |
| `reports/` | Informe de investigación inicial del mercado peruano |
| `research_notes/` | Notas de investigación detrás de los informes |
| `sources/oficial/` | Normas y documentos oficiales descargados (SUNAT, MEF, MTPE, INEI, El Peruano) |
| `sources/texto/` | Texto extraído de esas fuentes, para buscar con `grep` |
| `sources/academia/` | Tesis de repositorios universitarios de acceso abierto |
| `sources/repos.md` | Repositorios de código abierto de referencia (enlaces, no incluidos) |
| `plan-investigacion-erp-peru.md` | Plan de investigación, principios de diseño y pendientes |

## Niveles de evidencia

A = norma oficial · B = librería o fuente técnica reconocida · C = tesis · D/E = prensa o blog · [NV] = no verificado.

## Fuentes

Los documentos de `sources/oficial/` son publicaciones oficiales del Estado peruano y conservan su autoría. `sources/MANIFEST.md` lista su URL de origen y su hash. Algunas fuentes están detrás de protección anti-bots y deben descargarse a mano: ver `sources/urls-manual.txt`.
