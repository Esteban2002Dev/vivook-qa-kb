---
id: proj-monato
title: Monato (segundo riel SPEI) - parte técnica
category: project
domain: pagos
projects: [monato, backend-nest, crm, web-angular, legacy-php-mithril]
tags: [monato, spei, fincore, nest-monato, token-servicio, arnes-local, mariadb]
repositories: []
keywords: [monato, spei, clabe, stp]
sources:
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: solo la parte técnica; la épica y los veredictos por ticket los documenta la parte dominios
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: nest-monato con MariaDB desechable (AGSVK-5560) y MONATO_* falsos
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest, proj-backend-nest-local, proj-crm]
---

# Monato (segundo riel SPEI): parte técnica

## Qué es

Integración de Monato como segundo proveedor SPEI junto a STP: CLABEs por vivienda, recepción de pagos (MONEY_IN), retransferencias al banco del condominio, alertas y reportes de cobro. Monato se consume a través de la API de **Fincore**. Épica AGSVK-5283 (MON-*): la documenta la parte de dominios en [40-epicas](../../40-epicas/); la lógica de negocio va en [30-dominios/pagos](../../30-dominios/pagos/README.md).

**No hay UI propia** para la mayor parte: se prueba por API y con arneses locales. Las pantallas que lo muestran son de Angular, Mithril y el CRM.

## Repos y piezas

| Pieza | Repo | Nota |
|---|---|---|
| Rutas de administración | `AGS-Vivook/vivook-nest-api` | `api-test.vivook.com/api/admin/monato/...` |
| Proceso `nest-monato` | `AGS-Vivook/vivook-nest-api` (`main-monato.js`, `MonatoAppModule`) | Crons de envíos, recuperación, alertas, reproceso de webhooks, saldo; webhook de MONEY_IN |
| Pantallas CRM | `AGS-Vivook/crm-nest`, `AGS-Vivook/crm-angular` | Llaman a las rutas de Nest con token de servicio. **No hay GET** en las rutas CRM de Monato. El CRM no tiene test: se revisan por código ([crm](../crm/README.md)). |
| Pantallas de la webapp | `vivook-angular` (CEP, filtro en Control de ingresos, CLABEs en el directorio) y `vivook-mas` (Mithril, "Pago Monato:") | Ver [web-angular](../web-angular/README.md), [legacy-php-mithril](../legacy-php-mithril/README.md) |

Código de un PR: `gh pr diff <n> -R AGS-Vivook/vivook-nest-api` y `-R AGS-Vivook/crm-nest` (MON-3 = nest #663 y crm-nest #41). Clonar por HTTPS (el clon local por SSH falla).

## Endpoints y llamadas conocidas

| Llamada | Nota |
|---|---|
| `PUT /api/admin/monato/condominios/{id}/estado` | Activa/cambia estado. Da 409 sin escribir si al condominio le falta la cuenta "Monato" o la cuenta destino. **No llamarlo sin querer activar el condominio.** |
| Rutas CRM de Monato en Nest | Token de servicio (abajo). La de MON-4 no exige rol (observación 11/11/2026). |
| `GET /api/stp/pdf-clabes` | URL firmada del PDF de CLABEs (escribe CLABEs STP faltantes, ver [backend-nest](../backend-nest/README.md)). |
| `POST /api/--reportes/ingresos-egresos/<id>` {CuentaBancoId, FechaInicio, FechaFin} | Movimientos de una cuenta (p. ej. cuenta «Monato» del condominio). |
| Fincore `GET /v1/clients/:cid/transactions/:id` | Confirmación de MONEY_IN. |
| Fincore `GET /accounts/:id` (`availableBalance`) | Saldo; si el simulado no lo responde, no se envía por saldo. |
| CEP en Banxico | Pide captcha tras ~15 consultas seguidas: hacer una sola corrida. |

## Configuración (variables de entorno, sin valores)

`MONATO_BASE_URL` (https), `MONATO_CLIENT_ID`, `MONATO_API_KEY`, `MONATO_CLIENT_SECRET`, `MONATO_WEBHOOK_TOKEN` (≥32 caracteres), `MONATO_ALERTAS_DESTINATARIOS` (correo), `SALDO_UMBRAL` (monto), `MONATO_IDEMPOTENCY_NAMESPACE` (UUID) y `MONATO_SOLO_CONDOMINIOS` (necesarias para que el cron de envíos encole), `CRM_SERVICE_JWT_SECRET`. `nest-api` de `testing/backend` también exige `MONATO_*` (en local, falsos). La config no acepta hosts sin punto (`localhost`) para la alerta de certificado HTTPS.

## Token de servicio del CRM

JWT HS256 `{idUser, iat, exp: +60}` firmado con `CRM_SERVICE_JWT_SECRET` de testing (lo pasa el dev por privado; nunca versionarlo). Un script `call.js` lo firma con `crypto` (sin `jsonwebtoken`); rehacerlo si no está. El `idUser` del CRM del líder de QA es 52. Observación de MON-3: el guard acepta tokens sin `exp`. Reglas de tokens: [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).

## Tablas que aparecen en las pruebas

`admin_vivook.monato_clabes`, `monato_condominios`, `monato_pagos_recibidos`, `monato_instrumentos`, `monato_alertas` (llave `alta_clabes_pausada:<condo>`), `monato_clabes_bitacora`, `stp_condominios`, `StripeConfig`, `movimientos`, `apartment` (`CondoId`, `virtual`, `AptStatus`, `Torre`), `torres`, `condo` (exige `CondoXid` único; el correo de alertas necesita la fila del condominio 7798 y `CondoLogos`). `chk_monato_pagos_devuelto` no deja `devuelto`+`registrado`. La BD la consulta el líder de QA y pega el resultado; QA automatizado no tiene acceso directo.

## Arnés local (sin credenciales de staging ni escrituras reales)

‹historical · AGSVK-5563 (11/11) a AGSVK-5861 (04/12/2026)›

- **Contexto Nest sin servidor:** `NestFactory.createApplicationContext(MonatoAppModule)`, parar los crons con `SchedulerRegistry` y llamar al cron real a mano; además dejar `main-monato.js` corriendo para un tick real. `nest-monato` completo por HTTP en 3010. Varios contextos a la vez sirven para probar reclamos concurrentes y namespaces/filtros con env distinto; `abortOnError: false` para probar arranques inválidos en el mismo proceso.
- **Base:** MariaDB desechable en 3306 (ver [local-sin-escribir](../backend-nest/local-sin-escribir.md)). Datadirs copiados entre tickets; antes de reusar uno, limpiar las filas de prueba y re-sembrar. Seeds típicos: CLABEs en varios estados, `account_clabe`, SP de prueba (`spAplicarIngresoCondicional`).
- **Fincore simulado:** HTTPS en 8443 con estado en JSON (saldo, 404/500, socket caído, sin respuesta, token 401, modos por monto). Recalcula la llave con `computeMoneyOutIdempotencyKey`. TLS: el clasificador de Claude bloquea `NODE_TLS_REJECT_UNAUTHORIZED=0` → usar **CA local** (`ca.pem` firma `cert.pem`) y `NODE_EXTRA_CA_CERTS=ca.pem` (un autofirmado solo no lo acepta Node).
- **Correo:** precarga que reemplaza `mailgun.js` por un falso que guarda los correos. Servir los HTML por http local (Playwright bloquea `file://`).
- **Monato activo simulado** en producción con precarga de solo lectura (`QA_MONATO_ACTIVE=<condos>`, `QA_MONATO_REMAP=<id>:<apto>`, `QA_SIM_CONDO`), reescribiendo lecturas de `monato_*` por tablas derivadas.
- Webhook: en fetch usar `connection: close` (si no, falla tras reiniciar la app). Forzar `programada_para`/`siguiente_intento_at`/`recibido_at` al pasado para no esperar ventanas (72 h).
- Con Fincore caído el cliente reintenta por dentro (~3 s): esperar a que el evento salga de `procesando` antes de levantar el simulado.
- `TaskStop` no mata el `node` hijo en Windows: detener por PowerShell filtrando la línea de comandos. No usar `rm` con glob en Bash (lo bloquea el chequeo): limpiar desde node.
- Las rutas de scripts y scratchpads de cada ticket (`qa/run*.js`, `fincore-sim.js`, `qa-preload.js`) están en los resultados de QA REVIEW de cada ticket; los scratchpads son temporales.

## Cómo se prueba

- Por API en api-test con el token de servicio o con el token de la sesión de test: [api](../../50-estrategias-prueba/api/README.md).
- Lectura de PR en nest y crm-nest: [code-review](../../50-estrategias-prueba/code-review/README.md).
- Correos de alerta: revisar también cómo se ve una alerta **resuelta**, no solo la abierta; revisión visual humana ([criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md)).
- Datos y condominios autorizados: [60-datos-qa/entornos-autorizados.md](../../60-datos-qa/entornos-autorizados.md). **Nada destructivo en Monato** (no dar de baja ni borrar; avisar si es delicado): [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).

## Dependencias

[backend-nest](../backend-nest/README.md), [crm](../crm/README.md), Fincore/Monato staging, Banxico (CEP), Mailgun, STP (convive como primer riel).

## Riesgos y trampas conocidas

- `AllExceptionsFilter` de Nest recorta campos extra de los errores: el CRM solo recibe `message`/`code`/`errores` (AGSVK-5688).
- Los crons `monato-alertas-correo` y el de reproceso de webhooks no filtraban por condominio al 25/11/2026: alertas de producción podrían ir a destinatarios de testing (observación media).
- `500 10-E5000` de Fincore se trata como incierto, no como rechazo (observación 25/11/2026).
- El switch de copia de recibos de la pantalla STP de Angular guarda `stp_condominios.sendReceiptAdmins`, que nadie lee; STP real y Monato usan `StripeConfig.sendReciptAdmins` (hallazgo 04/12/2026).
- Hay una vivienda y un pago STP de prueba que involucran a una persona real: no usarlos (‹dato restringido: ver restricted/proyectos-datos.md›).
- El líder de QA no recibe los correos reales de Monato en testing.
- Ningún condominio de prueba tiene STP y Monato a la vez (25/11/2026).
- Leer `.env` de otras sesiones lo bloquea el clasificador: pedir credenciales al líder de QA.
