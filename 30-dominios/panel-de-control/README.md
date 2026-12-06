---
id: dom-panel-de-control
title: Panel del administrador, configuración del condominio y aislamiento por CondoId
category: domain
domain: panel-de-control
projects: [backend-nest, backend-node, web-angular, legacy-php-mithril]
tags: [panel-admin, seguridad, condoid, configuracion, reportes, guards]
sources:
  - type: memory
    reference: mem-qa-review/panel-de-control-5619.md
    note: AGSVK-5619 panelDeControl (27/11/2026)
  - type: memory
    reference: mem-qa-review/configurar-reportes-5830.md
    note: AGSVK-5830 configurar-reportes (03/12/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: panel del administrador sin guard y módulos financieros por URL (2026-05 a 2026-09)
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-tickets-incidencias, dom-control-ingresos, dom-pagos]
---

# Panel del administrador y aislamiento por condominio

Pantallas de resumen y configuración del condominio, y la regla transversal de seguridad que varios tickets de noviembre 2026 corrigieron: **el condominio sale del token, nunca del body, la query ni el path**. Todo `historical`.

## Regla transversal: CondoId del token

| Caso | Comportamiento esperado (Nest corregido) |
|---|---|
| `CondoId` en query/body/path distinto al del token | Se ignora o responde 403 `CondoId no autorizado` |
| Residente en endpoint de admin | 403 |
| Sin token | 401 |

Tickets donde se verificó en Nest: 5619 (`panelDeControl`), 5830 (`configurar-reportes`), 5836 (configuración de visitas, ver [accesos](../accesos/README.md)), 5833 (personal, ver [tickets](../tickets-incidencias/README.md)), 5262 (tickets). En todos, **el Node legacy (`api-vvk`) seguía sin validar** al cierre de cada ticket; el front que todavía llama a Node hereda el hueco. Regla de veredicto: un bug de back fuera del alcance de un ticket de front va en ticket aparte ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Panel de control (5619)

- Nest `api-test…/api/--financiero/panelDeControl` ignora `?CondoId` y da 403 a residentes (PR nest #814). Angular lo llama vía `apiURLNest` y lo cachea (`allowedCacheEndpoints`): para ver la llamada usar `performance.getEntriesByType('resource')`.
- Mithril (`vivook-mas` `PanelAdministradorV2.js`) llama a Node (`Vvk.API.url` = api-vvk), y `FinancieroRouter.js:2771` usaba `req.query.CondoId`: el token de un residente leía el panel de otro condominio. Re-test con Node #1986 en local ✅ con observaciones (27/11/2026); #1986 quedó sin fusionar.
- Rutas Angular: `/condominio/panel-del-administrador` y `/condominio/panel-del-empleado`. `/condominio/panel-administrador` no existe y cierra la sesión.

## Configurar reportes (5830, PR nest #887, ✅ con observaciones 03/12/2026)

- Admin con otro CondoId → 403; residente → 403; sin token → 401.
- La pantalla Angular "Configurar reportes" usa `environment.apiURL` = Node, que sigue con el bug (`FinancieroRouter.js:3409`): observación O1 (Alta), sin ticket aparte.
- Probar escrituras sin dejar cambios: en otro condominio, mandar el PUT con los mismos valores que ya tiene; en Oaxaca, cambiar `DetIng` y regresarlo a 0/0.

## Datos financieros

Pantalla `/condominio/panel-del-administrador/datos-financieros`: fecha de corte, separador decimal, delimitador, "Repartir ingresos automáticamente", país/moneda. Guardar manda todo el formulario a Node. Reglas y bug de fecha: [Control de Egresos](../control-egresos/README.md#fecha-de-cierre-fecha-de-corte) y [pagos](../pagos/README.md).

## Hallazgos abiertos de producción (2026-05 a 2026-09)

| Hallazgo | Severidad según fuente | Detalle |
|---|---|---|
| Panel del Administrador sin guard en front ni API | Crítico | Residente, empleado o vigilante abre `/condominio/panel-del-administrador/datos-generales` con el formulario habilitado; `GET /api/panel-administrador/v1/general` responde 200 con token de vigilante. Permite modificar nombre, dirección, zona horaria, configuración de pagos y API keys. Detectado 2026-05-20, extendido a empleados 2026-06-19. ACs `test.fixme` en `panel-administrador-seguridad-tests.spec.ts` |
| Módulos financieros por URL directa | Alto | Vigilante llega a `/control-gerencial/reportes/cuentas-por-cobrar`, `/estado-cuenta-nuevo` y `/financiero/estado-cuenta-masivo` (puede generar y **enviar** estados de cuenta de todas las viviendas). Sí redirigen `/comunicacion`, `/comunicacion/encuestas`, `/panel-financiero/ver-reporte?Clave=Morosos`, `/financiero/adeudo-antiguedad` |
| Credenciales de Syscom en la respuesta del config | Alto | Ver [hardware de accesos](../accesos/nexpass-syscom-hikvision.md) |

El patrón se repite: guards existen pero no se aplicaron de forma consistente. En tickets de pantallas de administración, probar entrar por URL con un rol sin permiso.
