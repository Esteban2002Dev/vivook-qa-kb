---
id: epic-agsvk-4494-captura-pagos
title: AGSVK-4494 · Captura de pagos de terceros y anticipados (Nest/Angular)
category: epic
domain: pagos
projects: [backend-nest, web-angular, legacy-php-mithril]
tags: [pagos, anticipados, terceros, migracion]
sources:
  - type: memory
    reference: mem-qa-review/captura-pagos-4494-qa.md
    note: tickets 5697, 5698, 5709 (23/11–04/12/2026)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-pagos, dom-control-ingresos, epic-agsvk-4493-importaciones]
---

# AGSVK-4494 · Captura de pagos (terceros y anticipados)

**Objetivo:** migrar la captura de pagos anticipados (`IngresosAdelanto.php`) y de terceros (`Ingresos.php`) a Nest (`/--captura-pagos/anticipados|terceros`) y Angular (Control de Ingresos con `?capturar=terceros|anticipados`). Reglas: [pagos](../30-dominios/pagos/README.md) y [Control de Ingresos](../30-dominios/control-ingresos/README.md).

## Tickets y veredictos

| Ticket | Tema | PR | Veredicto y fecha |
|---|---|---|---|
| 5698 | Anticipados Nest | nest #753 v0.213.0 | ✅ 23/11/2026 |
| 5697 | Terceros Nest (incluye convertir a sin identificar) | nest #826 | ✅ 27/11/2026 |
| 5709 | Front Angular de captura | front #1531 (bf0cf45) → #1535 (bb2d2c1) | ❌ 04/12 (R1 X del buscador guarda default, R2 anticipado no regresa al panel, R3 texto «No hay resultados») → ✅ técnico 04/12 y ✅ final tras revisión visual del líder de QA el 04/12/2026 |

Tickets relacionados de la [épica 4493](agsvk-4493-importaciones.md): 5702 (importar pagos) y 5876 (forma de pago 1–9).

## Decisiones y hallazgos

- Paridad de navegación: legacy `IngresosAdelanto.php` regresa al Panel del administrador; terceros regresa a `Ingresos.php` (base del R2 de 5709).
- Editar un `ADE` abre el modal viejo «Modificar pago» (observación).
- Observaciones de saldos (O2 `delete-ingreso` recalcula todo el condominio; O3 `delete-aplicacion` deja `MontoAplicado` negativo): ticket aparte pendiente según la fuente.
- Ningún condominio de QA tiene más de 50 clasificaciones presupuestales (máx. 29): el caso de lista larga se simuló.
