---
id: dom-tickets-incidencias
title: Tickets (tareas) al administrador y personal asignable
category: domain
domain: tickets-incidencias
projects: [backend-nest, backend-node, web-angular, legacy-php-mithril, mobile]
tags: [tickets, tareas, roles, seguridad, posthog, personal, kanban]
sources:
  - type: memory
    reference: mem-qa-review/tickets-nest-seguridad-5262.md
    note: AGSVK-5262 acotar tickets al condominio/rol (27/11/2026)
  - type: memory
    reference: mem-qa-review/personal-tareas-5833.md
    note: AGSVK-5833 listados de personal (04/12/2026)
  - type: qa-review
    reference: qa-review-text/AGSVK-5234-comentario-tickets.md
    note: eventos de PostHog de tickets (27/10/2026)
  - type: pdf
    reference: qa-review-pdf/Tickets al admin Feedback.pdf
    note: feedback UI/UX de la pantalla de tickets (06/10/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: Kanban y apartados sin endpoint (2026-09)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-supervisor-recorridos, dom-residentes, dom-panel-de-control]
---

# Tickets al administrador (módulo `--tareas`)

Residentes y administradores crean tickets (incidencias, solicitudes) que el administrador clasifica, asigna a personal y cierra. Implementaciones: Node legacy (`TareasRouter.js` en `api-vvk`), Nest (`api-test…/api/--tareas/`), Angular (`/condominio/control-gerencial/administrador-y-personal/listado-tickets` según capturas de octubre) y Mithril. Todo `historical`.

## Entidades y estados

- Ticket: título, descripción, clasificación, prioridad, fecha de inicio y requerida, responsable, comentarios, notas internas, adjuntos, calificación.
- Estados vistos: P (pendiente), D (asignado/en proceso; la 1.ª asignación pone D + `StartDate`), R, E (finalizado), cerrado al calificar.
- Responsable: empleado del condominio. **Asignar (`config-employed`) no se deshace**: el responsable no se puede quitar. Regresar el estatus con `PUT v2/admin/update/status/:id {status:'P'}`.
- Familia de configuración en Nest: `config-employed`, `config-category`, `config-priority`, `config-status`, `config-end-date`.

## Reglas de seguridad (5262, PR vivook-nest-api#804, ✅ 27/11/2026)

- Tickets acotados al condominio y al rol; el rol se lee de la base, no del token.
- `v2/admin/tasks` **se salta el primer elemento de `Condos`** (el front manda "Todos" primero): mandar `[{CondoId:'all'}, …]`.
- El selector `v2/admin/get/condos` exige `UserType='A'` y admin: un empleado lo ve vacío.
- Caso admin en un condominio y empleado en otro (A10) ✅.
- Escrituras de residente sobre tickets ajenos (editar/borrar/calificar) se probaron con la sesión real del residente y se verificaron con admin.
- Crear un ticket como residente **notifica a los admins** (pueden ser externos): ver [entornos autorizados](../../60-datos-qa/entornos-autorizados.md).
- Crear clasificación para un ticket de otro condominio responde 403 "No autorizado para acceder a este condominio" (`/--tareas/agrega-clasificacion`, captura del 06/10/2026).

## Personal asignable (5833, PR nest #892, ✅ 04/12/2026)

- `--tareas/v2/users/get/{employed,admins,onlyEmployed}` en Nest toma el condominio de la sesión.
- Consumidores: en Angular solo Recorridos del Supervisor (`/condominio/recorridos-supervisor`). Asignar responsable en Angular usa `--tareas/form-options-admin` (multicondominio). Mithril los llama en Node, a veces con el CondoId del ticket. La app usa Node `/v1/performQuery/sel/employed`.
- Node `TareasRouter.js:1607-1637` sigue con `req.body.CondoId` → observación Alta, ticket aparte pendiente.
- `/condominio/administrador-y-personal/listado-tickets` (sin `control-gerencial`) no existe y cierra la sesión.

## Eventos de analítica (5234, versión 16.45.0, 27/10/2026)

Catálogo de eventos de PostHog de tickets probado en el navegador (PostHog de test respondía 503):

| Evento | Observado |
|---|---|
| Propiedades comunes | Llegan `user_id`, `condo_id`, `user_role`, `is_test_condo`; **no llega `app`**; `plan` vacío en condominio de prueba |
| Privacidad | No viajan título, descripción, comentario, nota, calificación ni nombre de adjunto ✅ |
| `task_created` | Sale después de la respuesta de `new-task`; `source=comunidad|panel_admin`, `owner_profile`, `priority`; **falta `attachments_count`** |
| `task_status_changed` | Uno por movimiento del Kanban con `from_status`, `to_status`, `via=kanban`; finalizar `via=finalizar`, `to_status=E`. **Cerrar calificando no lo envía** |
| `task_commented` | `is_internal_note` sin texto; **no llega `author_role`** |
| `task_rated` | `rating` correcto (admin y residente) |
| Kanban con API fallando | La tarjeta regresa, aviso, sin evento ✅ |

Preguntas abiertas de esa revisión: no hay `task_id` en ningún evento (no se mide tiempo de creado a cerrado), no existe evento de "asignado", `owner_profile` (`admin`/`residente`) vs `user_role` (`admin`/`resident`), mismo `distinct_id` para admin y residente de la misma cuenta. Método de captura: [estrategia web](../../50-estrategias-prueba/playwright-web/README.md).

## UI/UX (feedback del 06/10/2026)

Botón de expandir tabla fuera de la pantalla; en el modal de nuevo ticket el encabezado tapa el primer campo; botón de limpiar desalineado con su campo; barra de exportables poco usable en responsive (se propuso título, exportables y "Nuevo ticket" en filas completas); sticky que resta espacio en móvil; mucho espacio en blanco a los lados en escritorio respecto al legacy. `historical`, puede estar corregido.

## Hallazgos abiertos

| Hallazgo | Estado | Fecha |
|---|---|---|
| Las tarjetas del Kanban de admin no abren nada (sin red ni error); no hay ruta para anular o borrar desde esa vista; sospecha de `(click)` vs `cdkDrag` | Producción, sin ticket | 2026-09 |
| Contrato de `GET /api/--tareas/v2/users/task/:id` expone notas, log, imágenes y archivos, pero no hay endpoints documentados para escribirlos ni para asignar supervisor | Gap de documentación | 2026-09 |
| Node de personal sigue usando `CondoId` del body | Observación Alta | 04/12/2026 |
| Eventos 5234: faltan `attachments_count`, `author_role`, `app`; cierre por calificación sin evento | Reportado | 27/10/2026 |
