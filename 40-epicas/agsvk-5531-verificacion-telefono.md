---
id: epic-agsvk-5531-verificacion-telefono
title: AGSVK-5531 · Verificación del teléfono por WhatsApp (OTP) en formularios de prospectos
category: epic
domain: prospectos-registro
projects: [marketing-seo, web-angular, crm]
tags: [otp, whatsapp, prospectos, recaptcha]
sources:
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
    note: estado al 02/12/2026
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-prospectos-registro]
---

# AGSVK-5531 · Verificación del teléfono por WhatsApp

**Objetivo:** verificar con un código por WhatsApp el teléfono de quien llena Agendar demo, Prueba gratis o el registro de la webapp. Reglas y límites: [prospectos y registro](../30-dominios/prospectos-registro/README.md).

| Ticket | Clave | Veredicto según la fuente |
|---|---|---|
| 5609 | OTP-2 | Revisado (sin veredicto en la fuente) |
| 5611 | OTP-4 | Revisado (sin veredicto en la fuente) |
| 5802 | — | Revisado (sin veredicto en la fuente) |
| 5612 | OTP-5 | ✅ 02/12/2026 |

## Decisiones y riesgos

- Encendida en producción desde el 25/11/2026; ya no existe copia de QA, así que todo QA genera leads/cuentas reales que deben registrarse para excluirlos de la analítica de la [épica 5154](agsvk-5154-marketing-northstar.md).
- El límite por IP cuenta también los intentos rechazados: planear pocas corridas.
