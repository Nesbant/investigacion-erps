# Decisiones pendientes

Cada decisión tiene un ID, un responsable y lo que bloquea. Cuando se toma, se escribe un registro en esta carpeta (`DEC-NNN-titulo.md`, con la plantilla de abajo), se cambia su estado aquí y se actualizan las fichas afectadas.

## Lista

| ID | Decisión | Responsable | Bloquea | Estado |
|---|---|---|---|---|
| DEC-001 | Cliente piloto o segmento (régimen y tramo de ingresos) | Sagar | Alcance del MVP, prioridades P0/P1 | Pendiente |
| DEC-002 | Plataforma (A, B o C de `ruta-erp-peru.md` §6) | Sagar | Arquitectura, modelo de datos, todo el código | Pendiente |
| DEC-003 | Canal de emisión de CPE: SEE-Del directo, OSE o PSE | Sagar | Ventas (PE-CPE-004), costos | Pendiente |
| DEC-004 | Contador aliado, horas de validación y horas semanales del equipo | Sagar | Validación de las 26 fichas (fase 1) | Pendiente |
| DEC-005 | Alcance del MVP (módulos y procesos genéricos: CxC, CxP, pedidos, usuarios y permisos, multiempresa, reportes) | Sagar | `docs/alcance-mvp.md`, backlog | Pendiente |
| DEC-006 | Repositorio de código: dónde se aloja y qué no se versiona (PDF, padrones) | Sagar | Fase 4 | Pendiente |
| DEC-007 | **Redondeo transversal**: mitad hacia arriba o bancario; por línea o por total; cuántos decimales en cálculos intermedios | Contador + desarrollo | Ventas, impuestos, planilla (ver lista abajo) | Pendiente |
| DEC-008 | Tabla de equivalencias PCGE 2019 → 2026 | Contador | Contabilidad (migración a 2028) | Borrador listo: `reference-data/pcge/equivalencias-2019-2026-borrador.md` |
| DEC-009 | Criterios de crédito fiscal con el D. Leg. 1669 y la bancarización | Contador | Compras (PE-TAX-003, PE-TAX-014) | Pendiente |
| DEC-010 | Interpretación de los tramos de no sanción del SIRE (¿cada prórroga cubre períodos anteriores?) | Contador | Avisos de riesgo en SIRE (PE-ACC-004) | Pendiente |
| DEC-011 | Validar las `[INFERENCIA]` de planilla (35 marcas en LAB-001 a 006 al 2026-12-08) | Contador laboral | Planilla | Pendiente |

## Dónde está decidido el redondeo hoy (DEC-007)

Cada ficha asume una regla por su cuenta. DEC-007 las unifica; las reglas que fija la norma se respetan tal cual.

| Ficha | Qué redondea | Regla actual | Origen |
|---|---|---|---|
| PE-CPE-002 | Importes del CPE | Sin decidir (OpenUBL usa bancario; SUNAT tolera ± 1,00) | Decisión |
| PE-TAX-001 / PE-TRE-002 | Depósito de detracción a entero | Primer decimal: < 5 baja, ≥ 5 sube | **Norma** (RS 183-2004, 5.ª disp. final) |
| PE-TAX-002 | Retención del IGV | A 2 decimales, sin modo definido; ¿por pago o por comprobante? | `[INFERENCIA]`: la RS no fija regla |
| PE-TAX-003 | Casillas del formulario 621 | Soles sin decimales; guardar exacto y redondeado, diferencia a cuenta de redondeo | `[NV]` + `[INFERENCIA]` |
| PE-TAX-010 | Coeficiente del pago a cuenta | 4 decimales (norma); modo aritmético | Norma + `[INFERENCIA]` en el modo |
| PE-LAB-005 | Gratificaciones, CTS, vacaciones | Mitad hacia arriba | `[INFERENCIA]` |
| PE-LAB-006 | Quinta categoría y liquidación | Mitad hacia arriba | `[INFERENCIA]` |

## Plantilla de registro de decisión

```markdown
# DEC-NNN — Título

- Fecha:
- Decidió:
- Estado: aceptada | reemplazada por DEC-NNN

## Contexto
Qué problema hay y qué fichas lo plantean.

## Opciones
Cada opción con su costo y su riesgo.

## Decisión
Qué se elige y por qué.

## Consecuencias
Qué fichas, parámetros o código cambian.
```
