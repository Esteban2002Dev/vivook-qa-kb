---
id: dom-condominios-estatus
title: Estatus del condominio (CondoStatus) y acceso al login
category: domain
domain: condominios-estatus
projects: [backend-nest, crm, web-angular, mobile]
tags: [condominio, suscripcion, login, crm, estatus]
sources:
  - type: memory
    reference: mem-qa-review/condo-status-letras.md
    note: letras de CondoStatus y regla del login (18–26/11/2026)
  - type: memory
    reference: mem-qa-review/tickets-nest-seguridad-5262.md
    note: condominio suspendido en pruebas de tickets
documented_at: 2026-11-26
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [dom-residentes]
---

# Estatus del condominio y login

`condo.CondoStatus` define si el condominio está activo para sus usuarios. Se cambia desde "Editar Condominio" del CRM (crm.vivook.com, producción); el "Fin de prueba" de esa pantalla es `endsubscription`.

| Letra | Significado |
|---|---|
| S | Suscrito |
| P | Prueba (vencida si `endsubscription` ya pasó) |
| X | Suspendido por pago |
| C | Cancelado |
| D | Lost en el CRM (Status "Lost" con "Motivo de la pérdida") |
| PD / PT | Viejos, sin uso (6 condominios) |

## Regla vigente del login (Nest)

Decisión de producto del 26/11/2026 (reemplaza la del 19/11, que también incluía `D`) `‹documented · mem-qa-review/condo-status-letras.md · 2026-11-26›`:

- `D` **nunca aparece**, ni siendo el único condominio de la cuenta (eso da 401 y es correcto): los Lost "nunca estuvieron realmente activos". Se filtran en la consulta. Aunque un CA diga "cualquier otro estatus", `D` oculto no es ❌ (confirmado 18/11/2026 en AGSVK-5586).
- `C` se oculta **solo si la cuenta tiene otro condominio visible**.
- Si todos los condominios de la cuenta están bloqueados (C/X, usuario inactivo o vivienda inactiva), con credenciales correctas debe salir el **modal del estatus**, nunca "Usuario / Contraseña incorrecta.".

## Escenarios QA

- Caso "único condominio" con una cuenta que solo tenga Oaxaca 234363.
- Cambiar el estatus solo del condominio autorizado (Oaxaca city) en el CRM y regresarlo a `S` al terminar; `D` exige "Motivo de la pérdida". Hay un segundo condominio de QA en estatus P para cambios P↔S ([entornos autorizados](../../60-datos-qa/entornos-autorizados.md)).
- Condominio suspendido (X) para ver qué pasa con tickets, pagos o accesos: guardar el formulario del CRM antes y compararlo al regresar a S.
- Usuario inactivo (`UserEstatus = I`) y vivienda inactiva: ver [residentes](../residentes/README.md); desactivar un empleado no tiene reversa por API.

## Riesgos

El CRM no tiene ambiente de test: cualquier cambio de estatus afecta producción ([ambientes](../../10-plataforma/ambientes.md)).
