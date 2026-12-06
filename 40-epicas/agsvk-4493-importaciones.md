---
id: epic-agsvk-4493-importaciones
title: AGSVK-4493 · Importaciones por CSV y helpers compartidos
category: epic
domain: control-egresos
projects: [backend-nest, web-angular]
tags: [importacion, csv, permisos, migracion]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: 5695 helper CSV + NivelPermisoService
  - type: memory
    reference: mem-qa-review/captura-pagos-4494-qa.md
    note: 5702, 5850, 5876, 5877
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-egresos-importacion, dom-pagos, epic-agsvk-4458-control-egresos, epic-agsvk-4494-captura-pagos]
---

# AGSVK-4493 · Importaciones

**Objetivo:** importar pagos, egresos y CxP por CSV con un lector y validaciones compartidas en Nest. Reglas: [importación CSV](../30-dominios/control-egresos/importacion-csv.md).

## Tickets y veredictos

| Ticket | Tema | PR | Veredicto y fecha |
|---|---|---|---|
| 5695 | Helper CSV + `NivelPermisoService` | nest #807 → #850 | ❌ 27/11 (413 de Multer en inglés) → ✅ 30/11/2026 |
| 5702 | Importar pagos Nest | nest #862 | ✅ 01/12/2026 (CA1 revisado en Excel por el líder de QA) |
| 5876 | Forma de pago 1–9 sin cero | nest #889 | ✅ 03/12/2026 |
| 5877 | Delimitador amarrado al separador decimal | — | Tarea sin asignar al 01/12/2026 (legacy igual) |
| 5850 | Plantilla CxP (solo catálogos) | nest #890 | Separado de 5702 el 01/12; ver [épica 4458](agsvk-4458-control-egresos.md) |

## Decisiones

- 01/12/2026: el alcance de importación se dividió en 5850 (catálogos de la plantilla CxP), 5876 (forma de pago) y 5877 (delimitador).
- Observaciones de saldos derivadas de pruebas de 5702 (`delete-aplicacion`) y 5876 (`delete-ingreso`): ver [pagos](../30-dominios/pagos/README.md#hallazgos-abiertos).
