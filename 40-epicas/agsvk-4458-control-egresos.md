---
id: epic-agsvk-4458-control-egresos
title: AGSVK-4458 · PHP/Nest/Angular Control de Egresos (incluye CxP)
category: epic
domain: control-egresos
projects: [backend-nest, web-angular, legacy-php-mithril]
tags: [egresos, cxp, migracion, nest, angular]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: veredictos por ticket hasta el 03/12/2026
  - type: qa-review
    reference: qa-review-text/conocimiento-control-egresos-nest.md
    note: tabla de tickets y recetas (09–27/11/2026)
  - type: qa-review
    reference: qa-review-text/tecnico-AGSVK-5489-vs-legacy-20261112.md
    note: revisión técnica de 5489
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-egresos, dom-cuentas-por-pagar, dom-control-egresos-impresos, dom-control-egresos-importacion, epic-agsvk-4493-importaciones]
---

# AGSVK-4458 · Control de Egresos (PHP → Nest/Angular)

**Objetivo:** migrar Control de Egresos y Cuentas por pagar del PHP legacy (`vivook-php/Accounting`) a Nest (`src/reportes/control-egresos`, `control-cxp`) y Angular (`/condominio/control-egresos`, `/condominio/control-cxp`), replicando el comportamiento legacy y corrigiendo solo seguridad y bugs ([regresión y legacy](../00-reglas-qa/regresion-y-legacy.md)). Reglas funcionales: [Control de Egresos](../30-dominios/control-egresos/README.md), [CxP](../30-dominios/cuentas-por-pagar/README.md), [impresos](../30-dominios/control-egresos/impresos-y-exportables.md), [importación](../30-dominios/control-egresos/importacion-csv.md).

Rol de desarrollo: un dev de Nest/Angular asignado a la épica; producto define reglas de borrado masivo.

## Tickets y veredictos (según la fuente)

| Ticket | Tema | PR / versión | Veredicto y fecha |
|---|---|---|---|
| 5481 | Listado, filtros, totales, catálogos | — | Revisado (plan en QA REVIEW) |
| 5482 | Alta y edición, proveedor al vuelo | nest #638, v0.156.2 | Revisado 09/11/2026 |
| 5483 | Marcar, confirmar, borrar (individual y masivo) | nest #640 v0.157.0; #647 v0.157.1 | ❌ 09/11 (500 al borrar con adjunto) → ✅ re-test 10/11/2026 |
| 5484 | Adjuntos | — | ✅ |
| 5485 | Excel de egresos | — | ✅ 12/11/2026 |
| 5486 | Impresos (cheque/póliza) | nest #698 v0.187.0 | ❌ 12/11 por CA2 → ✅ 13/11/2026 |
| 5487 | Importación CSV (todo o nada) | nest #722 v0.194.1 | ❌ CA1 17/11 → ✅ 18/11/2026 |
| 5488 | Angular listado y acciones masivas | front 569a4dc | ✅ 12/11/2026 |
| 5489 | Angular formulario alta/edición | front 569a4dc / efcefd9 | ❌ 12/11 (UI + técnico T1–T4); 18/11: país ✅, orden ❌ |
| 5490 | Angular imprimir cheque / liga CxP | — | ❌ 12/11/2026 |
| 5491 | Angular póliza/cheques y Excel | — | ❌ 12/11/2026 |
| 5492 | Importar (Angular + Nest #711) | nest #711 | ✅ técnico 17/11/2026 con observaciones |
| 5494 | CxP listado | — | ✅ 10/11/2026 |
| 5495 | CxP alta/edición/borrado | — | ✅ 10/11/2026 |
| 5496 | CxP aprobar y marcas XP | — | ✅ 11/11/2026 |
| 5497 | CxP pago y "Agregar y crear egreso" | — | ✅ 11/11/2026 |
| 5499 | Excel CxP | nest #737 | ✅ 19/11/2026 |
| 5500 | Póliza/cheques CxP | nest #729 | ✅ 19/11/2026 |
| 5501 | Importar CxP | nest #743 v0.234.0; #800 | ❌ 24/11 (cp1252 en api-test) → ✅ 26/11/2026 |
| 5502 | Cron CxP recurrentes | — | ✅ 13/11/2026 (pendiente log PM2 y CA4 en el corte) |
| 5503 | Angular listado CxP | front #1465 | ✅ técnico 26/11/2026 con observaciones |
| 5504 | Angular formulario CxP | front b758246 | ❌ 27/11/2026 por CA2 |
| 5615 | Bitácora con identificador | — | ✅ 18/11/2026 |
| 5627 | Formas de pago por país (back) | nest #825 | ✅ 27/11/2026 |
| 5661 | Filtro de estatus (back) | nest #819 | ✅ 27/11/2026 |
| 5662 | Filtro "Sin confirmar" (front) | front #1463 | ⏸ 23/11/2026 bloqueado por 5661 (desbloqueado el 27/11; re-test pendiente según la fuente) |
| 5674 | Proveedores + forma de pago del país | nest #724 v0.198.0 | ✅ 18/11/2026 con observaciones |
| 5694 | `totalMarcados` + `Content-Disposition` | nest #735 | ✅ 19/11/2026 |
| 5766 | Cheques/póliza desmarcan lo impreso | nest #746 | ✅ 20/11/2026 |
| 5767 | Front refresca marcas tras imprimir | front #1464 | ✅ 23/11/2026 |
| 5771 | Tope de Excel 50k → 10k | nest #744 | ✅ 24/11/2026 |
| 5850 | Plantilla CxP solo encabezado | nest #890 | ✅ back / ❌ CA4 front 03/12/2026 |
| 5853 | `pagos[]` en detalle de CxP | nest #888 | ✅ 03/12/2026 |

Ticket descartado: 5676 (bug duplicado de 5487).

## Decisiones

- Mismas reglas de borrado en individual y masivo (producto).
- Marcas vigentes ayer y hoy en Nest (legacy solo hoy): diferencia aceptada.
- Nest valida también la fecha guardada contra el cierre (más estricto que el PHP, a propósito).
- "Confirmar/Borrar marcados" siempre visibles para nivel 3: aceptado por el líder de QA (23/11/2026).
- 105 egresos `QA AGSVK-5694 001…105` en dic 2026 de 229212 se dejaron creados a pedido del líder de QA (19/11/2026): no borrarlos sin que lo pida.

## Brechas abiertas

- Front 5489/5490/5491/5504/5850 con ❌ al cierre de la fuente; 5662 por re-probar.
- Filtro global de Nest descarta `campo` en los 400 (afecta formularios Angular).
- Contabilidad Oorden no contemplada (T4 de 5489).
- DELETE de CxP no valida fecha de cierre.
- PR #1406 (Angular) duplicaba el Excel y no compilaba al mezclar (12/11/2026).
