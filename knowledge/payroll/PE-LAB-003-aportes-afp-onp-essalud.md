---
id: PE-LAB-003
titulo: Aportes previsionales y de salud con tasas por devengue (AFP, ONP, EsSalud)
dominio: planillas
modulos: [planillas, contabilidad, tesoreria]
normas:
  - Ley 32123 y reglamento D.S. 189-2025-EF, modificado por D.S. 061-2026-EF
  - Tabla de comisiones y primas de la SBS (devengue agosto de 2026, vía resultado indexado)
  - D.S. 015-2026-TR (RMV S/ 1 230 desde el 1-10-2026)
vigente_desde: 2026-08-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A/E
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/ds-015-2026-tr.pdf (texto: sources/texto/ds-015-2026-tr.txt)
  - sources/oficial/sbs/comision_prima.htm (tabla SBS de comisiones y primas)
---

## Tasas del trabajador dependiente

| Régimen | Concepto | Tasa | Base | Fuente |
|---|---|---|---|---|
| ONP (SNP) | Aporte | 13 % | Remuneración | E (sin cambio por la reforma) |
| AFP (SPP) | Aporte obligatorio | 10 % | Remuneración | SBS, ago-2026 |
| AFP | Prima de seguros | **1,37 %** hasta el 31-12-2026; **1,12 %** del 1-1-2027 al 31-12-2028 (novena licitación del seguro previsional) | Remuneración hasta la RMA | SBS, ago-2026; El Peruano, nov-2026 (E) |
| AFP | Comisión sobre flujo | Habitat 1,47 % · Integra 1,55 % · Prima 1,60 % · Profuturo 1,69 % | Remuneración | SBS, ago-2026 |
| AFP | Comisión anual sobre saldo | Habitat 1,25 % · Integra 0,78 % · Prima 1,25 % · Profuturo 0,68 % | Saldo del fondo; **no se retiene en planilla** | SBS, ago-2026 |
| EsSalud | Aporte del empleador | 9 % (mínimo sobre la RMV: S/ 110,70 desde oct-2026) | Remuneración | A (RMV); tasa E |

**Remuneración máxima asegurable (RMA)** para la prima de seguros:

| Periodo | RMA | Fuente |
|---|---|---|
| Agosto de 2026 | S/ 12 672,65 | SBS (resultado indexado) |
| 4.º trimestre de 2026 | S/ 12 732,70 | Buk (E) |

La RMA se actualiza por trimestre: el ERP la guarda como tabla con vigencia.

## RMV en 2027

El D.S. 015-2026-TR fija un segundo tramo de S/ 70 (RMV de S/ 1 300), pero su vigencia debe fijarla **otro decreto supremo** en el primer semestre de 2027. A hoy no se ha publicado. El ERP no debe programar S/ 1 300 con fecha fija. **[NV]**

## Cambio a comisión sobre saldo (afecta la planilla desde junio de 2027)

- Ventana: del **14-dic-2026 al 14-may-2027**, para afiliados en comisión sobre flujo. La decisión es **irreversible** (El Peruano, 19-11-2026; no cita la resolución SBS).
- Se aplica a los aportes desde **junio de 2027**, con un periodo de comisión mixta hasta mayo de 2034; desde junio de 2034, solo comisión sobre saldo.
- La solicitud se presenta ante la administradora, que la nota llama **EAF** (Empresa Administradora de Fondos), la denominación de la reforma.
- Impacto: desde el devengue de junio de 2027, el porcentaje de comisión que se retiene **depende de la elección de cada trabajador**. El ERP necesita un dato por trabajador, con vigencia, sobre su tipo de comisión. **[NV]** Confirmar la mecánica de la comisión mixta en la resolución SBS.

## Otros cambios en el SPP

- Octava licitación de afiliados: bases aprobadas por la Res. SBS N.º 02830-2026 (publicada el 27-11-2026). Plazo para solicitar autorización a nuevas entidades: 18-12-2026 (Res. SBS N.º 02735-2026). Profuturo recibe a los nuevos afiliados hasta el 31-05-2027; desde junio de 2027, la ganadora de la licitación. El ERP debe permitir administradoras nuevas.
- Bancos, cajas y aseguradoras podrán competir como administradoras de fondos (Res. SBS N.º 04225-2025, según prensa; E).

## Implicancias para el ERP

- Tabla `tasas_spp(administradora, tipo_comision, concepto, tasa, devengue_desde, devengue_hasta)` y tabla de RMA por trimestre.
- Cálculo por **devengue**, no por fecha de pago.
- Maestro de administradoras abierto: nuevas entidades desde 2027 y códigos AFPnet históricos (ver [[PE-LAB-002]]).
- Tipo de comisión por trabajador (flujo, mixta, saldo) con vigencia.

## Entidades y estados

- `AfiliacionPensionaria(trabajador, sistema[ONP|AFP], administradora, cuspp, tipo_comision[flujo|mixta|saldo], vigente_desde, vigente_hasta)`: un registro por cambio; nunca se sobrescribe.
- `TasaSPP(administradora, tipo_comision, concepto[aporte|prima|comision], tasa, devengue_desde, devengue_hasta, fuente)`.
- `RMA(periodo_desde, periodo_hasta, monto, fuente)`, trimestral.
- `AporteCalculado(planilla, trabajador, devengue, concepto, base, tasa, importe)`: queda fijo al cerrar la planilla, aunque luego cambie la tasa.

## Casos de prueba (datos sintéticos)

Redondeo a 2 decimales, mitad hacia arriba, por concepto (`[INFERENCIA]`, pendiente de DEC-007).

| # | Caso | Resultado esperado |
|---|---|---|
| 1 | AFP Integra, comisión sobre flujo, remuneración S/ 3 000, devengue nov-2026 | Aporte 300,00 · prima 1,37 % = 41,10 · comisión 1,55 % = 46,50 · **retención 387,60**. EsSalud del empleador 270,00 |
| 2 | El mismo trabajador, devengue ene-2027 | Prima 1,12 % = 33,60 · **retención 380,10** (cambia por devengue, no por fecha de pago) |
| 3 | Devengue dic-2026 pagado en ene-2027 | Prima 1,37 %: manda el devengue |
| 4 | AFP Prima, flujo, remuneración S/ 15 000, devengue nov-2026 | Prima sobre la RMA: 12 732,70 × 1,37 % = 174,44 · aporte 1 500,00 · comisión 240,00 · **retención 1 914,44**. RMA de fuente E **[NV]** |
| 5 | AFP Habitat, comisión sobre saldo, S/ 3 000, nov-2026 | Aporte 300,00 + prima 41,10 = **341,10**; la comisión no se retiene en planilla |
| 6 | ONP, S/ 2 000 | ONP 13 % = **260,00**; EsSalud 180,00 |
| 7 | Trabajador que elige comisión sobre saldo en ene-2027 | Devengues hasta may-2027 con su comisión sobre flujo; desde jun-2027, comisión mixta **[NV]** |

## Preguntas abiertas para el especialista

- Confirmar en la página de la SBS (descarga manual; bloquea clientes automáticos) las tasas y la RMA de diciembre de 2026.
- Resolución SBS que regula el cambio de comisión y la mecánica de la comisión mixta.
- Tasas de EsSalud agrario, SCTR y Vida Ley.
- ¿Cuándo aplica la base mínima de EsSalud (RMV) a trabajadores a tiempo parcial o con días no laborados?

## Fuentes

- [SBS, comisiones y primas](https://www.sbs.gob.pe/app/spp/empleadores/comisiones_spp/Paginas/comision_prima.aspx)
- [El Peruano, cambio a comisión sobre saldo](https://elperuano.pe/noticia/309320-atencion-afiliados-a-las-afp-podran-cambiarse-desde-el-14-de-diciembre-a-la-comision-sobre-saldo)
- [El Peruano, nuevas reglas para captar afiliados](https://elperuano.pe/noticia/309852-sistema-privado-de-pensiones-sbs-establece-nuevas-reglas-para-captar-afiliados-desde-junio-de-2027)
- [El Peruano, Res. SBS 02830-2026](https://busquedas.elperuano.pe/dispositivo/NL/2578628-1)
- [OCDE, revisión del sistema de pensiones del Perú](https://www.oecd.org/en/publications/oecd-reviews-of-pension-systems-peru_e80b4071-en/full-report/component-8.html)
- [El Peruano, baja la prima del seguro previsional](https://elperuano.pe/noticia/308840-disminuye-la-prima-de-seguro-previsional)
- [El Peruano, RMV en dos tramos](https://elperuano.pe/noticia/305663-gobierno-oficializa-incremento-de-la-remuneracion-minima-vital-a-s-1300-en-dos-tramos)
