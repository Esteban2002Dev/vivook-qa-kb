---
id: epic-agsvk-4491-pagos-masivos
title: AGSVK-4491 · Pagos masivos (plantillas ingresosdif)
category: epic
domain: pagos
projects: [backend-nest, web-angular]
tags: [pagos-masivos, plantillas, migracion]
sources:
  - type: memory
    reference: mem-qa-review/pagos-masivos-4491-qa.md
    note: tickets 5696 y 5701 (24–27/11/2026)
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-pagos]
---

# AGSVK-4491 · Pagos masivos

**Objetivo:** plantillas de captura masiva de pagos por vivienda (póliza `yyyyMMddHHmmss`) en Nest y Angular, con generación de los ingresos y reparto automático. Reglas y endpoints: [pagos](../30-dominios/pagos/README.md).

## Tickets y veredictos

| Ticket | Tema | PR | Veredicto y fecha |
|---|---|---|---|
| 5696 | Plantillas Nest (CRUD, reutilizar, adeudos por vivienda) | nest #785 v0.236.0 | ✅ 24/11/2026 |
| 5701 | Generar plantilla | nest #818 | ✅ 27/11/2026 |
| 5707 | Front Angular | — | Siguiente (sin resultado en la fuente) |

## Decisiones y brechas

- Generar aplica solo con "Repartir ingresos automáticamente" = Sí.
- Las plantillas generadas no se borran: quedaron dos de QA del 27/11/2026 en Oaxaca, además de una ajena previa que no se toca ([datos de prueba](../60-datos-qa/fixtures-publicables.md)).
- `totalAdeudo` no suma penalidades R: observación para 5707.
- Sin usuario no-admin con permiso Ingresos 1/2 en Oaxaca: los 403 se validaron por unit test.
