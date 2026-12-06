---
id: epic-agsvk-5657-nexpass
title: AGSVK-5657 · Nexpass grupos de puertas y permisos por subsección
category: epic
domain: accesos
projects: [backend-nest, web-angular]
tags: [nexpass, hikvision, syscom, subsecciones, puertas]
sources:
  - type: memory
    reference: mem-qa-review/nexpass-epica-5657-qa.md
    note: análisis y veredictos 23–27/11/2026
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-accesos-nexpass, dom-accesos]
---

# AGSVK-5657 · Nexpass

**Objetivo:** dividir secciones en subsecciones, agrupar puertas y dar permisos por subsección, para que un pase abra solo sus puertas (DoD verificada en el dispositivo). Reglas: [hardware de accesos](../30-dominios/accesos/nexpass-syscom-hikvision.md). Roles: producto como reporter, un dev de Nest/Angular.

Un solo PR por capa cubre 5722–5726: vivook-nest-api #757 (testing/backend, v0.219.0) y vivook-angular #1457 (testing/frontend), ambos mergeados el 23/11/2026.

## Tickets y veredictos

| Ticket | Clave | Tema | Veredicto y fecha |
|---|---|---|---|
| 5722 | NXP-1 | Back subsección de vivienda | ❌ 23/11 (CA5, CA6, vivienda huérfana) → ✅ 24/11/2026 con alcance reducido a pedido del líder de QA (endpoints funcionando y sin datos fuera de condominio/sección/vivienda); CA5/CA6 pendientes no bloqueantes |
| 5723 | NXP-2 | Front selector/catálogo | ❌ 23/11/2026 (CA2 sin selector en Editar vivienda, CA4 conserva subsección de otra sección, CA6, CA7, CA8) |
| 5724 | NXP-3 | Back grupos de puertas | ✅ 23/11/2026 con observaciones |
| 5725 | NXP-4 | Back permisos | ✅ 23/11/2026 con 1 observación (ticket sin CA: se usó la historia) |
| 5726 | NXP-5 | Front Puertas/Grupos/Permisos | ❌ 23/11/2026 |
| 5727 | NXP-6 | Back pases por vivienda (nest #810) | ❌ 27/11/2026 por código + jest (solo visitantes; QR sin cambio; 400 en vez de todas las puertas) |
| 5728 | NXP-8 | Tipos de dispositivo | Backlog al 23/11 |

## Decisiones y preguntas

- Chapultepec 11597 es el condominio Nexpass de referencia (todo activado y configurado, según el líder de QA el 23/11); su configuración no es de QA.
- Pregunta abierta para producto: al eliminar un grupo, ¿las puertas quedan sin grupo con sus permisos (implementado) o se borran (CA)?
- Brechas detectadas por código en 5722: sin nombre de subsección configurable por sección; borrado bloquea por reglas y no por viviendas; CHANGELOG cruza 5722/5724.
- Al 27/11 los dispositivos Hikvision no estaban activos en test; el dev creía que 5727 salía del sprint.
