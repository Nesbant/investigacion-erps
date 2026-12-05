# RS 000048-2026/SUNAT: Anexo, parte 1 (líneas 1-1010)

Fuente: `sources/texto/rs-000048-2026-anexo.txt` (pdftotext -layout). Se cita la línea aproximada como `L#`.
Vigencia: la RS 000143-2026/SUNAT la posterga a 2027 (lo detalla otro análisis).

Convenciones:
- **CE** = Condición de emisión (si falta, el documento "no existe", L160 y L333).
- **RM** = Requisito mínimo.
- **RI** = Información mínima de la representación impresa o digital.
- Sin marca = literal del texto. **[INFERENCIA]** = deducción propia. **[ILEGIBLE]** = no se pudo reconstruir.
- **Anexo 8** = catálogo de códigos de la RS 097-2012/SUNAT (L164, L337).

Qué **no** trae el texto: rutas XML/UBL, códigos de error de validación, plazos de envío ni estados. Saldrán de la guía UBL o el listado de validaciones de SUNAT, que no están en este archivo.

Contenido del tramo:

| Líneas | Contenido |
|---|---|
| L1-165 | Anexo I: nuevo **Anexo N.º 29**, DAE SEAE |
| L166-338 | Anexo II: nuevo **Anexo N.º 30**, DOAE |
| L339-415 | Anexo III: modifica el Anexo 1 (Factura): campos de contrato de colaboración |
| L416-487 | Anexo IV: modifica el Anexo 2 (Boleta): lo mismo |
| L488-727 | Anexo V: modifica el Anexo 3 (Nota de crédito): admite el DAE y el tipo '56', más campos de contrato |
| L728-983 | Anexo VI: modifica el Anexo 4 (Nota de débito): lo mismo |
| L984-1008 | Anexo VII: modifica el Anexo 5-A (Resumen diario) |
| L1009 | Empieza el Anexo VIII (fuera de este tramo) |

---

## 1. Anexo N.º 29: Documento Autorizado Electrónico SEAE (DAE SEAE), L1-165

### 1.1 Qué es

- Es un documento autorizado electrónico, tipo **'56'** del catálogo 01 (L44-51).
- Documenta el cobro del **TUUA** (Tarifa Unificada de Uso de Aeropuerto). El campo 15 dice: "importe del TUUA sin incluir el IGV" (L105).
- Lo emite un emisor electrónico con RUC **activo y habido** (L37-41). **[INFERENCIA]** Es el operador o concesionario del aeropuerto.
- Identifica al **pasajero**, "el sujeto que realizará el viaje vía aérea" (L163).
- Identifica al **usuario**, "el sujeto que sustenta el gasto o costo para efectos del impuesto a la renta, pudiendo calificar a su vez como pasajero" (L165).
- El mismo formato sirve para **informar el tipo '28'**: el documento autorizado emitido en **contingencia**, según el art. 4 de la RS 300-2014/SUNAT (L53-59).
  - **[INFERENCIA]** El tipo '28' es el documento autorizado físico o preimpreso de aeropuerto (etiqueta TUUA) que se informa luego en formato electrónico.
- Relación con otros CPE:
  - La NC y la ND electrónicas pueden modificar el **DAE**. Sus encabezados dicen "Si se modifica factura electrónica o el DAE" (L493, L697, L732, L872).
  - El campo 41 exige que la numeración corresponda a "una factura electrónica o DAE" (L643, L883).
  - La serie de la NC o ND empieza con **F** cuando modifica un tipo '28' o '56' (L518-520, L757-759).
- El contenido también debe cumplir el **literal f) del Anexo 9-A** (L161). Ese literal no está en este tramo.
- **[INFERENCIA]** "SEAE" sería el nombre del sistema o servicio de emisión aeroportuaria. El texto no desarrolla la sigla.

### 1.2 Campos

La tabla está partida en dos páginas (L1-121 y L122-159). Las X se ubicaron por la columna en que caen.

| N.º | Campo | CE | RM | RI | Formato / validación | Catálogo | Descripción / reglas | Línea |
|---|---|---|---|---|---|---|---|---|
| 1 | Fecha de emisión | X | X | X | Alfanumérico de 10, `yyyy-mm-dd` | | Si se informa el tipo '28', va la fecha de ese documento. | L15-20 |
| 2 | Hora de emisión | X | X | | Alfanumérico de 8, `hh:mm:ss`, no mayor a 23:59:59 | | Si es tipo '28', va `00:00:00`. | L21-23 |
| 3 | Firma digital | X | X | | Válida, vigente y del emisor | | Puede ser la del PSE si está inscrito y el emisor lo autorizó en SOL. | L24-32 |
| 4 | Apellidos y nombres, denominación o razón social (emisor) | X | X | X | Campo lleno | | | L34-36 |
| 5 | Número de RUC (emisor) | X | X | X | RUC válido; emisor **activo y habido** al emitir | | La RI muestra "RUC" y el número. | L37-41 |
| 6 | Tipo de documento | X | X | X | Código '28' o '56' | 01 | '56' = DAE SEAE, y la RI muestra "Documento Autorizado Electrónico SEAE". '28' = documento emitido en contingencia (RS 300-2014). | L42-59 |
| 7 | Numeración (serie y número) | X | X | X | Serie de 4 caracteres que empieza con **C** (ej. C001). Correlativo de hasta 9, desde 1. Sin repetir numeración. | | Tipo '28': numeración de **hasta 14 caracteres**. | L60-72 |
| 8 | Tipo de moneda | X | X | X | | 02 | | L73-74 |
| 9 | Identificación del aeropuerto | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | Alfanumérico de 3 | | Código oficial **IATA**. | L75-79 |
| 10 | Tipo y número de documento de identidad del pasajero | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | 06 | Pasajero (nota 4). | L80-85 |
| 11 | Apellidos y nombres del pasajero | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | | Remite a la nota (2): literal f) del Anexo 9-A. | L86-88 |
| 12 | Tipo y número de documento de identidad del usuario | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | 06 | Usuario (nota 6). | L89-93 |
| 13 | Apellidos y nombres, denominación o razón social del usuario | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | | Remite a la nota (2). | L94-96 |
| 14 | Tipo de vuelo | X | X | X | 1 = nacional; 2 = internacional; 3 = transferencia internacional-internacional; 4 = transferencia nacional-nacional | Lista propia, no es de catálogo | | L98-104 |
| 15 | Valor del servicio | X | X | | Campo lleno | | Importe del TUUA **sin** IGV ni otros tributos, cargos o descuentos. | L105-107 |
| 16 | Total valor del servicio, operaciones gravadas (IGV) | X | X | X | | | Valor de venta gravado. La RI puede decir "OP. GRAVADA". | L109-115 |
| 17 | Total de IGV | X | X | X | | | La RI puede decir "IGV". | L116-118 |
| 18 | Importe total | X | X | X | | | Importe total pagado. La RI puede decir "IMPORTE TOTAL". | L119-121 |
| 19 | Tipo e identificación de la compañía de aviación comercial | | X (probable) | | Tipo: 1 = RUC; 2 = código IATA; 3 = denominación o razón social | Lista propia | Se llena si se tiene. 1 si la aerolínea tiene RUC; 2 si no tiene RUC; 3 si no tiene RUC ni código IATA. Para el tipo '28' es opcional. | L132-148 |
| 20 | Número de asiento | | | | Campo lleno | | | L149 |
| 21 | Número de boleto de viaje aéreo | | X (probable) | | Campo lleno | | Se llena si se tiene. | L150-152 |
| 22 | Número de vuelo | | X (probable) | | Campo lleno | | Se llena si se tiene. Para el tipo '28' es opcional. | L152-155 |
| 23 | Fecha de vuelo | | X (probable) | | Alfanumérico de 10, `yyyy-mm-dd` | | Para el tipo '28' es opcional. | L154-156 |
| 24 | Número de tarjeta de embarque (boarding pass) | | X (probable) | | Campo lleno | | | L157-159 |

Notas sobre la reconstrucción:

- **Campos 9 a 13:** la extracción no muestra ninguna X. O son opcionales o las marcas se perdieron. Hay que confirmarlo en el PDF.
- **Campos 19, 21, 22, 23 y 24:** la X cae bajo "Requisito mínimo". En el 24 está desplazada, entre RM y RI.
- **Descripciones de los campos 21 a 23:** "Deberá consignar este dato si lo tuviera" y "En caso de tipo '28', esta información será opcional" están entre filas. Asignarlas al campo exacto es **[INFERENCIA]**.

### 1.3 Reglas de negocio

- **Unicidad:** la numeración no debe haberse usado antes (L70-72).
- **Tipo '28' en contingencia:**
  - Fecha = la del documento físico.
  - Hora = `00:00:00`.
  - Numeración de hasta 14 caracteres.
  - Aerolínea, número de vuelo y fecha de vuelo son opcionales.
- **Montos:** valor del servicio = TUUA sin IGV. **[INFERENCIA]** Campo 18 = campo 16 + campo 17, y campo 16 = campo 15 cuando se cobra un solo TUUA. El texto no fija el cuadre.
- **Línea única:** **[INFERENCIA]** No hay sección de ítems. Es un documento de un solo servicio por pasajero.
- **Plazos y estados:** no figuran en este tramo.

---

## 2. Anexo N.º 30: Documento de Atribución Electrónica (DOAE), L166-338

### 2.1 Qué es

- Es el documento tipo **'25'** del catálogo 01 (L208-211). La RI lo llama "Documento de Atribución Electrónica".
- Lo emite el operador de un **contrato de colaboración empresarial sin contabilidad independiente**.
  - El campo 13 pide la resolución que autoriza a **no llevar contabilidad independiente** (L241-249).
  - **[INFERENCIA]** Quien emite es el operador. El texto solo dice "emisor electrónico".
- Lo recibe cada **partícipe**, que debe tener RUC (L231-233).
- Sirve para atribuirle, por periodo tributario y según su **porcentaje de atribución**:
  - las adquisiciones gravadas y no gravadas;
  - el **crédito fiscal (IGV)**;
  - los costos y gastos no afectos al IGV (L179-181, L263-325).
- **[INFERENCIA]** Base legal: art. 19 de la Ley del IGV (atribución del crédito fiscal en contratos de colaboración). Es la versión electrónica del documento de atribución en papel (RS 022-98/SUNAT). El texto no lo cita.
- El contenido también debe cumplir el **literal g) del Anexo 9-A** (L335).

### 2.2 Campos

| N.º | Campo | CE | RM | RI | Formato / validación | Catálogo | Descripción / reglas | Línea |
|---|---|---|---|---|---|---|---|---|
| 1 | Periodo tributario de atribución | X | X | X | `AAAAMM`, 01 <= MM <= 12 | | Mes y año del crédito fiscal atribuido. | L179-181 |
| 2 | Fecha de emisión | X | X | X | Alfanumérico de 10, `yyyy-mm-dd` | | | L185-187 |
| 3 | Firma digital | X | X | | Válida, vigente y del emisor | | | L191-193 |
| 4 | Apellidos y nombres, denominación o razón social (emisor) | X | X | X | Campo lleno | | | L196-198 |
| 5 | Nombre comercial | | X | X | Campo lleno | | Se llena si se tiene. | L199-201 |
| 6 | Domicilio fiscal | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | | La fila no trae marcas ni validación. | L202 |
| 7 | Número de RUC (emisor) | X | X | X | RUC válido | | La RI muestra "RUC" y el número. | L203-205 |
| 8 | Tipo de documento | X | X | X | Código '25' | 01 | La RI muestra "Documento de Atribución Electrónica". | L207-211 |
| 9 | Numeración (serie y número) | X | X | X | Serie de 4 caracteres que empieza con **F** (ej. F001), "sujeto a validación del usuario". Correlativo de hasta **8**, desde 1. | | | L213-223 |
| 10 | Tipo de moneda | X | X | X | | 02 | La RI muestra el signo o la descripción de la moneda. | L224-228 |
| 11 | Tipo y número de documento de identidad del partícipe | X | X | X | Tipo **"6" (RUC)** | 06 | La RI muestra la denominación del tipo y el número. | L230-234 |
| 12 | Apellidos y nombres, denominación o razón social del partícipe | X | X | X | Campo lleno | | | L235-237 |
| 13 | N.º de resolución | X | X | | Alfanumérico de 21 | | Número de la resolución que autoriza a no llevar contabilidad independiente. Si hubo silencio administrativo positivo, se consignan ceros. | L241-249 |
| 14 | Denominación o número del contrato | | X | | Alfanumérico de hasta 30 | | | L254-256 |
| 15 | Porcentaje de atribución (%) | X | X | X | Rango 0.01 a 99.99 | | La RI muestra "Porcentaje de atribución:", el valor y "%". | L262-266 |
| 16 | Valor de operaciones afectas al IGV | X | X | X | | | Adquisiciones gravadas con IGV. Incluye el ISC gravado con IGV. | L268-272 |
| 17 | Valor de operaciones no afectas, IGV | X | X | X | | | Adquisiciones exoneradas o inafectas. Incluye el ISC. | L273-277 |
| 18 | IGV de operaciones afectas | X | X | X | | | | L279-281 |
| 19 | Costos y gastos no afectos al IGV | X | X | X | | | Costos sin comprobante de pago: personal, amortización de activos, etc. | L282-288 |
| 20 | Valor de operaciones afectas al IGV atribuido | X | X | X | Si campo 16 ≠ 0: campo 16 × campo 15. Si no: 0. | | | L290-296 |
| 21 | Valor de operaciones no afectas IGV atribuido | X | X | X | Si campo 17 ≠ 0: campo 17 × campo 15. Si no: 0. | | | L297-303 |
| 22 | Monto del crédito fiscal atribuido | X | X | X | Si **campo 20** ≠ 0: campo 18 × campo 15. Si no: 0. | | | L304-310 |
| 23 | Costos y gastos no afectos al IGV atribuido | X | X | X | Si campo 19 ≠ 0: campo 19 × campo 15. Si no: 0. | | | L311-317 |
| 24 | Total montos atribuidos | X | X | X | Campo 20 + campo 21 + campo 22 + campo 23 | | | L319-325 |
| 25 | IGV, régimen de recuperación anticipada | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | Sección "Datos adicionales de IGV sujeto a régimen de Recuperación Anticipada". Sin marcas ni validación. | L326-329 |
| 26 | Norma del régimen de recuperación anticipada | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | [ILEGIBLE] | | Sin marcas ni validación. | L330-332 |

Detalles del texto que conviene saber:

- **Campo 13:** dice "21 caracteres", pero el ejemplo entre comillas tiene **20 ceros** (L248-249). Es una inconsistencia del texto. **[INFERENCIA]** Prevalece la longitud de 21.
- **Campo 15 en los cálculos:** se multiplica por el porcentaje. **[INFERENCIA]** Hay que dividir entre 100. El texto no define el redondeo ni la tolerancia.
- **Campo 22:** su condición depende del campo **20** (afectas atribuido), no del campo 18 (L304-306).

### 2.3 Reglas de negocio

- **Un DOAE por partícipe y periodo:** **[INFERENCIA]** El documento lleva un solo partícipe (campos 11 y 12), un solo porcentaje y un solo periodo. El operador emitiría un DOAE por partícipe por mes.
- **Totales, no detalle:** los montos 16 a 19 son totales del periodo. No hay líneas por comprobante de compra. **[INFERENCIA]** El ERP debe sumar las compras del contrato en el periodo.
- **Lado del partícipe:** **[INFERENCIA]** El partícipe usa el DOAE recibido para sustentar crédito fiscal y costo o gasto en su Registro de Compras.
- **Plazos y estados:** no figuran en este tramo.

---

## 3. Cambios a otros anexos en el mismo tramo

### 3.1 Factura (Anexo 1), boleta (Anexo 2), NC (Anexo 3) y ND (Anexo 4): contrato de colaboración

Son campos nuevos y opcionales. Los usa:

- **a)** el **partícipe** que vende como integrante del contrato;
- **b)** el **proveedor** que vende a un adquirente integrante del contrato, "en la medida que este último le proporcione tal información".

| Dato | Formato | Factura | Boleta | NC | ND |
|---|---|---|---|---|---|
| a) Número o denominación del contrato | Alfanumérico de hasta 50 | 146 (L352-358) | 117 (L433-436) | 46 (L665-671) | 46 (L915-923) |
| a) Tipo o descripción del contrato (consorcio, joint venture, otro) | Alfanumérico de hasta 250 | 147 (L362-368) | 118 (L440-446) | 47 (L672-676) | 47 (L926-930) |
| a) % de participación del partícipe | 0.01 a 99.99 | 148 (L372-377) | 119 (L451-454) | 48 (L677-681) | 48 (L933-937) |
| b) Número o denominación del contrato | Alfanumérico de hasta 50 | 149 (L382-388) | 120 (L460-464) | 49 (L682-687) | 49 (L941-948) |
| b) Tipo o descripción del contrato | Alfanumérico de hasta 250 | 150 (L393-400) | 121 (L467-474) | 50 (L688-692) | 50 (L951-957) |
| b) % de participación del adquirente o usuario | 0.01 a 99.99 | 151 (L405-408) | 122 (L476-480) | 51 (L708-714) | 51 (L960-966) |

- En la NC y la ND, el caso b) solo aplica si el dato ya está en el comprobante que se modifica.
- Ojo: el contrato admite **hasta 50** caracteres en factura, boleta y notas. En el DOAE (campo 14) admite **hasta 30**.

### 3.2 Nota de crédito y nota de débito: series

**Serie F** (L510-527 y L749-768). Se usa cuando el documento que se modifica es:

- '01';
- '12', '16' o '55' con derecho a crédito fiscal o costo (en la ND: solo '16' y '55');
- '06', '13', '15', '21', '24', '28', '29', '30', '34', '35', '37', '42', '43', '45' o **'56'**, con o sin derecho a crédito;
- '18' en operaciones distintas al literal b) del numeral 1.18 del art. 1 de la RS 206-2019.

**Serie S:** cuando se modifica '14' o '36' (L528-529, L769-771).

**Serie B:** cuando se modifica '03'; '12', '16' o '55' sin derecho a crédito; o '18' en el caso del literal b) del numeral 1.18 (L519-525, L759-768).

Además:

- El correlativo admite hasta 8 posiciones (L524, L530).
- Campo 41: la serie y el número del documento modificado deben corresponder a una **factura electrónica o DAE**. Cada nota modifica un solo comprobante (L639-659, L881-909).
- En la ND, el campo 41 no es exigible si el tipo de ND es '03' (L902-904). **[INFERENCIA]** Es el código "penalidades" del catálogo 10.
- Nota (8) de la ND: "Las notas de débito por penalidades siempre deben emitirse como operaciones inafectas" (L983).
- Detalle de ítems y totales de la NC y la ND (L545-631, L788-868): se precisan las exclusiones para el recibo por servicios públicos, el boleto de transporte terrestre o ferroviario y la factura por créditos hipotecarios (L811).

### 3.3 Resumen diario (Anexo 5-A), L984-1008

- **9-A:** nombre o razón social del adquirente. Condicional: se llena si la boleta tiene ese dato (L996-997).
- **16-A:** sumatoria de tributos de operaciones gratuitas. Usa el catálogo 05. Solo si la boleta tiene operaciones gratuitas gravadas (L1002-1004).

---

## 4. Catálogos mencionados

| Catálogo | Uso | ¿Nuevo o cambiado? |
|---|---|---|
| 01 (tipo de documento) | '56' DAE SEAE, '28' contingencia aeroportuaria, '25' DOAE | **[INFERENCIA]** El '56' es un código nuevo. El '25' y el '28' ya existirían. Hay que verificarlo en la parte del anexo que modifica el Anexo 8. |
| 02 (moneda) | DAE y DOAE | Sin cambio visible |
| 05 (tributos) | Resumen diario 16-A, NC y ND | Sin cambio visible |
| 06 (documento de identidad) | Pasajero y usuario del DAE; partícipe del DOAE (solo '6') | Sin cambio visible |
| 07 y 08 (afectación IGV, sistema ISC) | NC y ND | Sin cambio visible |
| Listas propias del DAE | Tipo de vuelo 1 a 4; tipo de identificación de la aerolínea 1 a 3 | No están en un catálogo numerado. Ver preguntas abiertas. |
| Externo: IATA | Código del aeropuerto (3) y de la aerolínea | Referencia externa |

---

## 5. Impacto para un ERP

### 5.1 DAE SEAE (tipo '56')

Solo aplica a clientes que operan aeropuertos. Para el resto, el impacto es del lado de **compras**: deben recibir el DAE de sus colaboradores que viajan y registrarlo como costo o gasto con crédito fiscal.

Entidades y campos:

- **Tipo de documento:** agregar '56' y '28' al maestro, con serie que empieza con C.
- **Documento DAE**, cabecera con:
  - fecha y hora;
  - serie C### y correlativo de hasta 9 (hasta 14 si es '28');
  - moneda;
  - aeropuerto IATA (3);
  - tipo de vuelo (1 a 4);
  - valor del servicio, operaciones gravadas, IGV e importe total.
- **Pasajero:** tipo y número de documento (catálogo 06) y nombre.
- **Usuario que sustenta el gasto:** tipo y número de documento (catálogo 06) y nombre. Puede ser el mismo pasajero.
- **Datos de vuelo:**
  - aerolínea: tipo 1, 2 o 3 más el valor;
  - asiento, boleto, número de vuelo, fecha de vuelo y boarding pass.

Procesos:

- Emitir, firmar (propia o por PSE) y enviar.
- Informar el tipo '28' emitido en contingencia, con sus reglas especiales.
- Generar la representación impresa con las denominaciones exigidas.

Compras:

- Admitir el tipo '56' en el Registro de Compras y en la recepción de XML.
- Asociar el documento al usuario (RUC de la empresa) frente al pasajero (empleado).

NC y ND:

- Permitir referenciar un '56' con serie F.

### 5.2 DOAE (tipo '25')

Entidades:

- **Contrato de colaboración empresarial:**
  - denominación o número (hasta 30 para el DOAE; hasta 50 para los CPE);
  - tipo (consorcio, joint venture u otro);
  - resolución de no contabilidad independiente (21 caracteres; ceros si hubo silencio positivo);
  - operador.
- **Partícipes:** RUC, razón social y % de atribución entre 0.01 y 99.99. **[INFERENCIA]** Conviene validar que los porcentajes sumen 100 por contrato. El texto no lo pide.
- **Documento DOAE, cabecera:**
  - periodo AAAAMM;
  - fecha de emisión;
  - serie F### y correlativo de hasta 8;
  - moneda;
  - partícipe;
  - resolución y contrato;
  - porcentaje.
- **Montos base:** campos 16 a 19.
- **Montos atribuidos:** campos 20 a 23 y total (24).
- **Recuperación anticipada:** campos 25 y 26, con formato por confirmar.

Procesos:

1. Acumular por contrato y periodo las compras del contrato: gravadas, no gravadas, IGV, y costos sin comprobante como planilla y amortización.
2. Calcular la atribución por partícipe, con regla de redondeo configurable hasta que SUNAT la defina.
3. Emitir un DOAE por partícipe, firmarlo y enviarlo.
4. Generar la representación impresa.
5. Del lado del partícipe: recibir el DOAE y registrarlo en compras como sustento del crédito fiscal del periodo.

### 5.3 Factura, boleta, NC y ND

- Agregar a la cabecera un **bloque opcional de contrato de colaboración**, en dos variantes:
  - a) emisor partícipe;
  - b) proveedor que vende a un partícipe.
- El bloque tiene: número o denominación (50), tipo o descripción (250) y % (0.01 a 99.99).
- Guardar estos datos en el maestro del cliente o proyecto para el caso b).
- NC y ND: agregar '56' a la regla de serie F y validar referencias a DAE.
- ND por penalidades (tipo '03'): forzar operación inafecta y no exigir documento de referencia.
- Resumen diario: enviar 9-A (nombre del adquirente) y 16-A (tributos de gratuitas) cuando corresponda.

---

## 6. Preguntas abiertas

1. ¿Qué marcas de CE, RM y RI tienen los campos 9 a 13 del DAE (aeropuerto, pasajero, usuario)? La extracción no las muestra. Hay que revisar el PDF.
2. ¿Los campos 19 a 24 del DAE son RM o RI? Las X están desalineadas.
3. ¿Qué formato y obligatoriedad tienen los campos 6 (domicilio fiscal), 25 y 26 (recuperación anticipada) del DOAE? Las filas vienen vacías.
4. Campo 13 del DOAE: ¿21 caracteres o 20 ceros? El texto es inconsistente.
5. ¿Qué regla de redondeo y tolerancia aplica a los campos 20 a 24 del DOAE? ¿El % se divide entre 100?
6. ¿Qué dicen los literales f) y g) del Anexo 9-A (validaciones adicionales del DAE y del DOAE)? No están en este tramo.
7. ¿Cuáles son las rutas XML/UBL y los códigos de error de ambos documentos? ¿Se publicará una guía o un esquema propio para el DAE y el DOAE, o usarán una estructura de factura?
8. ¿Cuáles son los plazos de envío y los canales? ¿SEE-SOL, SEE-Del contribuyente, OSE? ¿Hay estados (aceptado, observado, rechazado) o resumen diario para el DAE?
9. ¿Las listas "tipo de vuelo" y "tipo de identificación de la aerolínea" pasan a ser catálogos numerados del Anexo 8?
10. ¿El '56' es un código nuevo del catálogo 01? ¿Cambia el nombre del '25' o del '28'? Hay que verificarlo en la parte del anexo que modifica el Anexo 8.
11. ¿Quién emite el DOAE: solo el operador o también otros partícipes? ¿Puede emitirse a un partícipe sin RUC? El texto exige el tipo '6'.
12. ¿Hay que validar que la suma de porcentajes del contrato sea 100?
