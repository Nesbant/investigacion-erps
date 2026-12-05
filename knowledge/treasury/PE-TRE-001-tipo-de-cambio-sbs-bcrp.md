---
id: PE-TRE-001
titulo: Tipo de cambio para fines tributarios y contables (SBS), consumo desde la API del BCRP y diferencia de cambio al cierre
dominio: tesoreria
modulos: [tesoreria, contabilidad, ventas, compras]
normas:
  - TUO LIR, art. 61 (incisos a-d y g; e y f derogados por el D. Leg. 1112 desde 1-1-2013)
  - Reglamento LIR, art. 34 (sustituido por el D.S. 258-2012-EF, vigente desde 1-1-2013)
  - Reglamento LIR, art. 50 (sustituido por el D.S. 159-2007-EF)
  - Reglamento LIGV, art. 5 num. 17
  - Informe SUNAT N.º 039-2017-SUNAT/7T0000
vigente_desde: 2013-01-01
vigente_hasta: null
fecha_verificacion: 2026-12-04
nivel_evidencia: A
estado: borrador
validado_por: null
fuente_local:
  - sources/oficial/lir/capix.pdf → sources/texto/lir-capix.txt (art. 61)
  - sources/oficial/reglamento-lir-cap9.pdf → sources/texto/reglamento-lir-cap9.txt (art. 34)
  - sources/oficial/rlir/cap11.pdf → sources/texto/rlir-cap11.txt (art. 50)
  - sources/oficial/tributario/rligv-cap4.htm → sources/texto/rligv-cap4.txt (art. 5 num. 17)
  - sources/oficial/informe-sunat-039-2017.pdf → sources/texto/informe-sunat-039-2017.txt
  - sources/oficial/contable/bcrp-api-pd04639-pd04640-2026-11-25_2026-12-04.json (respuesta real de la API)
pendiente_descarga_manual:
  - Tipo de cambio en la web de la SBS (sbs.gob.pe bloquea clientes automáticos; no se evadió)
  - Página de tipo de cambio de SUNAT (e-consulta), no revisada
---

## Definición funcional

El ERP guarda, por fecha, el **tipo de cambio promedio ponderado compra y venta** que publica la SBS. Con eso convierte a soles las operaciones en moneda extranjera y ajusta los saldos al cierre. La fuente programática oficial es la API pública del BCRP, que expone las mismas series SBS.

## Regla: qué tipo de cambio usar

| Caso | Tipo | Fecha | Norma |
|---|---|---|---|
| Contabilizar una operación en moneda extranjera | "Vigente a la fecha de la operación" | Fecha de la operación | LIR art. 61 a) |
| Renta en moneda extranjera (impuesto a pagar) | **Compra** SBS | **Cierre de operaciones del día** de devengo o percepción | Reglamento LIR art. 50 b) |
| Saldos de **activo** en moneda extranjera al cierre del balance | **Compra** SBS | Cierre de operaciones de la fecha del balance | Reglamento LIR art. 34 b) 1 |
| Saldos de **pasivo** en moneda extranjera al cierre del balance | **Venta** SBS | ídem | Reglamento LIR art. 34 b) 2 |
| Dinero en moneda extranjera | Se trata como activo | — | Reglamento LIR art. 34 a) |
| Balances de periodos menores a un año (cierres mensuales) | Mismas reglas | — | Reglamento LIR art. 34 d) |
| Base imponible del **IGV** en operaciones en moneda extranjera | **Venta** SBS | "**Publicado** ... en la fecha de nacimiento de la obligación tributaria" | Reglamento LIGV art. 5 num. 17 |
| IGV en **importaciones** | **Venta** SBS | Publicado en la **fecha de pago** del impuesto | ídem |
| Retención a no domiciliados (enajenación de acciones) | SBS | Cierre de operaciones del día del pago | Informe SUNAT 039-2017 |
| Inversiones permanentes en valores (partidas no monetarias) | TC de la fecha de adquisición; no se ajustan | — | LIR art. 61 g) |

Notas:

- **"Vigente" significa "del cierre de operaciones de esa fecha".** SUNAT lo concluye en el Informe 039-2017 a partir del art. 50 del Reglamento LIR. El art. 61 a) de la LIR no dice compra o venta. **[INFERENCIA]** Usar compra para activos e ingresos y venta para pasivos y gastos, por coherencia con el art. 34 b). Es la práctica más extendida, pero no está escrita para la operación diaria.
- **Diferencia entre IGV y Renta:** el Reglamento LIGV toma el TC **publicado en** la fecha de nacimiento de la obligación. El Reglamento LIR toma el TC **del cierre de** la fecha. La SBS publica el cierre del día D al final de ese día o al día siguiente, y El Peruano lo imprime el día siguiente. Por eso "publicado el día D" equivale en la práctica al cierre del día hábil anterior. **[NV]** No se pudo leer la web de la SBS para ver la hora de publicación. Así se explica la costumbre de usar "el tipo de cambio del día anterior" que muestra SUNAT. **[INFERENCIA]**
- Las diferencias de cambio por canje de moneda, por cobros y pagos, y por ajuste de saldos son ganancia o pérdida del ejercicio (LIR art. 61 b, c, d). Desde 2013 **ya no se activan** en inventarios ni en activo fijo (incisos e y f derogados por el D. Leg. 1112).
- Publicación válida: web de la SBS o Diario Oficial El Peruano (Reglamento LIR arts. 34 y 50).

## Días sin publicación

- Renta (arts. 34 y 50 del Reglamento LIR): se usa el TC del cierre del **último día anterior con publicación**, "aun cuando dicha publicación se efectúe con posterioridad" a la fecha.
- IGV (Reglamento LIGV art. 5 num. 17): "En los días en que no se publique el tipo de cambio referido se utilizará el último publicado".
- Observado en la API del BCRP (llamadas del 4-12-2026):
  - Sábados y domingos **no aparecen** en la respuesta.
  - Feriados y días sin cotización aparecen con el valor `"n.d."`: 27, 28 y 29-jul-2026 (lunes a miércoles) y 8-oct-2026 (jueves).
  - El día en curso aparece como `"n.d."` hasta que se publica el cierre (04.Dic.26 a la hora de la consulta). Esto sugiere que la fecha de la API es la **fecha del cierre**, no la de publicación. **[INFERENCIA]**

## Integración: API del BCRP (verificada con curl el 4-12-2026)

Formato de URL:

```
https://estadisticas.bcrp.gob.pe/estadisticas/series/api/{serie[-serie]}/{formato}/{fecha_inicio}/{fecha_fin}/{idioma}
```

| Elemento | Valores comprobados |
|---|---|
| Series | `PD04639PD` = TC sistema bancario SBS, **compra** · `PD04640PD` = TC sistema bancario SBS, **venta** (S/ por US$, 3 decimales según `config.series[].dec`) |
| Varias series | Separadas por guion: `PD04639PD-PD04640PD` |
| Formato | `json` y `csv` responden. El CSV usa `<br>` como separador de filas y entidades HTML en la cabecera |
| Fechas | `AAAA-MM-DD` |
| Idioma | `esp` (meses "Dic"), `ing` (meses "Aug"). Opcional: sin idioma también respondió |

Ejemplo real (`.../api/PD04639PD-PD04640PD/json/2026-11-25/2026-12-04/esp`, extracto):

```json
{"config":{"title":"Tipo de cambio","series":[
  {"name":"Tipo de cambio - TC Sistema bancario SBS (S/ por US$) - Compra","dec":"3"},
  {"name":"Tipo de cambio - TC Sistema bancario SBS (S/ por US$) - Venta","dec":"3"}]},
 "periods":[
  {"name":"30.Nov.26","values":["3.462","3.473"]},
  {"name":"01.Dic.26","values":["3.468","3.476"]},
  {"name":"02.Dic.26","values":["3.471","3.477"]},
  {"name":"03.Dic.26","values":["3.473","3.477"]},
  {"name":"04.Dic.26","values":["n.d.","n.d."]}]}
```

Detalles para el parser:

- El `Content-Type` llega como `text/html; charset=UTF-8` aunque el cuerpo sea JSON: no hay que fiarse de la cabecera.
- Las fechas vienen como `DD.Mmm.AA`, con el mes en el idioma pedido. Conviene pedir `ing` y mapear los meses.
- Los valores son cadenas y se recortan los ceros a la derecha (`"3.4"` = 3,400).
- `"n.d."` significa que no hay dato: no se guarda y se aplica la regla del último publicado.
- **Protección anti-bot:** en dos llamadas seguidas la API devolvió una página HTML de Incapsula (HTTP 200) en vez de JSON. Reintentar unos 20 segundos después funcionó. El ERP debe validar que el cuerpo sea JSON, reintentar con espera creciente, no hacer ráfagas y permitir carga manual. No se usó un User-Agent falso ni otra forma de evasión.
- Serie inexistente (`PD99999PD`): devolvió la misma página HTML, no un error JSON.

Diseño:

- Tarea diaria (por ejemplo, 9:00 y 18:00 hora de Lima) que pide los últimos 10 días. Se sobrescribe solo si el valor cambió, con auditoría.
- Tabla `tipo_cambio(moneda, fecha_cierre, compra, venta, fuente, obtenido_en, publicado)`. Para fechas sin dato no se inventa una fila: la consulta `tc_aplicable(fecha, tipo, regla)` busca la última `fecha_cierre <= fecha` (Renta) o aplica el desfase de publicación (IGV).
- Otras monedas (EUR y demás): el BCRP tiene series de "otras divisas". No se verificaron sus códigos. **[NV]**

## Diferencia de cambio al cierre de mes (partidas monetarias)

- Partidas **monetarias** (caja y bancos en moneda extranjera, cuentas por cobrar y por pagar, préstamos): se ajustan en cada cierre, mensual o anual, al TC de cierre (activo → compra; pasivo → venta). Reglamento LIR art. 34 b) y d); LIR art. 61 d).
- Partidas **no monetarias** (inventarios, activo fijo, anticipos que se liquidarán con bienes, inversiones permanentes): no se ajustan (LIR art. 61 g) para inversiones). Que los anticipos sean no monetarios es criterio de la NIC 21. **[INFERENCIA]**
- Cuentas PCGE: ver [[PE-ACC-002]], A6 (2019: 676/776; 2026: 658/758 y 676/776).

## Casos de prueba (datos sintéticos; TC de cierre de diciembre ficticios: compra 3,500, venta 3,510)

1. **Venta en dólares.** Factura del 01-12-2026 por US$ 1 180 (valor 1 000 + IGV 180). Para el IGV se usa el TC venta publicado; tomando 3,476 (cierre del 01.Dic.26 en la API): 1 180 × 3,476 = S/ 4 101,68.
   - Cierre al 31-12 (activo, compra 3,500): 1 180 × 3,500 = 4 130,00. Ganancia 28,32.
   - Asiento: D 1212 28,32 / C 776 (2019) o 758 (2026, **[INFERENCIA]**) 28,32.
2. **Compra en dólares.** 02-12-2026, US$ 590, venta 3,477: 2 051,43.
   - Cierre (pasivo, venta 3,510): 590 × 3,510 = 2 070,90. Pérdida 19,47.
   - Asiento: D 676 / 658 19,47 / C 4212 19,47.
3. **Banco en dólares.** US$ 10 000 contabilizados a 3,470 = 34 700,00. Cierre (compra 3,500) = 35 000,00. Ganancia 300,00.
   - Asiento: D 1041 300,00 / C 776 300,00.
4. **Cobranza del caso 1.** 15-01-2027 a compra 3,480: 1 180 × 3,480 = 4 106,40 contra un saldo de 4 130,00. Pérdida 23,60.
   - Asiento: D 1041 4 106,40 + D 676 23,60 / C 1212 4 130,00. Debe = Haber = 4 130,00.
5. Factura con fecha de emisión domingo → IGV con el último TC publicado (viernes o sábado según el desfase); Renta con el cierre del viernes.
6. Factura del 28-07-2026 (sin dato) → se usa el cierre del 24-07-2026 (compra 3,399, venta 3,411; dato real de la API).
7. La API responde HTML (Incapsula) → no se graba nada, se reintenta y se alerta si a las 12:00 no hay TC del día hábil anterior.
8. Intento de ajustar un inventario comprado en dólares al TC de cierre → bloqueado (partida no monetaria).

## Preguntas abiertas para el especialista

- Para el registro diario de compras y ventas en el RVIE y el RCE, ¿qué TC exige SUNAT: venta publicado en la fecha de emisión (art. 5 RLIGV) para ambos? ¿Y en contabilidad, compra para ventas y venta para compras?
- ¿Hora exacta de publicación de la SBS y desfase que aplica la tabla de SUNAT? Revisar a mano en sbs.gob.pe.
- Los anticipos en moneda extranjera, ¿se tratan como partida monetaria o no monetaria a efectos tributarios?
- En el PCGE 2026, ¿la diferencia de cambio de cuentas comerciales va a la 658/758 o a la 676/776?
