---
id: dom-control-ingresos
title: Control de Ingresos
category: domain
domain: control-ingresos
projects: [backend-nest, web-angular, legacy-php-mithril, backend-node]
tags: [ingresos, permisos, terceros, anticipados, exportables, migracion]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: permisos por grupo de Control de Ingresos (5871) y brecha de URL directa
  - type: pdf
    reference: qa-review-pdf/Control de ingresos - Feedback detallado.pdf
    note: revisión QA de UI/UX de la pantalla Angular contra legacy (05/10/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: hallazgos de producción hasta 11/09/2026
  - type: memory
    reference: mem-qa-review/captura-pagos-4494-qa.md
    note: endpoint de listado y regla de terceros
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: 5615 bitácora con identificador
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: 5717 filtro Monato en Control de ingresos
  - type: qa-review
    reference: qa-review-text/conocimiento-control-egresos-nest.md
    note: módulos Nest compartidos con egresos
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-pagos, dom-control-egresos, dom-facturacion-cfdi]
---

# Control de Ingresos

Listado y acciones sobre los ingresos del condominio (movimientos `Naturaleza='I'`): confirmar, aplicar a adeudos, borrar, facturar, exportar y enviar recibos. La captura de pagos (terceros, anticipados, masivos, importación) está en [pagos](../pagos/README.md).

Implementaciones: legacy Mithril (`webapp.vivook.com/vvk-2020/financiero.html#!/control-ingresos?...`), legacy Node (`api-vvk`), Angular (`/condominio/control-ingresos`) sobre Nest. En producción el menú de Ingresos abre Mithril (dato del 18/11/2026). Todo `historical`.

## Permisos por nivel

Replicado de Mithril y validado por producto en AGSVK-5871 (comentario del 01/12/2026) `‹documented · skill-plan-de-pruebas-vivook/referencia/dominio.md · 2026-12-01›`:

| Nivel del grupo | Botones visibles |
|---|---|
| Ninguno (0) y Lectura (1) | Ninguno: ni facturación, ni exportables, ni envíos, ni "Aplicar ingresos marcados" |
| Alta (2) | "Aplicar ingresos marcados" y exportables PDF y Word |
| Sin restricciones (3) | Facturación (una factura / facturas individuales), exportables, Confirmar marcados, Aplicar marcados y Borrar marcados |

- Diferencia con legacy: mostrar de más = ❌ (fuga de permisos); ocultar algo que el legacy mostraba = observación (regla en [criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md)).
- **Brecha conocida (no bloqueante, legacy):** con nivel Ninguno el menú muestra "Sin accesos", pero la URL directa abre la pantalla en Mithril y en Angular (`/condominio/control-ingresos`): no hay acciones pero sí datos. Se recomendó un ticket aparte de guard por permiso; mientras no exista, reportar como observación.
- La app recarga `VVK_DATA` del servidor al iniciar: para simular permisos en el front hay que cambiar `localStorage` después del arranque (el grid sí toma el nivel simulado antes de recargar).

## Endpoints observados

| Endpoint | Proyecto | Notas |
|---|---|---|
| `POST /api/--reportes/control-ingresos {fechaInicio, fechaFin, deTerceros:'T'|'N'}` → `{data}` | Nest | Listado; sirve para comprobar que una acción no creó ingresos (antes/después) |
| `POST /api/--reportes/control-ingresos-movimientos {AptId, MovimientoId, …}` | Nest | Detalle/aplicaciones de un ingreso. Con `AptId:null` (ingreso de terceros) respondía 400 "AptId must not be less than 1…" y el front mostraba el mensaje crudo (05/10/2026); el legacy devolvía `{data: []}` |
| `POST /api/--reportes/confirmar-movimiento/:id {confirmar}` | Nest | Confirmar/desconfirmar |
| `src/reportes/confirmar-movimientos`, `borrar-movimientos`, `seleccionar-aux` | Nest | Compartidos con egresos, fijos a `Naturaleza='I'` aquí |
| `GET /api/--bitacora-mov/get/:condo/:ini/:fin` | Nest | Trae `Identificador` (hex del ID) desde 5615 (✅ 18/11/2026) |

- "De terceros" = `IdAppto IS NULL OR 0` (incluye los anticipados convertidos `ADE`); paridad con PHP/Node.
- Los endpoints de Control de Ingresos migrados a Nest devuelven **201** donde Node devolvía 200 (default de Nest en POST); datos idénticos 26/26 campos; Mithril lo tolera (hallazgo bajo, 2026-09).

## Comportamiento Angular vs legacy (revisión UI/UX del 05/10/2026)

Hallazgos del PDF de feedback sobre la pantalla Angular en test contra Mithril (pueden estar corregidos; `historical`):

| # | Tema | Observación |
|---|---|---|
| 1 | Filtros | Búsqueda por "Clave única" separada de los demás filtros; se sugirió agruparlos |
| 2 | Histórico | La vista histórica no indica el rango consultado; legacy sí lo muestra |
| 3 | Filtros activos | Difícil ver qué filtro está activo ("Con factura" seguía activo al cambiar de mes → lista vacía). Legacy usa casilla; se propuso interruptor y quitar "Sin factura" (no existe en legacy) |
| 4 | Separador decimal | Los importes no respetan el separador decimal del condominio |
| 5 | Persistencia | Confirmar o aplicar recarga y regresa a la fecha actual; Mithril conserva filtros en query params |
| 6 | Columnas/rendimiento | Columnas no se ajustan; lento con miles de registros (PHP más rápido con 4,026); columna "Factura" vacía en web y Excel, legacy trae enlace "Descargar factura PDF" |
| 7 | Fechas | Formato de fecha distinto al legacy |
| 8 | Ingreso de terceros | Error 400 de validación mostrado crudo (ver tabla de endpoints) |

Pendientes que el PDF dejó sin probar: aplicación de pagos, ingresos sin identificar y envío de recibos (contenido = ingreso).

Funciones perdidas en la migración (hallazgo de producción, 2026-09): confirmar/desconfirmar y editar por fila no existen en el Control de Ingresos Angular.

## Monato y STP en ingresos

- Filtro Monato (5717, ✅ con observaciones 25/11/2026, Angular #1475 / Mithril #1190): cuentas «Monato» por condominio; ningún condominio de prueba tiene STP y Monato a la vez.
- Botón del CEP en traspasos (5718, ✅ 20/11/2026) y CEP del envío Monato (5716): ver [pagos](../pagos/README.md#rieles-spei-stp-y-monato).

## Escenarios QA útiles

- Un caso por nivel de permiso (0–3) en front y por API; entrar por URL con nivel 0.
- Ingreso de terceros confirmado: abrir detalle.
- Cambiar de mes/periodo con filtros activos; separador decimal coma (Oaxaca está en coma decimal).
- Exportables y columna Factura contra el Excel legacy.

## Riesgos

- `delete-ingreso` no bloquea ingresos de Stripe/PayPal (hallazgo de producción, 2026-09) y corre `spRecalculaSaldos` de todo el condominio (ver [pagos](../pagos/README.md)).
- Enviar recibos manda correos reales a residentes: queda pendiente salvo captura local con Mailgun falso ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
