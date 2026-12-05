---
id: PE-AF-001
titulo: Depreciación tributaria de activos fijos y Registro de Activos Fijos
dominio: activos-fijos
modulos: [activos, contabilidad, compras]
normas:
  - TUO LIR, arts. 39 y 43
  - Reglamento LIR (D.S. 122-94-EF), art. 22 (texto vigente según SUNAT) y art. 23
  - D. Leg. 1488 y Ley 31107; Ley 31652 (regímenes especiales; ver remisiones del art. 22)
  - Ley 31666 (acuicultura, 20 %); Ley 29763 y D. Leg. 1517 (forestal)
vigente_desde: 2011-07-10
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/rlir/cap6.pdf → sources/texto/rlir-cap6.txt
---

## Tasas máximas anuales (art. 22 a y b)

| Bien | Tasa máxima | Método |
|---|---|---|
| Edificios y construcciones | **5 %** | Solo línea recta (art. 39 LIR) |
| Ganado de trabajo y reproducción; redes de pesca | 25 % | Libre, sin exceder el tope |
| Vehículos de transporte terrestre (excepto ferrocarriles); hornos en general | 20 % | ídem |
| Maquinaria y equipo de minería, petróleo y construcción (excepto muebles, enseres y equipos de oficina) | 20 % | Solo si se usó **exclusivamente** en esas actividades en el ejercicio |
| Equipos de procesamiento de datos | 25 % | ídem |
| Maquinaria y equipo adquirido desde el 1-1-1991 | 10 % | ídem |
| Otros bienes del activo fijo | 10 % | ídem |

Esto corrige el informe de investigación, que solo tenía estas tasas con fuente secundaria.

## Reglas

- **La depreciación tributaria aceptada es la contabilizada en el ejercicio**, siempre que no supere la tasa máxima por unidad de activo, sin importar el método.
- **No se rectifica** la depreciación de un ejercicio cerrado; solo puede cambiarse la tasa para ejercicios futuros.
- Se deprecia **desde el mes en que el bien se usa** para generar rentas gravadas (c). Si se construye por etapas, cada etapa desde el mes siguiente a su afectación (g).
- SUNAT puede autorizar tasas mayores con informe técnico de profesional colegiado; rige desde el ejercicio siguiente; plazo de respuesta 90 días (d).
- Suspensión temporal total de actividades (hasta 12 meses): puede dejar de depreciarse desde la comunicación a SUNAT (e).
- **Registro de Activos Fijos** obligatorio con control permanente (f); formatos 7.1 a 7.4 de la RS 234-2006.
- Mejoras del arrendatario no reembolsables: se deprecian con la tasa del bien que constituyen; el saldo se deduce al devolver el bien (h).
- Bienes en desuso u obsoletos (con informe técnico): seguir depreciando o dar de baja por el valor no depreciado. No se aprueban tasas mayores por obsolescencia (i).
- **Bienes de menor cuantía** (art. 23): si el costo unitario no supera **1/4 de UIT** (S/ 1 375 con la UIT 2026), pueden ir a gasto, salvo que formen parte de un conjunto o equipo.

## Regímenes especiales

El texto del reglamento remite a regímenes especiales: D. Leg. 1488 (con la Ley 31107), Ley 31652, Ley 31666 (acuicultura, 20 %) y la normativa forestal. La investigación previa indica que el D. Leg. 1488 y la Ley 31652 ya no admiten altas nuevas, pero siguen corriendo para los activos acogidos. **[NV]** Confirmar en el texto de cada ley.

## Implicancias para el ERP

- **Doble libro por activo:** depreciación contable (NIC 16, vida útil propia) y tributaria (tope del art. 22 o régimen especial). La diferencia alimenta el impuesto diferido (NIC 12) y la adición o deducción en la DJ anual.
- Cada activo guarda: categoría tributaria, tasa aplicada, régimen especial (con su norma), mes de inicio de uso, uso exclusivo en minería, petróleo o construcción (por ejercicio) y suspensión temporal.
- Bloquear la edición de la depreciación de ejercicios cerrados.
- Alerta de menor cuantía al registrar compras de bienes de uso de hasta 1/4 de UIT.
- Baja por obsolescencia con informe técnico adjunto.

## Casos de prueba (datos sintéticos)

1. Laptop de S/ 4 800 en uso desde el 15-mar-2026, tasa 25 % → depreciación tributaria 2026 = 4 800 × 25 % × 10/12 = S/ 1 000.
2. Edificio con depreciación contable de 3 % → tributaria 3 % (contabilizada, menor al tope). Si contabiliza 6 % → se acepta 5 % y se adiciona 1 %.
3. Excavadora usada medio año en construcción y medio en otra actividad → tope 10 %, no 20 %.
4. Silla de S/ 900 (< 1/4 de UIT) → opción de gasto.
5. Intento de modificar la depreciación de 2025 en 2026 → bloqueado.

## Preguntas abiertas para el especialista

- Vigencia actual de los regímenes del D. Leg. 1488 y de la Ley 31652.
- Prorrateo mensual en el mes de inicio (¿mes completo o desde el mes siguiente?). El reglamento dice "a partir del mes en que" se usan.
