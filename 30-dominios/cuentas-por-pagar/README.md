---
id: dom-cuentas-por-pagar
title: Cuentas por pagar (CxP)
category: domain
domain: cuentas-por-pagar
projects: [backend-nest, web-angular, legacy-php-mithril]
tags: [cxp, egresos, pagos-a-proveedores, aprobacion, recurrentes, cron]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: tickets 5494–5504, 5850, 5853
  - type: qa-review
    reference: qa-review-text/conocimiento-control-egresos-nest.md
    note: secciones CxP 5494, 5495, 5496, 5497, 5504
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-egresos, dom-control-egresos-impresos, dom-control-egresos-importacion, epic-agsvk-4458-control-egresos]
---

# Cuentas por pagar (CxP)

Gastos comprometidos con proveedores que se aprueban y luego se pagan; cada pago crea un egreso (ver [Control de Egresos](../control-egresos/README.md)). Parte de la [épica 4458](../../40-epicas/agsvk-4458-control-egresos.md). Todo `historical` (10/11–03/12/2026).

## Entidades y flujo

1. **Alta** de CxP (estatus por aprobar). Nest exige vencimiento y fondo; Concepto ≤ 50 caracteres.
2. **Adjuntos** se suben **antes** de aprobar (aprobada → 409).
3. **Aprobar** (`Estatus` Y). Con pagos ya no se puede desaprobar (`CXP_CON_PAGOS`).
4. **Pago** total o parcial → egreso ligado por `pagoscxp`. Con pagos parciales solo el último egreso queda ligado a los adjuntos.
5. **Saldada** cuando el saldo llega a 0. Borrar el egreso de pago reabre el saldo.

"Agregar y crear egreso" (`CxPNuevo.php`, Nest `POST /control-cxp/con-pago`) crea la CxP y su egreso pagado en un paso.

Marcas de CxP: tipo `XP` en `SeleccionarAux` (en `CxPGrid.php` es la imagen `marcado.jpg` con title "Vivienda marcada").

## Permisos

Función `CxP`: 1 ver, 2 alta y marcar (y pagar), 3 editar, borrar, aprobar, `con-pago`.

## Endpoints (Nest, base `api-test…/api/--reportes/control-cxp`)

| Método y ruta | Notas |
|---|---|
| `GET /`, `GET /catalogos` | Params: fechaInicio/fechaFin, texto, idBanco, formaPago, idClasPres, idFondo, saldado, aprobado, orden (7), direccion, pagina, tamano. Campo `marcado` |
| `GET /:id` | Detalle con `Comentarios` (el listado no los trae). Desde 5853 (PR #888, 03/12) trae `pagos[]` |
| `POST /`, `PUT /:id`, `DELETE /:id` | Alta/edición/borrado (5495) |
| `PUT /:id/estatus {aprobar}` | 409 `CXP_CON_PAGOS` |
| `PUT /estatus?<filtros> {aprobar}` | Masivo → `{total, actualizadas, sinCambio, omitidasConPagos}` |
| `POST|DELETE /:id/marca`, `POST /marcas/filtro?<filtros>`, `DELETE /marcas` | `DELETE /marcas` quita **todas** las XP del usuario en el condominio, de cualquier mes |
| `POST /:id/pagos {Importe, FechaMov, IdCuentaBanco, FormaDePago, Referencia, Comentarios}` | Exige aprobada; devuelve `IdMovimiento` del egreso |
| `POST /con-pago` | Campos del alta + `IdCuentaBancoPago`; forma de pago obligatoria |
| `GET /excel`, `POST /importar`, `GET /importar/plantilla` | Ver [exportables](../control-egresos/impresos-y-exportables.md) e [importación](../control-egresos/importacion-csv.md) |
| `POST /api/--conciliacion/cxp-en-transito {IdCuentaBanco}` | `{cxp, total}`: aprobadas sin pagos |

En las rutas masivas `tamano` solo acepta 100/200/500 (reusa el DTO del listado).

Códigos: `CXP_NO_APROBADA` (409), `CXP_PAGO_EXCEDE_SALDO`, `CXP_INCOMPLETA`, `CXP_FORMA_PAGO_REQUERIDA`, `CXP_PAGO_IMPORTE_INVALIDO`; las reglas del egreso generado responden con `EGRESOS_*`.

## Reglas

- **Referencia:** `CxPNuevo.php` no la exige ni en "Agregar" ni en "Agregar y crear Egreso" (probado en vivo, egreso con `Referencia null`). Solo `CxPPago.php` y `EgresoNuevo.php` la piden si `FormaDePago != "EF"`. Nest: alta normal no la pide; `con-pago` y `/:id/pagos` sí. En México "01 Efectivo" también la exige. Esta diferencia motivó el ❌ de 5504 (27/11/2026) por CA2.
- Formas de pago por país también en CxP (5627); la regla de país no aplica a `con-pago` con `FormaPago:'EF'` en un egreso de otro país.
- **DELETE de CxP no valida fecha de cierre** (PUT sí): observación abierta desde 10/11/2026.
- **Nunca borrar CxP desde el PHP:** su BeforeDelete hace `DELETE FROM vimages/vfiles WHERE IdEgreso=<IdCxP>` y puede borrar adjuntos de egresos ajenos. Nest busca adjuntos por la columna `cxp`.
- Limpieza de una CxP con pago: DELETE del egreso de pago (reabre saldo) → desaprobar (`PUT /:id/estatus {aprobar:false}`) → DELETE de la CxP.
- Con archivos, "Guardar y crear egreso" en Angular = crear → subir → aprobar → pagar; un 400 en el pago deja la CxP aprobada sin pago (5504).

## CxP recurrentes (cron)

- 5502 (✅ 13/11/2026): el cron de recurrentes está apagado en testing a propósito (se activa con `NODE_ENV=production` + `CXP_RECURRENTES_CRON_HABILITADO=true`). Se probó con el repo del PR contra MariaDB desechable (shim `FOR UPDATE OF c` → `FOR UPDATE`, `SET timestamp` por conexión para simular días).
- El cron PHP legacy (`Vivook-2026/CronEmailing`) no está en GitHub (se despliega por FTP).
- Pendiente según la fuente: log PM2 de la 01:00 y CA4 en el corte.

## Legacy

- Grid `webapp.vivook.com/Accounting/CxPGrid.php?FechaInicio=dd/mm/aaaa&FechaFin=…&IdCuentaBanco&FormaDePago&NombreProv&IdCuenta&IdFondo&sConfirmado=Y|N&sSaldado=1` (cuenta "Mostrando información de N CxP"); paridad 14/14 con el listado Angular (5503, 26/11).
- Alta `CxPNuevo.php` (form `movimientos`: `Proveedor, Concepto, FechaMov, FechaVenc, Importe, Referencia, IdCuentaBanco1, FormaDePago, IdCuenta, IdFondo, Recurrente, Comentarios`; `Button_Insert1` = "Agregar y crear Egreso").
- Pago parcial: "Pagar gasto" (también en estatus N) → `CxPPago.php`.
- Detalle "Ver" (`Detalle(hex)`) muestra pagos con fecha e importe, no la cuenta. `CxPView.php?Movimiento=<código>` lista "Pagos realizados" en orden de alta, no por fecha.
- `CxPSubir_events.php` también filtra formas de pago por país.

## Escenarios QA

- Aislar masivos creando CxP QA en un mes futuro sin datos.
- Aprobar con y sin pagos; pago que excede saldo; pagos concurrentes (`Promise.all` de 3 llamadas).
- Catálogos inválidos: presupuesto de Ingresos, fondo de otro condominio, forma `Z9` (ojo: `99` "Otro/Por definir" sí es válida).
- Re-entrar a la pantalla Angular sin recargar (para conservar simulaciones de XHR): ver [estrategia Playwright/web](../../50-estrategias-prueba/playwright-web/README.md).

## Hallazgos abiertos

| Hallazgo | Estado | Fecha |
|---|---|---|
| DELETE de CxP no valida fecha de cierre | Observación | 10/11/2026 |
| 5504 formulario Angular: Referencia no bloquea como el legacy; 400 nunca marcan su campo (filtro global de Nest) | ❌ | 27/11/2026 |
| 5850 textos de plantilla en Angular | ❌ CA4, re-test solo pantalla | 03/12/2026 |
