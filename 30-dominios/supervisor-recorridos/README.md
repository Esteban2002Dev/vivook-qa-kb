---
id: dom-supervisor-recorridos
title: Recorridos del Supervisor
category: domain
domain: supervisor-recorridos
projects: [mobile, backend-nest, backend-node, web-angular]
tags: [recorridos, supervisor, fotos, app, tareas]
sources:
  - type: memory
    reference: mem-qa-review/recorridos-supervisor-qa.md
    note: AGSVK-5854 fotos negras en la app (03/12/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: change-view-state falla sin avisar (2026-09)
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-tickets-incidencias]
---

# Recorridos del Supervisor

Rondas programadas (definición de recorrido con actividades) que el personal completa en la app con foto y comentario; generan tickets. Se activan por condominio (`RecorridosActive=1`). En la app aparecen en menú → «Recorridos de supervisión» para el admin; en Angular en `/condominio/recorridos-supervisor` (usa los listados de personal de [tickets](../tickets-incidencias/README.md)). Todo `historical`.

## Endpoints y reglas observadas

| Acción | Endpoint | Notas |
|---|---|---|
| Crear recorrido | Nest `POST api-test…/api/--recorridos/create/tour` con frecuencia `every-day` | La ruta de Node con `unique` se cuelga y no crea nada |
| Completar actividad | Node `POST /--recorridos/complete/activity/:idDefRecorrido` (header `app-token`) | La app exige comentario además de foto; con 1 foto manda `foto` y con 2+ manda `fotos` |
| Leer recorrido | Nest `get/:id`, `get/activities` | **500 con 2 fotos o más, también en producción** (JSON.parse sobre una columna JSON que mysql2 ya entrega como arreglo) → AGSVK-5963 (Error, creado 03/12/2026) |

- Fix de fotos negras en Node #1989 (v1.9.6, ya en api-vvk) → 5854 ✅ funcional el 03/12/2026; iOS y visto bueno visual pendientes de una persona.
- Desfase UTC/local entre `createdAt` de Nest y `fechaFinalizacion` de Node: un recorrido terminado en menos de 6 h desde su creación se ve vacío («3 / 0»). Fuera de alcance de 5854, sin ticket según la fuente.
- `change-view-state` falla sin avisar al usuario (hallazgo de producción, 2026-09).

## Escenarios QA

- Actividad con 0, 1 y 2+ fotos; con y sin comentario.
- Recorrido completado poco después de crearse (desfase horario).
- Probar en Oaxaca (recorrido de QA existente, ver [datos de prueba](../../60-datos-qa/fixtures-publicables.md)); el emulador con la app de Play tiene PIN que solo conoce el líder de QA ([estrategia móvil](../../50-estrategias-prueba/mobile/README.md)).
