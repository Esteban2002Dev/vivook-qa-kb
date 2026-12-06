---
id: meta-migracion-parte-estrategias
title: Reporte de migración — parte estrategias
category: meta
projects: []
tags: [migracion, estrategias, trazabilidad]
sources:
  - type: decision
    reference: docs/migration/brief-migracion.md
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Parte estrategias

Trabajo 100 % local y de solo lectura sobre el respaldo `vivook-qa-kb-fuentes-20261206`. No se ejecutó Playwright, scripts, red, Jira ni GitHub.

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| repo-vivook-qa-docs/README.md | 50/playwright-web/framework-vivook-qa.md | consolidada | stack, estructura, sesiones, módulos cubiertos |
| repo-vivook-qa-docs/COMMANDS.md | 50/playwright-web/framework-vivook-qa.md (tabla de specs y scripts) | consolidada | ruta local `D:\...\playwright-ai` anotada como nombre alterno |
| repo-vivook-qa-docs/ONBOARDING.md | 50/playwright-web/framework-vivook-qa.md, README.md | consolidada | dirección de la cuenta de QA excluida |
| repo-vivook-qa-docs/KRONOS.md | 50/playwright-web/protocolos.md | consolidada | estado "pendiente" de NEMESIS → contradicción |
| repo-vivook-qa-docs/CLAUDE.md | 50/playwright-web/README.md, framework-vivook-qa.md, gotchas-y-selectores.md, api/README.md; inbox/estrategias-hallazgos-y-mapa-vivook-qa.md | consolidada | Método (reglas de bug) solo se enlaza a 00-reglas-qa: es regla de veredicto |
| repo-vivook-qa-docs/PLAYBOOK.md | 50/playwright-web/protocolos.md, framework-vivook-qa.md | consolidada | procedimiento de protocolos, variables, estructura, tablas Supabase |
| repo-vivook-qa-docs/docs/practicas-de-trabajo.md | 50/playwright-web/framework-vivook-qa.md (convenciones), README.md | migrada | aprobación para publicar → enlazado a 00-reglas-qa |
| repo-vivook-qa-docs/docs/ci/INTEGRACION-EQUIPO-DEV.md | 50/playwright-web/framework-vivook-qa.md (CI) | migrada | nombre del responsable → rol |
| repo-vivook-qa-docs/docs/ci/qa-pr.yml | 50/playwright-web/framework-vivook-qa.md (CI) | migrada | URL de preview de ejemplo generalizada |
| repo-vivook-qa-docs/docs/protocolos.md | 50/playwright-web/protocolos.md | consolidada | gotcha `{length,sample,type}` incluido |
| repo-vivook-qa-docs/docs/vivook-login.md | 50/playwright-web/gotchas-y-selectores.md | migrada | workaround de envío para evitar reCAPTCHA excluido (ver abajo) |
| repo-vivook-qa-docs/docs/vivook-comunicacion.md | 50/playwright-web/gotchas-y-selectores.md, framework-vivook-qa.md | migrada | patrón `loginIfNeeded` |
| repo-vivook-qa-docs/docs/vivook-tickets.md | 50/playwright-web/gotchas-y-selectores.md | migrada | condoId del ejemplo omitido (fixture) |
| repo-vivook-qa-docs/docs/vivook-endpoints.md | 50/playwright-web/gotchas-y-selectores.md | migrada | endpoints del 2026-05-09 |
| repo-vivook-qa-docs/docs/hallazgos-abiertos.md | inbox/pendientes-de-validacion/estrategias-hallazgos-y-mapa-vivook-qa.md §1; 50/api/comparar-endpoints-migracion.md | pendiente | conocimiento de dominio; lo absorben dominios/plataforma |
| repo-vivook-qa-docs/docs/plataforma.md | inbox/…estrategias-hallazgos-y-mapa-vivook-qa.md §3–5; 50/playwright-web/gotchas-y-selectores.md (acceso PHP) | pendiente | mapa de URLs para 10-plataforma |
| repo-vivook-qa-docs/docs/por-que-existe.md | 50/playwright-web/framework-vivook-qa.md; inbox §1–2 | consolidada | |
| repo-vivook-qa-docs/docs/vivook-comunicacion.md (hallazgos UX) | inbox §1 no; gotchas (aprobación por sección) | consolidada | |
| repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/SKILL.md | 50/api/comparar-endpoints-migracion.md | consolidada | versión base |
| repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/reference.md | 50/api/comparar-endpoints-migracion.md | consolidada | versión base |
| repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/SKILL.md | 50/api/comparar-endpoints-migracion.md | consolidada | paso 0.5 y diferencias esperadas; nombres → rol; URL Supabase excluida |
| repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/reference.md | 50/api/comparar-endpoints-migracion.md | consolidada | paso 0.5 y diferencias esperadas; nombres → rol; URL Supabase excluida |
| repo-vivook-qa-docs/.claude/skills/guias-usuario/SKILL.md | 50/playwright-web/guias-de-usuario.md, gotchas-y-selectores.md (helpers) | migrada | |
| skill-test-plan/SKILL.md, README.md, template.md | 50/code-review/README.md (sección test-plan), 50/api/README.md (casos por endpoint) | consolidada | |
| skill-plan-de-pruebas-vivook/SKILL.md | 50/manual/plan-de-pruebas-ticket.md, code-review/README.md, mobile/README.md, api/README.md | consolidada | |
| skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md | 50/manual/plan-de-pruebas-ticket.md | migrada | |
| skill-plan-de-pruebas-vivook/ejemplos/plan-AGSVK-5360.md | 50/manual/plan-de-pruebas-ticket.md (calibración), mobile/README.md; IDs en restricted | consolidada | nombre del dev omitido |
| mem-qa-review/posthog-captura-en-navegador.md | 50/playwright-web/tecnicas-en-navegador.md | migrada | |
| mem-qa-review/responsive-con-iframe-mismo-origen.md | 50/playwright-web/tecnicas-en-navegador.md | migrada | |
| mem-qa-review/firebase-analytics-app-logcat.md | 50/mobile/README.md | migrada | |
| mem-qa-review/excel-csv-validar-formato.md | 50/manual/verificaciones-de-entregables.md, plan-de-pruebas-ticket.md | migrada | |
| mem-qa-review/correos-celular-tabla-sin-scroll.md | 50/manual/verificaciones-de-entregables.md, mobile/README.md | migrada | nombre del diseñador → "producto" |
| mem-qa-review/tokens-nest-firmados-api-test.md | 50/api/README.md; restricted/estrategias-datos.md | migrada | UserIds y nombres a restricted |
| mem-qa-review/qa-local-node-nest-sin-escribir.md | 50/api/qa-local-node-nest-sin-escribir.md, api/README.md, playwright-web/tecnicas-en-navegador.md | migrada | alias de correo y origen de los .env genéricos |
| mem-qa-review/app-beta-play-emulador.md | 50/mobile/README.md; inbox §7 | migrada | cuenta Gmail excluida |
| mem-qa-review/mobile-canvas-rama-con-metro.md | 50/mobile/rama-mobile-canvas-con-metro.md | migrada | |
| mem-qa-review/angular-local-contra-backends-test.md | 50/playwright-web/tecnicas-en-navegador.md | migrada | |
| mem-qa-review/adjuntar-evidencia-jira-chrome.md | 50/manual/README.md | migrada | |
| mem-qa-review/replicar-bug-natural-no-forzado.md | 50/mobile/README.md, manual/README.md | migrada | |
| mem-qa-review/seo-northstar-qa-herramientas.md | 50/manual/verificaciones-de-entregables.md, code-review/README.md; inbox §6 | migrada | estado de tickets al inbox para 40-epicas |
| mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md | 50/manual/README.md, api/README.md | migrada | |
| inbox/pendientes-de-validacion/plataforma-automatizacion-web.md (parte plataforma) | 50/playwright-web/* | consolidada | todo ya cubierto; se agregó el dato "repo local sin configurar al 2026-10-22". Workaround de reCAPTCHA no se adopta |

Fuentes procesadas: 41 archivos del respaldo + 1 inbox de otra parte.

## Contradicciones

| # | Tema | Versión A (fuente, fecha) | Versión B (fuente, fecha) | Dónde queda |
|---|---|---|---|---|
| 1 | Ambiente de test | "No existe staging" (repo-vivook-qa-docs/CLAUDE.md, 2026-10-22) | Se usa test.vivook.com / api-test (mem-qa-review/probar-en-ambiente-real…, 2026-11-11) | playwright-web/README, framework |
| 2 | Herramienta web | "Usa siempre Playwright" (practicas-de-trabajo.md) | Navegador en vivo para técnicas de QA (memorias oct–dic 2026) | playwright-web/README |
| 3 | reCAPTCHA en previews | inactivo (CLAUDE.md) | puede fallar, pedir desactivarlo (INTEGRACION-EQUIPO-DEV.md) | framework |
| 4 | NEMESIS | pendiente (KRONOS.md) | activo (PLAYBOOK.md, CLAUDE.md) | framework, protocolos |
| 5 | Nº de specs NEMESIS | 36 (PLAYBOOK.md) | 132 (CLAUDE.md) | framework |
| 6 | Severidad 200→201 | 🟢 bajo (hallazgos-abiertos.md) | mínimo 🟡 (skill mejorada) | api/comparar-endpoints |
| 7 | QA y localhost | "QA no tiene acceso a localhost" (skill comparar) | QA local node/nest (memoria nov 2026) | api/README, comparar |
| 8 | Publicar plan en Jira | MCP `addCommentToJiraIssue` (skill plan, 2026-12-01) | MCP solo lee; REST desde Chrome (índice de memorias) | manual/README |
| 9 | Modo avión para "sin red" | sí (ejemplo 5360, 2026-10-29) | no sirve con Metro (memoria 2026-12-01) | mobile/README |
| 10 | `wm density` | usar para Gmail (app-beta-play-emulador) | no cambiar (mobile-canvas-rama-con-metro) | mobile/README |
| 11 | Bola de Nieve envía correos reales / crear usuarios manda invitación | técnica del framework | regla "QA sin correos ni notificaciones" | protocolos.md, inbox §5 |

Todas en estado pendiente.

## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)

- Correo de la cuenta de QA dedicada (ONBOARDING.md, INTEGRACION-EQUIPO-DEV.md) → restricted/estrategias-datos.md.
- Correo personal / alias de redirección de la persona operadora (qa-local-node-nest-sin-escribir.md) y cuenta Gmail del AVD (app-beta-play-emulador.md) → descritos genéricamente.
- URL del proyecto Supabase (comparar-endpoints-migracion-mejorada/reference.md) → restricted.
- UserIds y nombres de admins/residentes de condos de prueba usados para firmar tokens; UserId del admin de AGSVK-5459; cuenta STP (tokens-nest-firmados-api-test.md, qa-local…) → restricted.
- IDs de usuarios de prueba del ejemplo 5360 → restricted (y fixtures de 60-datos-qa).
- Nombres de colegas (responsable de QA del framework, autor de la skill, devs, diseñador, contactos de infraestructura) → rol.
- Nombre de persona excluida y su pago STP (tokens-nest-firmados-api-test.md) → solo referencia a restricted/reglas-datos.md.
- Ubicación/valor de `JWT_SECRET`, `JWT_SECRET_MOVIL`, claves MONATO, `SUPABASE_SERVICE_ROLE_KEY`: solo nombres de variables, nunca valores.
- URL de preview de Firebase con id de proyecto (qa-pr.yml) → patrón genérico.
- Workaround de la fuente para enviar el login evitando el bloqueo de reCAPTCHA (vivook-login.md): no se documenta como técnica; el reCAPTCHA lo resuelve una persona o se reusa `storageState`.

## Pendientes de validación

- inbox/pendientes-de-validacion/estrategias-hallazgos-y-mapa-vivook-qa.md: hallazgos abiertos del framework (vigencia, tickets), mapa de URLs, estado de migración, técnica de crear usuarios, estado de tickets SEO de la épica 5922, observación de contraseña en logcat. Para 10-plataforma, 20-proyectos, 30-dominios y 40-epicas.
- code-review/README.md pasos 3–5 (commits posteriores al merge, merge ≠ desplegado, atribución por commit): pedidos por el orquestador, sin fuente en esta parte; marcados `pending-validation`.
- Vigencia de todas las técnicas `historical` (dependen de bundle, emuladores y rutas locales).
- Contradicciones 1–11.

## Documentos creados (id → archivo)

| id | archivo |
|---|---|
| strat-playwright-web | 50-estrategias-prueba/playwright-web/README.md |
| strat-playwright-web-framework | 50-estrategias-prueba/playwright-web/framework-vivook-qa.md |
| strat-playwright-web-protocolos | 50-estrategias-prueba/playwright-web/protocolos.md |
| strat-playwright-web-gotchas | 50-estrategias-prueba/playwright-web/gotchas-y-selectores.md |
| strat-playwright-web-tecnicas-navegador | 50-estrategias-prueba/playwright-web/tecnicas-en-navegador.md |
| strat-playwright-web-guias-usuario | 50-estrategias-prueba/playwright-web/guias-de-usuario.md |
| strat-api | 50-estrategias-prueba/api/README.md |
| strat-api-qa-local | 50-estrategias-prueba/api/qa-local-node-nest-sin-escribir.md |
| strat-api-comparar-endpoints | 50-estrategias-prueba/api/comparar-endpoints-migracion.md |
| strat-mobile | 50-estrategias-prueba/mobile/README.md |
| strat-mobile-rama-metro | 50-estrategias-prueba/mobile/rama-mobile-canvas-con-metro.md |
| strat-code-review | 50-estrategias-prueba/code-review/README.md |
| strat-manual | 50-estrategias-prueba/manual/README.md |
| strat-manual-plan | 50-estrategias-prueba/manual/plan-de-pruebas-ticket.md |
| strat-manual-entregables | 50-estrategias-prueba/manual/verificaciones-de-entregables.md |
| inbox-estrategias-hallazgos-y-mapa-vivook-qa | inbox/pendientes-de-validacion/estrategias-hallazgos-y-mapa-vivook-qa.md |
| data-restricted-estrategias | restricted/estrategias-datos.md (no versionado) |
