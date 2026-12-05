# Benchmark: Odoo Enterprise y SAP Business One en Perú

- **Fecha de verificación:** 2026-12-04
- **Odoo:** documentación oficial de la versión 19.0, nivel A para lo que Odoo declara de su producto. El código Enterprise no es auditable.
  - Copia local: `sources/oficial/odoo/peru-19.html` → `sources/texto/odoo-peru-19.txt`
- **SAP Business One:** SAP no publica una página de localización peruana de B1. La evidencia sale de tesis (C) y perfiles de partners (D/E).

## Odoo 19: módulos de Perú

| Módulo | Qué hace | Licencia |
|---|---|---|
| `l10n_pe` | Plan de cuentas, impuestos y tipos de documento | Community (LGPL-3; en el repo) |
| `l10n_pe_pos` | Datos fiscales del cliente editables desde el POS | Community (en el repo) |
| `l10n_pe_edi` | CPE: factura, boleta, NC y ND en UBL 2.1 | Enterprise (ausente del repo Community) |
| `l10n_pe_edi_stock` | GRE 2.0 (remitente y transportista); requiere Inventario | Enterprise (ídem) |
| `l10n_pe_reports` | RVIE 14.4, RCE 8.4 y 8.5, PLE 5.1, 5.3, 6.1, 1.1 y 1.2 | Enterprise (ídem) |
| `l10n_pe_reports_stock` | PLE 12.1 y 13.1 (kardex físico y valorizado) | Enterprise (ídem) |
| `l10n_pe_website_sale` | Tipo de documento de identidad y CPE en el eCommerce | Enterprise (ídem) |

Que un módulo sea Enterprise se infiere de que no está en `odoo/odoo` rama 19.0 (`sources/repos/odoo_l10n_pe`). La documentación no lo dice. **[INFERENCIA]**

## Odoo 19: cómo resuelve la facturación electrónica

- **Tres proveedores de firma:**
  - **IAP de Odoo** (recomendado): incluye el certificado y envía a la OSE **Digiflow**. Se cobra por crédito: 1 000 gratis y luego 1 000 créditos por 22 EUR, hasta 20 000 por 440 EUR. Se consume **un crédito por envío**, incluidos los reintentos tras un error y cada solicitud de baja. El cliente debe afiliar a Digiflow como OSE y como PSE en SUNAT.
  - **Digiflow directo:** certificado propio (.pfx), contrato con Digiflow y credenciales SOL.
  - **SUNAT directo:** certificado propio y usuario SOL en formato RUC + usuario.
- **Envío asíncrono:** el comprobante queda "por enviar" y lo despacha un cron cada hora o el botón "Enviar ahora". Si hay error, sigue "por enviar". Los errores de maestros se corrigen y se reintenta; los errores del comprobante obligan a volverlo a borrador.
- **Datos por línea:** "EDI Affectation Reason" (Catálogo 07) asociado al impuesto. Por cabecera: tipo de operación (Catálogo 51) y tipo de documento.
- **Producto:** el código UNSPSC es obligatorio.
- **Tipo de cambio:** se conecta a SUNAT, de forma automática o manual.
- **Detracciones:** los productos llevan campos de detracción y el tipo de operación debe ser **1001**.
- **Anticipos:** SUNAT no admite negativos, así que Odoo documenta un **rodeo manual**: factura de anticipo, factura final, nota de crédito sin productos con una línea de descripción y conciliación. Es un punto débil.
- **Baja:** "Request Cancellation" con motivo; genera un ticket y un CDR.
- **Exportación:** documento de identidad extranjero, operación de exportación e impuestos EXP.

## Odoo 19: lo que la documentación no menciona

- **Retenciones y percepciones del IGV:** ni comprobantes de retención y percepción ni su cálculo en pagos. No aparece en la página.
- Resumen diario de boletas: no se menciona. Las boletas aparecen como tipo de documento.
- SIRE por API: los reportes son exportaciones RVIE y RCE, sin integración declarada con la propuesta del SIRE.
- Planillas (PLAME, AFPnet), libros 3.x (Inventarios y Balances) y 7.x (Activos Fijos).
- Pago masivo de detracciones (TXT de [[PE-TRE-002]]).
- Cambios CPE 2027 (DOAE, penalidades): la documentación 19.0 no los recoge, lo cual es esperable porque rigen desde 2027.

## SAP Business One en Perú

- SAP no publica la localización peruana de B1; el cumplimiento llega por **add-ons de partners** (por ejemplo, Xplora Group anuncia en su perfil de SAP facturación electrónica y recepción de comprobantes). No se encontró una lista oficial de partners con su cobertura. **[E]**
- Caso G4S Perú (tesis UCSM 2018, C):
  - **SAP B1 configura la detracción por socio de negocio, no por artículo**, cuando la norma la define por bien o servicio.
  - Los archivos de recaudación bancaria y de débito automático se hacían a mano.
  - La consolidación multiempresa quedó pendiente.
  - Requisitos peruanos levantados: reportes legales, interfaz con CPE y planilla, pagos masivos a 4 bancos, conciliación automática y pago masivo de detracciones.
- Costo de referencia (tesis UCSM 2015, C): US$ 38 440, con 440 h de consultoría y 4 meses.
- Detalle en `research/academic-research/tesis-erp-peru.md` (T09, T13, T15a, T15b, T18).

## Lecciones para un equipo que construye ERP

1. **Lo que hasta Odoo Enterprise deja fuera es donde se puede diferenciar:** retenciones y percepciones, anticipos sin rodeos, SIRE por API, pago masivo de detracciones, planillas y libros 3.x y 7.x.
2. **El modelo por crédito con reintentos cobrados incentiva validar antes de enviar.** Un ERP propio debe validar localmente con las reglas del Excel de SUNAT (ver [[PE-CPE-001]]) antes de mandar a la OSE.
3. **La detracción va por bien o servicio (Anexos de la RS 183-2004), no por proveedor.** Es el error que la tesis de G4S documenta en SAP B1.
4. **El envío asíncrono con estados** (por enviar, enviado, por anular, anulado) y los reintentos idempotentes son el patrón a copiar.
5. **El tipo de afectación del IGV por línea, ligado al impuesto,** es la forma correcta de modelar el Catálogo 07.

## Pendiente

- Leer los manifiestos de los módulos Enterprise no es posible sin licencia. Si se consigue una base de prueba de Odoo Enterprise, revisar retenciones, boletas y SIRE en la práctica.
- Directorio de partners SAP en Perú con su cobertura (SIRE, PLE, detracciones): pedir cotizaciones si se necesita comparar.
