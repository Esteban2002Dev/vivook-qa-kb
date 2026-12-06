---
id: epic-agsvk-5628-aria-accesos
title: AGSVK-5628 · Autorización de visitas por app y WhatsApp (Aria accesos)
category: epic
domain: accesos
projects: [mobile, backend-nest, aria]
tags: [accesos, whatsapp, aria, autorizacion, piloto]
sources:
  - type: memory
    reference: mem-qa-review/aria-accesos-5628-qa.md
    note: estado de la cadena al 30/11–04/12/2026
  - type: qa-review
    reference: qa-review-text/K3-AGSVK-5638-borrador.md
    note: guion del escenario de dos números de K3 (04/12/2026)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-accesos, dom-asistente-aria]
---

# AGSVK-5628 · Aria accesos

**Objetivo:** que la solicitud de autorización de una visita viaje del vigilante (app) al residente por app, chat y WhatsApp (canal de Aria), y que la respuesta regrese al vigilante. Reglas: [accesos](../30-dominios/accesos/README.md).

Orden de la cadena: B3 5634 (ChatService de Nest) → B2b 5692 (#808) → B1 5631 (pase en Nest) → B2a 5633 (Solicitar autorización) → B4 5670 (APK) → P1 5642 (prueba piloto). Rama que trae todo: `AGSVK-5670-entrada-vigilante` (las APK del dev suelen ser anteriores al último commit: comparar hora de subida contra commit).

## Tickets y veredictos

| Ticket | Clave | Veredicto y fecha |
|---|---|---|
| 5634 | B3 | ✅ (push y chat vistos en Android; falta iOS). Fotos desde Nest fuera de alcance por acuerdo del 26/11/2026 |
| 5631 | B1 | ❌ 30/11 (validación en inglés); 01/12 se aceptó la propuesta del dev (catch muestra `message`; `VALIDATION_ERROR` como mejora aparte); re-test 02/12 con APK 5.5.7: CA1, CA3 (por código), CA4, CA7 ✅; queda ⏸ NexPass, se cierra con P1 |
| 5633 | B2a | ✅ 01/12/2026 (CA7 corregido en `860dbde`); pendiente revisión humana con teléfono real, fotos y NexPass; obs.: sin indicador de carga |
| 5671 | K6 | ✅ 02/12/2026 en lo verificable; CA5 (aviso real) por evidencia del dev, se cierra con P1 |
| 5849 | K11 | ✅ 02/12/2026 (módulo «Avisos de visita», probado en producción en el panel del staff) |
| 5638 | K3 | ✅ escenario 5 con dos números en vivo, 04/12/2026 |
| 5639 | — | Se cierra con P1 según la fuente |
| 5642 | P1 | 03/12/2026: ❌ escenario 9 (Sí y No en el mismo aviso) y 14 (sin aviso al residente al autorizar); resto ✅; parte 3: «es la ambulancia» N/A con observación alta |

## Decisiones

- Acuerdo del 27/11: error técnico en la app = mensaje genérico.
- Acuerdo del 26/11: fotos desde Nest fuera de alcance de 5634.
- Escribirle a Aria desde el WhatsApp del líder de QA requiere su pedido explícito.
- Pruebas de avisos solo con números del equipo QA; comprobantes y emergencias abren casos a la administración (pedir OK).

## Brechas abiertas

- Escenarios 9 y 14 de P1.
- iOS y revisión humana de 5634/5633.
- El chat del guardia no dice qué visitante cuando hay varias visitas seguidas.
- Al cierre de la fuente quedaron 2 comprobantes de prueba y 2 casos urgentes por rechazar/cerrar en el condominio piloto.
