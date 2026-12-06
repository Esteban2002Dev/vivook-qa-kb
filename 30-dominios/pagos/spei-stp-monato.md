---
id: dom-pagos-spei-stp-monato
title: Rieles SPEI (STP y Monato), CLABEs, retransferencias y CEP
category: domain
domain: pagos
projects: [backend-nest, monato, crm, web-angular, legacy-php-mithril]
tags: [monato, stp, spei, clabe, retransferencias, cep, alertas, webhooks]
sources:
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: tickets MON-1…MON-15 y relacionados hasta el 04/12/2026
  - type: qa-review
    reference: qa-review-text/AGSVK-5565-salida-local.txt
    note: salida del arnés local de MON-10b (estados de retransferencia y alertas), 24/11/2026
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-pagos, dom-control-ingresos, epic-agsvk-5283-monato]
---

# Rieles SPEI: STP y Monato

Los residentes pagan por SPEI a una CLABE por vivienda. STP es el riel original; Monato se agrega como segundo riel ([épica 5283](../../40-epicas/agsvk-5283-monato.md)). El servicio `nest-monato` (dentro de `vivook-nest-api`) habla con Fincore (API de Monato); el CRM (`crm-nest`/`crm-angular`) da de alta condominios. Proyecto: [Monato](../../20-proyectos/monato/README.md). Todo `historical`.

**Regla dura:** en Monato no se hace nada destructivo (no dar de baja ni borrar CLABEs, cuentas ni condominios); avisar si algo es delicado ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).

## Entidades (base `admin_vivook`)

| Tabla / concepto | Qué guarda |
|---|---|
| `monato_condominios` | Condominios dados de alta en Monato (al 24/11/2026: 1138, 10567, 230491, todos `en_alta`); el alta en Oaxaca 234363 es manual y no se hizo |
| `monato_clabes` (+ `monato_clabes_bitacora`) | CLABEs por vivienda (estados: activa, cancelada, bloqueada, suspendida) |
| `monato_instrumentos` | Cuenta destino del condominio |
| `monato_pagos_recibidos` | MONEY_IN recibidos (`chk_monato_pagos_devuelto` no deja `devuelto`+`registrado`) |
| Retransferencias | Envío del dinero recibido a la cuenta destino del condominio |
| `monato_alertas` | Alertas abiertas/resueltas que se mandan por correo a operación |
| Cuenta "Monato" | Cuenta de caja/banco del condominio en Vivook (Maqcondo y Konoha la tienen desde MON-8b) |
| `stp_condominios`, `StripeConfig` | Configuración STP; la copia de recibos a admins real se lee de `StripeConfig.sendReciptAdmins` (el switch de la pantalla STP guarda `stp_condominios.sendReceiptAdmins`, que nadie lee: hallazgo 5860) |

## Reglas y comportamiento

- **Activación** del condominio exige la cuenta destino (MON-4); sin ella `PUT /api/admin/monato/condominios/{id}/estado` responde 409 sin escribir. No llamarlo sin querer activar.
- **Rutas de admin** `api-test…/api/admin/monato/...` se autentican con un token de servicio del CRM (HS256 de vida corta firmado con un secreto que da el dev; no se versiona). Observaciones: el guard aceptaba tokens sin `exp` (MON-3) y la ruta de crm-nest no exige rol (MON-4). No hay GET en las rutas CRM de Monato.
- **Filtro global de excepciones** de `vivook-nest-api` solo deja pasar `message`/`code`/`errores`: campos extra de una HttpException no llegan al CRM (MON-11b ❌ 19/11, corregido 20/11 usando `errores`).
- **Filtro por ambiente** (MON-15, ✅ 25/11/2026): `MONATO_SOLO_CONDOMINIOS` y namespace; observación media: el cron `monato-alertas-correo` y el de reproceso de webhooks no filtran por condominio (alertas de prod podrían ir a destinatarios de testing).
- **CLABEs:** no se generan para viviendas virtuales y el cobro se calcula desde la fecha de activación (5859). Lecturas unificadas con `sqlClabeVisible` (5719, 5794).
- **CEP:** solo de la propia vivienda (5862); botón de CEP en traspasos y envíos Monato (5716, 5718). Banxico pide captcha tras ~15 consultas seguidas.
- **MONEY_IN sin `sub_category`** se trata como `SPEI_CREDIT` (5856). MONEY_IN se confirma con Fincore antes de registrar (MON-9b); con el interruptor apagado la alerta `money_in_no_confirmado` queda abierta (observación).
- **Descripción de la retransferencia** lleva la sección completa o no la lleva (acuerdo documentado en 5861).
- Crons de `nest-monato`: `monato-eventos-reprocesar`, `monato-alertas-correo`, `monato-saldo`, `monato-alta-clabes`, `monato-cobro-reporte`, `monato-retransferencias-recuperar`.

### Estados de retransferencia (MON-10b, arnés local 24/11/2026)

| Aviso de Fincore | Resultado observado |
|---|---|
| `LIQUIDATED` (repetido con mismo u otro `id_msg`) | `liquidada`; dos movimientos "Traspaso de Cuenta" (E de la cuenta Monato, I de la destino) con forma `TB` y referencia de rastreo; avisos repetidos se marcan `ignorado` |
| `IN_PROGRESS` después de liquidada | Se ignora (no retrocede) |
| `REJECTED` / `DECLINED` / `CANCELLED` | `fallida` con motivo; alerta `retransferencia_fallida` |
| `LIQUIDATED` de una fallida | Alerta `retransferencia_estado_inesperado` |
| `REFUNDED` tras liquidar | `devuelta`; dos movimientos inversos "Devolucion de retransferencia Monato"; alerta `retransferencia_devuelta` |
| `REFUNDED` sin liquidar | `devuelta` sin movimientos |
| Recuperación: no existe en Fincore (404) | Alerta `retransferencia_no_encontrada` |
| Recuperación: `IN_PROGRESS` con más de ~5 h | Alerta `retransferencia_sin_confirmar`; una 2.ª corrida inmediata no vuelve a consultar ni duplica |
| Aviso de una retransferencia aún `enviando` | Evento en `error`, se reintenta; tras 5 intentos `fallido` y alerta `evento_fallido` |
| Aviso de una transacción que no es retransferencia | `ignorado` |
| Estado desconocido (`ON_HOLD`) | Alerta `retransferencia_estado_inesperado` |

Observación de MON-10: un 500 `10-E5000` se trata como incierto, no como rechazo.

## Correos de alertas

- Revisar siempre cómo se ve una alerta **resuelta**, no solo la abierta (MON-9b ❌ por O3/O4: párrafo centrado y denso; la "resuelta" reutilizaba el texto de la abierta). ✅ el 01/12/2026 con #859. Regla de formato: [criterios](../../00-reglas-qa/criterios-y-veredictos.md).
- Plantilla interna de correos (5860, ✅ por funcionalidad 04/12/2026, revisión humana pendiente). El líder de QA no recibe los correos reales de Monato en testing.

## Cómo se prueba (resumen)

Sin UI propia: por API en api-test y, sobre todo, en local con base desechable, Fincore simulado y Mailgun falso (detalle en [estrategia API](../../50-estrategias-prueba/api/README.md)). El CRM no tiene ambiente de test: sus rutas se revisan por código. Datos de condominios y CLABEs de prueba: [datos de prueba](../../60-datos-qa/fixtures-publicables.md). Hay una vivienda y un pago STP que **no se usan** porque involucran a una persona excluida ‹dato restringido: ver restricted/dominios-datos.md›.

## Hallazgos abiertos

| Hallazgo | Estado | Fecha |
|---|---|---|
| Crons de alertas y reproceso no filtran por condominio | Observación media | 25/11/2026 |
| Switch de copia de recibos STP en Angular escribe un campo que nadie lee | Hallazgo | 04/12/2026 |
| Confirmar cancelación de 2 CLABEs "Empleados" de Maqcondo tras deploy (5859) | Pendiente | 04/12/2026 |
| Ver el PDF del CEP con el primer envío liquidado del piloto (5716) | Pendiente | 25/11/2026 |
| Casos 1–4 de MON-13c en el servidor de nest-monato tras el merge | Pendiente | 27/11/2026 |
| Repetición de MON-12 en staging tras merge a develop (5856) | Pendiente | 01/12/2026 |
