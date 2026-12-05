---
id: PE-INV-002
titulo: Mermas y desmedros de existencias (deducción tributaria)
dominio: inventarios
modulos: [inventarios, contabilidad]
normas:
  - TUO LIR, art. 37 f)
  - Reglamento LIR, art. 21 c) (texto del D.S. 086-2020-EF, vigente desde 22-4-2020)
  - RS 000237-2023/SUNAT (forma de comunicar la destrucción; no releída en este ciclo)
vigente_desde: 2020-04-22
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local: sources/texto/rlir-cap6.txt
---

## Definiciones (art. 21 c)

- **Merma:** pérdida física en volumen, peso o cantidad por causas inherentes a la naturaleza del bien o al proceso productivo.
- **Desmedro:** pérdida cualitativa e irrecuperable que deja inutilizable la existencia.

## Sustento

| Caso | Prueba aceptada |
|---|---|
| Merma | Informe técnico de profesional independiente y colegiado (u organismo técnico), con metodología y pruebas, cuando SUNAT lo requiera |
| Desmedro (regla general) | Destrucción ante **notario** (o juez de paz), **comunicada a SUNAT con al menos 2 días hábiles** de anticipación |
| Desmedro de hasta **10 UIT** (costo a destruir + destruido antes en el mismo ejercicio) | Informe propio con: identificación, cantidad y costo; lugar, fecha y horas; método; prestador del servicio (si hay); motivo y sustento técnico; firmas y documentos de identidad. También con comunicación previa de 2 días hábiles |

- SUNAT puede enviar a un funcionario a presenciar la destrucción.
- La forma de comunicar y presentar el informe la fija SUNAT. Según la investigación previa (RS 237-2023): comunicación por SUNAT Virtual y acta o informe en plazos de 10 y 5 días hábiles. **[NV]** No releído en este ciclo.

## Implicancias para el ERP

- Tipos de salida distintos: merma (técnica, puede ser recurrente) y desmedro (destrucción). Cada uno con su código de operación en el kardex (Tabla 12 del PLE). **[NV]** Confirmar códigos.
- Acumulador por ejercicio del **costo destruido** para decidir si aplica la vía de informe (≤ 10 UIT) o la notarial. La UIT es la del ejercicio.
- Flujo con fechas: comunicación a SUNAT (fecha y constancia) → destrucción (no antes de 2 días hábiles) → acta notarial o informe → presentación. Bloquear la salida de kardex si falta la comunicación previa.
- Calendario de días hábiles peruano (feriados) para el cálculo de plazos.
- El gasto sin sustento se marca como no deducible (adición en la DJ anual).

## Casos de prueba (datos sintéticos)

1. Destrucción de S/ 30 000 en 2026 (UIT S/ 5 500 → tope S/ 55 000), sin destrucciones previas → vía de informe.
2. Segunda destrucción de S/ 30 000 en el mismo ejercicio → acumulado S/ 60 000 > 10 UIT → vía notarial.
3. Comunicación el lunes y destrucción el martes → bloqueada (menos de 2 días hábiles).
4. Comunicación el jueves anterior a un feriado → el ERP cuenta solo días hábiles.

## Preguntas abiertas para el especialista

- ¿Los 2 días hábiles cuentan el día de la comunicación?
- Procedimiento vigente de presentación (RS 237-2023 y posteriores).
