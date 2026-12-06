---
id: dom-pagos
title: Pagos, adeudos y aplicación de ingresos
category: domain
domain: pagos
projects: [backend-nest, web-angular, legacy-php-mithril, backend-node]
tags: [pagos, adeudos, anticipados, terceros, pagos-masivos, saldo-a-favor, aviso-de-cobro, estado-de-cuenta]
sources:
  - type: memory
    reference: mem-qa-review/captura-pagos-4494-qa.md
    note: captura de anticipados y terceros, importar pagos, aplicaciones
  - type: memory
    reference: mem-qa-review/pagos-masivos-4491-qa.md
    note: plantillas de pagos masivos y generación
  - type: memory
    reference: mem-qa-review/aviso-cobro-volumen-5872.md
    note: aviso de cobro PDF por volumen
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: hallazgos de producción en estado de cuenta, adeudos y fondos (hasta 11/09/2026)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-ingresos, dom-pagos-spei-stp-monato, dom-control-egresos-importacion, epic-agsvk-4494-captura-pagos, epic-agsvk-4491-pagos-masivos]
---

# Pagos, adeudos y aplicación de ingresos

Cómo entra el dinero de los residentes y cómo se aplica a sus adeudos. Rieles bancarios (STP, Monato, CEP): [spei-stp-monato.md](spei-stp-monato.md). Listado de ingresos y permisos: [Control de Ingresos](../control-ingresos/README.md). Todo `historical` salvo que se marque.

## Entidades

| Entidad | Descripción |
|---|---|
| Adeudo (cuota) | Cargo a una vivienda; puede tener descuento por pronto pago (`descuento`, `tipoDescuento:'M'`, `diasDescuento`) |
| Penalidad / recargo | Cargo adicional (tipo R); creado con `create-penalidad` |
| Ingreso | Movimiento `Naturaleza='I'`; tipos vistos: normal, anticipado (`ADE`), de terceros (`TER`, `IdAppto` nulo o 0) |
| Aplicación | Relación ingreso → adeudo con `montoAplicado` |
| Saldo a favor | Lo pagado sin aplicar; `POST /--reportes-financieros/get-saldo-a-favor {IdAppto}` |
| Plantilla de pago masivo | Póliza `yyyyMMddHHmmss` con filas por vivienda (ingresosdif) |

## Reglas

- **Reparto automático:** solo si Datos financieros → "Repartir ingresos automáticamente" = Sí. Ordena por **vencimiento** y aplica el pronto pago contra el saldo pendiente (5702).
- **Terceros:** "De terceros" = `IdAppto IS NULL OR 0` (incluye `ADE`); a un TER no se le pueden aplicar adeudos (`aplicar-pago-existente` → 400). Un TER se puede convertir en "sin identificar" (`POST /:id/convertir-sin-identificar`).
- **Referencia:** en catálogos SAT sin `EF`, "01 Efectivo" exige referencia (regla `EF` de Nest, igual que egresos).
- **Fecha de corte** (`FechaCierre`) bloquea movimientos anteriores; se configura en Datos financieros (ver [Control de Egresos](../control-egresos/README.md#fecha-de-cierre-fecha-de-corte)). Para escribir la fecha hay que teclear `dd/mm/aaaa` completo y cerrar el modal "Éxito" antes de volver a guardar.
- **Separador decimal y delimitador CSV** se configuran en la misma pantalla (son `mat-select`); los cambian otros QA: revisar antes de probar plantillas.
- **Plantillas masivas generadas no se borran.** `POST /plantillas/:poliza/generar` aplica solo si el reparto automático está en Sí. Ningún endpoint de lectura devuelve `IdPoliza`. El `totalAdeudo` de la plantilla no suma penalidades R (observación para el front 5707).

## Endpoints (Nest, `api-test…/api`)

| Área | Endpoints |
|---|---|
| Anticipados | `POST|GET|PUT|DELETE /--captura-pagos/anticipados[/:id]` `{apmtId?, concepto, importe, formaPago, referencia, fechaMov, comentarios, idCuentaBanco}` (5698, PR #753) |
| Terceros | `POST|GET|PUT|DELETE /--captura-pagos/terceros[/:id]`, `POST /:id/convertir-sin-identificar` (5697, PR #826) |
| Catálogos | `GET /--reportes-financieros/get-options-clasificacion-presupuestal`, `get-options-fondos`, `formas-pago/:CondoId`, `cuentas-bancarias-pago/:CondoId` |
| Aplicar / quitar | `POST /--reportes-financieros/aplicar-pago-existente {idMovimiento, aplicaciones:[{idMovimiento, montoAplicado}]}`; `GET …/movimiento/:id/aplicaciones`; `POST delete-aplicacion {IdMovimiento, IdAplication}` |
| Verificación | `get-saldo-a-favor {IdAppto}`, `POST /--financiero/get/bank-statements-v2`, `POST /--reportes-financieros/adeudos {IdAppto}`, `GET …/cuota/:id/editar`, `GET …/ingreso/:id/editar` (trae `FormaDePago`) |
| Adeudos QA | `create-cuota`, `create-penalidad`; limpieza `delete-aplicacion` → `delete-ingreso` → `delete-cuota` |
| Pagos masivos | `GET|POST /--captura-pagos/masivos/plantillas`; `/:poliza` (GET `?torre=&vivienda=`, PUT `{nombre?, filas:[{apmtId, importe, formaPago, referencia, fechaMov, comentarios, idCuentaBanco}]}`, DELETE); `/:poliza/reutilizar`; `/:poliza/viviendas/:apmtId/adeudos`; `POST /:poliza/generar` sin cuerpo (5696 PR #785, 5701 PR #818) |
| Importar pagos | Ver [importación CSV](../control-egresos/importacion-csv.md) |
| Aviso de cobro | `POST /--reportes/adeudos-recargos {fechaInicio, fechaFin}`; `POST /--financiero/pdf/aviso-cobro {apartmentsIds, movementsIds, includeFutureInvoices, tipoDescarga, printType}` |

## Aviso de cobro (5872, PR nest #882, 03/12/2026)

- El PDF sale **uno por vivienda** con los `movementsIds` seleccionados (filas = adeudos + recargos).
- La pantalla Adeudos y recargos **guarda la selección en BD** (`POST /--reportes/seleccionar-todos|seleccionar-aux`). Para probar sin escribir, llamar directo a `adeudos-recargos` y `pdf/aviso-cobro`.
- Volumen observado: zip pasa hasta ~1,000 viviendas; con 1,500 salió con 991 PDFs y 201 (tope silencioso); ~2,125 se corta a los 600 s; un único PDF con 2,125 pasa en 125 s (hallazgos del 03/12/2026).
- Para volumen real solo hay condominios de producción en modo solo lectura (ver [entornos autorizados](../../60-datos-qa/entornos-autorizados.md)); los datos cambian durante la prueba.

## Hallazgos abiertos

| Hallazgo | Proyecto | Estado según fuente | Fecha |
|---|---|---|---|
| `delete-aplicacion` deja `MontoAplicado` del ingreso negativo (1 → −1) y corre el saldo a favor de otras viviendas (O3) | Nest | Observación, ticket aparte pendiente | 01/12/2026 |
| `delete-ingreso` corre `spRecalculaSaldos` de todo el condominio (vivienda de prueba quedó con saldo a favor 240 / montoAplicado −117 cuando las aplicaciones reales daban 117) (O2) | Node/Nest | Observación, ticket aparte sugerido | 03/12/2026 |
| `delete-ingreso` no bloquea ingresos de Stripe/PayPal | — | Producción, sin ticket | 2026-09 |
| 5709 front de captura: X del buscador de clasificación guardaba el default; anticipado desde el panel no regresaba al panel; «No hay resultados» vs «Sin resultados» | Angular | ❌ 04/12 → ✅ re-test 04/12/2026 (PR #1535) | 04/12/2026 |
| Movimientos del día 31 invisibles en la vista Mensual del estado de cuenta Angular (`fechaFin` un día antes) | Angular | Producción, sin ticket; Mithril no lo tiene | 2026-09 |
| Detalle de fondo corta a 25 filas | Angular | Corregido por PR956 según la fuente | 2026-09 |
| "Enviar por Email" en Estado de Cuenta Masivo despacha a todos sin confirmación | Angular | Producción, sin ticket | 2026-09 |
| Adeudos y Recargos en inglés y Morosos con claves i18n sin resolver | Angular | Producción (visto en condos de prueba) | 2026-09 |
| "Nuevo descuento" del estado de cuenta legacy no migrado | Angular | Producción | 2026-09 |
| Captura de adeudos/penalidades acepta monto 0, coma → 400, fecha invertida se guarda; comprobante validado solo por extensión | Nest/Angular | Producción | 2026-09 |
| ~70 `POST seleccionar-aux` en cadena al recargar tras "marcar todos" | Angular | Bajo | 2026-09 |

## Escenarios QA útiles

- Antes/después con `control-ingresos`, `get-saldo-a-favor` y `adeudos` de la vivienda; nunca solo con la pantalla.
- Pago con pronto pago vigente y vencido; pago que cubre varios adeudos (orden por vencimiento).
- Anticipado convertido (`ADE`): desconfirmar (`confirmar-movimiento {confirmar:false}`) antes de borrarlo.
- Permiso Ingresos 1/2: no hay usuario no-admin con esos niveles en Oaxaca; los 403 se validaron por unit test (5696).

## Riesgos

- test escribe en producción; limpiar con el orden `delete-aplicacion` → `delete-ingreso` → `delete-cuota`, sabiendo que `delete-ingreso` recalcula saldos de todo el condominio (avisar antes).
- Plantillas generadas y adeudos ajenos en los condominios de prueba no se borran ([datos de prueba](../../60-datos-qa/fixtures-publicables.md)).
- Avisos de cobro, recibos y estados de cuenta por correo llegan a residentes y admins externos ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
