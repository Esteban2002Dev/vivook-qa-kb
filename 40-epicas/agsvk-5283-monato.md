---
id: epic-agsvk-5283-monato
title: AGSVK-5283 · Monato como segundo riel SPEI
category: epic
domain: pagos
projects: [monato, backend-nest, crm, web-angular, legacy-php-mithril]
tags: [monato, spei, stp, clabe, retransferencias, cep]
sources:
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: tickets MON-1…MON-15 y relacionados (10/11–04/12/2026)
  - type: qa-review
    reference: qa-review-text/AGSVK-5565-salida-local.txt
    note: corrida local de MON-10b (24/11/2026)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-pagos-spei-stp-monato, dom-pagos, dom-control-ingresos]
---

# AGSVK-5283 · Monato como segundo riel SPEI

**Objetivo:** agregar Monato (Fincore) junto a STP para recibir pagos SPEI por CLABE de vivienda, retransferirlos a la cuenta destino del condominio, cobrar el servicio mensual, alertar a operación y mostrar CEP y cuentas en Vivook y el CRM. Reglas y estados: [rieles SPEI](../30-dominios/pagos/spei-stp-monato.md). Proyecto: [Monato](../20-proyectos/monato/README.md).

Restricción permanente: nada destructivo en Monato (no dar de baja ni borrar). Sin UI propia: se prueba por API en api-test y en local con base desechable, Fincore simulado y Mailgun falso; el CRM no tiene ambiente de test y se revisa por código.

## Tickets y veredictos (según la fuente)

| Ticket | Clave | Tema | Veredicto y fecha |
|---|---|---|---|
| 5570 | MON-3 | Rutas de admin con token de servicio del CRM (nest #663, crm #41) | ✅ 10/11/2026 con observaciones (guard acepta tokens sin `exp`; 409/400 no quedan en bitácora) |
| 5571 | MON-4 | Cuenta destino | ✅ 11/11/2026 (ruta de crm-nest no exige rol) |
| 5563 | MON-7 | Saldo | ✅ 11/11/2026 (corrida sin registro cuando no se saben las cuentas; doble descuento de lo pendiente de BU) |
| 5562 | MON-6b | `Pago Monato:` en estado de cuenta, Bancos y Mithril | Parte aprobada 11/11/2026; cobro mensual pendiente |
| 5572 | MON-8 | Generador de CLABEs | ✅ 12/11/2026 |
| 5564 | MON-9 | Recepción MONEY_IN | ✅ 13/11/2026 (local) |
| 5604 | MON-6c | Reporte mensual del cobro | ✅ 17/11/2026 (local) |
| 5566 | MON-11 | — (probado en local con Monato activo simulado) | ✅ 19/11/2026 |
| 5688 | MON-11b | Errores con campos extra hacia el CRM | ❌ 19/11 → ✅ 20/11/2026 (lista en `errores`) |
| 5718 | — | Botón del CEP en traspasos | ✅ 20/11/2026 |
| 5719 | — | Unificar lecturas de CLABEs | ✅ 23/11/2026 |
| 5794 | — | Activación usa `sqlClabeVisible` (nest #765/#764) | ✅ 24/11/2026 |
| 5681 | MON-8b | Cuenta "Monato" al ligar BU (nest #775/#774) | ✅ 24/11/2026 (cuentas `Ba-PayPal` visibles en Historial = observación) |
| 5683 | MON-15 | Filtro de condominios por ambiente (#767/#766, #787) | ❌ 24/11 → ✅ 25/11/2026 (observación media: crons de alertas y reproceso sin filtro) |
| 5565 | MON-10b | Estados de retransferencia y recuperación (#769/#768) | ✅ 24/11/2026 con observaciones |
| 5573 | MON-10 | Envío de retransferencias (#787/#786) | ✅ 25/11/2026 con observaciones (500 `10-E5000` = incierto) |
| 5716 | — | CEP del envío Monato (nest #795/#794, Angular #1477/#1476) | ✅ 25/11/2026 (pendiente ver el PDF con el primer envío liquidado del piloto) |
| 5717 | — | Filtro Monato en Control de ingresos (Angular #1475, Mithril #1190) | ✅ 25/11/2026 con observaciones |
| 5844 | MON-13c | Alerta de vencimiento del certificado HTTPS (nest #827) | ✅ 27/11/2026 (pendiente casos 1–4 en el servidor) |
| 5843 | MON-9b | Confirmar MONEY_IN con Fincore (#833/#834, #847, #859) | ❌ 30/11 (correo de alerta) → ❌ 01/12 (correo "resuelta") → ✅ 01/12/2026 |
| 5856 | — | MONEY_IN sin `sub_category` → SPEI_CREDIT (#856/#857) | ✅ 01/12/2026 con observaciones |
| 5862 | — | CEP solo de la propia vivienda (#863/#864) | ✅ 01/12/2026 |
| 5857 | — | Cuenta destino completa (nest #861/#860, Angular #1508/#1507, crm-nest #58, crm-angular #55) | ✅ con 3 observaciones, revisión visual 02/12/2026 |
| 5858 | — | CLABEs de Monato en el directorio Angular (#1526/#1527) | ✅ 04/12/2026 tras revisión visual |
| 5859 | — | Sin CLABEs para virtuales + cobro por fecha de activación (nest #896/#897, crm-nest #59) | ✅ 04/12/2026 con 2 observaciones bajas |
| 5860 | MON-12 interno | Plantilla interna de correos, quitar `enviar_recibo_admins` (#899/#898) | ✅ por funcionalidad 04/12/2026; revisión humana pendiente |
| 5861 | — | Sección en la descripción de la retransferencia (nest #895/#894) | ✅ 04/12/2026 con 2 observaciones bajas (criterio cambiado por comentario del reporter = acuerdo) |

## Decisiones

- El alta de Oaxaca 234363 en `monato_condominios` (INSERT manual) no se hizo: el líder de QA prefirió no hacerla sin forma visual.
- MON-6b se probó en local por acuerdo (Mithril no tiene ambiente de testing).
- Revisar siempre el correo de alerta **resuelta**, no solo la abierta (lección de 5843).

## Brechas abiertas

- Crons `monato-alertas-correo` y de reproceso de webhooks no filtran por condominio.
- Cobro mensual de MON-6b pendiente.
- Pendientes de servidor/staging: MON-13c casos 1–4, repetición de MON-12, PDF de CEP del piloto, cancelación de 2 CLABEs "Empleados" de Maqcondo (5859).
- Switch de copia de recibos STP en Angular escribe un campo que nadie lee (hallazgo de 5860).
- A Maqcondo y Konoha solo les falta la cuenta destino para activarse (409 del 01/12/2026).
