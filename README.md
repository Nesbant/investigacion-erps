# ERP Perú — base de conocimiento

Todo lo que hay que saber de la norma peruana (SUNAT, MEF, SBS, MTPE) para construir un ERP, ordenado para que el equipo sepa qué construir, en qué orden y con qué fuente. Todavía no hay código.

## Por dónde empezar

**¿Qué me toca?** → [`docs/pendientes-equipo.md`](docs/pendientes-equipo.md): tareas de Sagar, del contador, de investigación y de desarrollo.

1. [`ruta-erp-peru.md`](ruta-erp-peru.md): qué hace distinto a un ERP peruano, arquitectura, fases y riesgos.
2. [`docs/matriz-modulos.md`](docs/matriz-modulos.md): cada módulo con sus fichas, bloqueos y criterio de terminado.
3. [`docs/decisiones/backlog-decisiones.md`](docs/decisiones/backlog-decisiones.md): decisiones pendientes de Sagar y del contador.
4. [`docs/registro-fichas.md`](docs/registro-fichas.md): todas las fichas, escritas y planificadas, con su estado.
5. Las fichas en `knowledge/`, cuando toque programar un módulo.

## Carpetas

| Carpeta | Contenido |
|---|---|
| `knowledge/<dominio>/` | **Fichas**: una regla de negocio por archivo, con normas, fórmulas, entidades, casos de prueba y preguntas abiertas. El ID (`PE-CPE-002`) es la referencia estable |
| `docs/` | Documentos de trabajo vigentes: matriz, registro, decisiones y, más adelante, alcance del MVP y modelo de datos |
| `reference-data/` | Datos derivados listos para cargar o revisar (por ejemplo, equivalencias PCGE) |
| `regulations/changelog.md` | Vigilancia normativa: normas nuevas y fichas que afectan |
| `sources/oficial/` | PDF, Excel y documentos oficiales descargados. Inventario con SHA-256 en `sources/MANIFEST.md` |
| `sources/texto/` | Texto extraído de cada fuente oficial, para buscar y citar |
| `sources/repos/` | Repos open source de referencia (15), con licencia y qué mirar en su `README.md` |
| `sources/urls-manual.txt` | Fuentes que no se pueden descargar automáticamente (anti-bot) y su estado |
| `research/informes/<tema>/` | Investigaciones: `informe.md` (síntesis) y `notas/` (hallazgos con fuente) |
| `research/auditorias/` | Contrastes de las fichas con las fuentes. Las del 2026-12-04 son históricas |
| `research/academico/`, `research/casos-industria/` | Tesis peruanas y benchmarks de ERP |
| `plan-investigacion-erp-peru.md` | Plan con el que se armó la base (histórico, v0.3) |

Las carpetas de `knowledge/` están en inglés por razones históricas; el contenido está en español. Nombres nuevos: en español, minúsculas y con guiones.

## Cómo leer una ficha

- **Nivel de evidencia** (`nivel_evidencia`): A = norma oficial; B = documentación de un ERP adoptado; C = repositorio maduro (por ejemplo, Greenter u OpenUBL); D = especialistas, usuarios y tesis de caso; E = fuente secundaria (prensa, blogs). Definido en `plan-investigacion-erp-peru.md`.
- **`[NV]`**: no verificado contra la fuente oficial. No se programa sin confirmarlo.
- **`[INFERENCIA]`**: conclusión propia a partir de la norma. La valida el contador.
- **Estados**: `planificada` → `borrador` → `parcial` → `validada` (ver el registro).
- **Caducidad**: si `fecha_verificacion` tiene más de 90 días o hay una norma nueva en el changelog, reverificar antes de usar.

## Reglas de mantenimiento

- Ficha nueva o cambiada → actualizar `docs/registro-fichas.md`.
- Norma nueva → fila en `regulations/changelog.md` con las fichas afectadas, y revisión de esas fichas.
- Decisión tomada → registro `DEC-NNN` en `docs/decisiones/` y cambio en las fichas afectadas.
- Fuente descargada → `sources/oficial/`, texto en `sources/texto/` y fila en `sources/MANIFEST.md`.
- Nunca guardar datos personales reales de clientes o trabajadores: solo datos sintéticos.
