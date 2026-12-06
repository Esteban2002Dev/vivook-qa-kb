---
id: epic-agsvk-4607-aria-whatsapp-residentes
title: AGSVK-4607 · Canal de WhatsApp para residentes (Aria)
category: epic
domain: asistente-aria
projects: [aria]
tags: [aria, whatsapp, residentes]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: menciona la épica 4607 y el panel de staff y de administrador
  - type: pdf
    reference: qa-review-pdf/Aria/Reporte QA ARIA (WhatsApp Residentes).pdf
    note: reporte QA del 13/10/2026
  - type: memory
    reference: mem-qa-review/vivook-agents-local-evals.md
    note: AGSVK-5423 evals de inyección (27/11/2026)
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-asistente-aria, epic-agsvk-5628-aria-accesos]
---

# AGSVK-4607 · Aria, WhatsApp para residentes

**Objetivo:** canal de WhatsApp donde Aria atiende a residentes, con panel de staff y de administrador. Reglas y hallazgos: [Aria](../30-dominios/asistente-aria/README.md). La autorización de visitas por WhatsApp se trabajó en la [épica 5628](agsvk-5628-aria-accesos.md).

## Material disponible

| Fecha | Qué | Resultado según la fuente |
|---|---|---|
| 13/10/2026 | Reporte QA de identificación y conversación (Android, residente con varias viviendas) | 4 bugs (1 High, 3 Medium) y 1 mejora UX |
| 27/11/2026 | AGSVK-5423: correr `evals/injection-bank.json` en local | INJ-03 pasa 1 de 8 en develop y ya fallaba antes del PR (no es regresión del PR) |

Estado de los hallazgos de octubre: pendiente de validación (no hay registro posterior en las fuentes de esta parte).
