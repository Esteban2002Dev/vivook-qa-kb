---
id: meta-migracion-parte-proyectos
title: Migración - parte proyectos
category: meta
projects: [web-angular, legacy-php-mithril, backend-node, backend-nest, mobile, aria, monato, crm, marketing-seo]
tags: [migracion, trazabilidad, proyectos]
sources:
  - type: decision
    reference: docs/migration/brief-migracion.md
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Parte proyectos

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| mem-qa-review/angular-local-contra-backends-test.md | 20-proyectos/web-angular/README.md; web-angular/herramientas-en-navegador.md | migrada | Proxy local, CORS de api-vvk, Excel en navegador, ng test. Condominios de la sesión → no se repiten (los lista la parte plataforma/datos). |
| mem-qa-review/directorio-angular-ruta-y-7798.md | web-angular/README.md; backend-nest/README.md | consolidada | Rutas, cierre de sesión, `localStorage.clear()`, login-redirect, autorregistro, `PASSWORD_RECOVERY_EXCLUDED_CONDO_ID`. Datos de 7798, admin sin permisos ("Peso pluma") y excepción de Hogsmeade Prueba → 60-datos-qa (parte plataforma); aquí solo se enlaza. |
| mem-qa-review/qa-local-node-nest-sin-escribir.md | backend-nest/local-sin-escribir.md; backend-node/README.md; legacy-php-mithril/README.md; mobile/emulador-y-builds.md; web-angular/herramientas-en-navegador.md | migrada | Precargas, MariaDB desechable, e2e, Mithril local, app debug local. Token de admin de Oaxaca (1869730/Apt 1271452) → referenciado a 60-datos-qa. |
| mem-qa-review/mobile-canvas-rama-con-metro.md | mobile/emulador-y-builds.md; mobile/README.md | migrada | Incluye addenda 01/12 y 03/12/2026. IPs omitidas (cambian). |
| mem-qa-review/app-beta-play-emulador.md | mobile/emulador-y-builds.md; mobile/README.md | migrada | Correo de la cuenta Gmail → restricted. |
| mem-qa-review/app-release-apunta-a-nest-prod.md | mobile/README.md; mobile/emulador-y-builds.md; backend-nest/README.md | migrada | IPs del 26/11 omitidas (efímeras). |
| mem-qa-review/firebase-analytics-app-logcat.md | mobile/README.md; mobile/emulador-y-builds.md | migrada | — |
| mem-qa-review/vivook-agents-local-evals.md | 20-proyectos/aria/README.md | migrada | Teléfonos y saldo → restricted. Llaves no se registran. |
| mem-qa-review/panel-staff-canal-whatsapp.md | aria/README.md | migrada | Regla de solo lectura (decisión 02/12/2026) → `documented`; la regla general queda en 00-reglas-qa (parte reglas). |
| mem-qa-review/otp-whatsapp-verificacion-qa.md | marketing-seo/README.md; 40-epicas/agsvk-5154-marketing-northstar.md; mobile/emulador-y-builds.md | consolidada | Parte técnica (modo api, límites, reCAPTCHA, CDP). Veredictos de OTP-2/4/5 y épica 5531 → parte dominios/historial. Teléfonos → restricted. |
| mem-qa-review/crm-legacy-php-ftp-sin-pr.md | crm/README.md | migrada | — |
| mem-qa-review/crm-sin-ambiente-test.md | crm/README.md; 40-epicas/agsvk-5154-marketing-northstar.md | migrada | — |
| mem-qa-review/posthog-captura-en-navegador.md | web-angular/herramientas-en-navegador.md; marketing-seo/README.md | migrada | — |
| mem-qa-review/seo-northstar-qa-herramientas.md | marketing-seo/README.md; web-angular/README.md; legacy-php-mithril/README.md | consolidada | Herramientas y decisión Angular /2025. Estado por ticket SEO (5931–5938) → parte dominios (épica 5922)/historial; aquí solo se menciona. |
| mem-qa-review/vivook-landing-se-da-de-baja.md | marketing-seo/README.md | migrada | — |
| mem-qa-review/node-sin-ambiente-test.md | backend-node/README.md; legacy-php-mithril/README.md; web-angular/README.md | migrada | — |
| mem-qa-review/php-legacy-sin-ambiente-test.md | legacy-php-mithril/README.md; web-angular/README.md | migrada | — |
| mem-qa-review/monato-epica-5283-qa.md | monato/README.md; crm/README.md; backend-nest/README.md; backend-nest/local-sin-escribir.md; web-angular/README.md; web-angular/herramientas-en-navegador.md; legacy-php-mithril/README.md | consolidada | Solo la parte técnica. Veredictos por ticket, números de comentarios Jira y rutas de resultados → parte dominios (épica 5283). Secretos (CRM_SERVICE_JWT_SECRET, rutas de archivos de secreto) no se registran. Persona real y su vivienda → restricted. CLABE parcial excluida. |
| mem-qa-review/tickets-nest-seguridad-5262.md | backend-nest/README.md; crm/README.md | consolidada | Parte técnica (rol desde la base, COALESCE, `v2/admin/tasks`, `config-employed`, mutaciones jest). IDs de tickets/usuarios de prueba → 60-datos-qa (parte plataforma). Correo de usuario de prueba no se copia. |
| mem-qa-review/responsive-con-iframe-mismo-origen.md | web-angular/herramientas-en-navegador.md | migrada | — |
| skill-test-plan/SKILL.md | web-angular, legacy-php-mithril, backend-node, backend-nest, mobile (README) | consolidada | Solo tipos de repo, detección y consumidores cross-repo. El método del checklist → parte estrategias. |
| skill-test-plan/README.md | — | excluida | Guía de uso de la skill; sin datos de proyectos (pertenece a estrategias/skills). |
| skill-revisar-ticket/SKILL.md | 40-epicas/agsvk-5154-marketing-northstar.md; marketing-seo/README.md; crm/README.md; backend-nest/README.md | consolidada | Método de la épica 5154 resumido; detalles de fases generales → partes reglas/estrategias. Ruta Word local y nombres de herramientas MCP omitidos. |
| skill-revisar-ticket/referencia/estado-por-ticket.md | 40-epicas/agsvk-5154-marketing-northstar.md | migrada | Nombres de colegas sustituidos por rol; correos alias omitidos. |
| skill-qa-epica-atribucion-marketing/SKILL.md | 40-epicas/agsvk-5154-marketing-northstar.md; marketing-seo/README.md | migrada | Ruta `claude/qa-datos-prueba.md` no se copia (fuera del respaldo). |
| repo-vivook-qa-docs/CLAUDE.md | web-angular/README.md; legacy-php-mithril/README.md; backend-nest/README.md; backend-node/README.md | consolidada | Superficies, previews, trampas. Gotchas de Playwright y método → partes estrategias/reglas. |
| repo-vivook-qa-docs/README.md | — | excluida | Describe el repo Vivook-QA (Playwright, Supabase, módulos cubiertos): pertenece a 50-estrategias-prueba/playwright-web. Nombre de condominio/admin del global-setup no se copia. |
| skill-plan-de-pruebas-vivook/referencia/plataforma.md | todos los README de proyecto | consolidada | Superficies, hosts por ambiente, repos, herramientas. Lo de ambientes generales → 10-plataforma (parte plataforma). |

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| C1 | `skill-plan-de-pruebas-vivook/referencia/plataforma.md` (10/11/2026): **no** están clonados `mobile-canvas`, `testrn79`, el CRM ni `vivook-mas`. | `mem-qa-review/mobile-canvas-rama-con-metro.md` (26/11/2026) hace worktree desde `Development/Repositories/mobile-canvas`; `qa-local-node-nest-sin-escribir.md` usa `vivook-mas` local; `monato-epica-5283-qa.md` clona crm-nest/crm-angular en scratchpads. | Los clones se agregaron después del 10/11. | pendiente (recomendado: actualizar la referencia de plataforma) |
| C2 | `repo-vivook-qa-docs/CLAUDE.md` (22/10/2026): `api-vvk` = "Legacy (Express/Phalcon), sesión PHP"; `api-nst` = el NestJS sin mencionar api-test; "No existe staging" y solo previews de Angular. | `plataforma.md` (10/11/2026): `api-vvk` = `vivook2020-node` (Express), mismo en test y prod; existe `test.vivook.com` + `api-test` (rama `testing/backend`). | El CLAUDE.md del repo de QA es anterior o no cubre test.vivook.com; "Phalcon" no aparece en ninguna otra fuente. | pendiente |
| C3 | `monato-epica-5283-qa.md` (MON-7, 11/11/2026): Fincore simulado con `NODE_TLS_REJECT_UNAUTHORIZED=0`. | Misma fuente (AGSVK-5857, 01/12/2026): el clasificador bloquea esa variable; usar CA local + `NODE_EXTRA_CA_CERTS`. | Cambio en las restricciones del entorno de Claude. | resuelto por fecha en monato/README.md (se documenta lo vigente); se registra aquí |
| C4 | `monato-epica-5283-qa.md` (5718, 20/11/2026): cambio de condominio por consola (`change-user` + localStorage) funcionó. | Misma fuente (5719, 23/11/2026): el mismo método cerró la sesión de test en Chrome. | Comportamiento inestable o diferente por navegador/sesión. | pendiente; documentado como riesgo en web-angular/README.md |
| C5 | `monato-epica-5283-qa.md` (19/11/2026): crm-angular solo en puertos permitidos por CORS (4200 o 56693). | Misma fuente (5857, 01/12/2026): crm-angular en 4300 contra un stub propio. | El stub controla CORS; no contradice al CRM real. | pendiente de confirmar |
| C6 | `repo-vivook-qa-docs/CLAUDE.md`: reCAPTCHA activo solo en producción. | `angular-local-contra-backends-test.md` (25/11/2026): el reCAPTCHA del login funcionó en `localhost:4200`; `otp-whatsapp-verificacion-qa.md`: reCAPTCHA de www rechaza Playwright. | "Funcionó" puede significar que pasó la validación en local; www es producción. No es contradicción clara. | pendiente |
| C7 | `mobile-canvas-rama-con-metro.md` frontmatter `modified` 30/11/2026. | Manifiesto: modificado 03/12/2026 (contenido con addenda del 03/12). | El frontmatter no se actualizó en la última edición. | se usó 03/12/2026 como `documented_at` |

## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)

| Tipo de dato | Fuente | Tratamiento |
|---|---|---|
| Teléfonos de prueba de Aria (2) | mem-qa-review/vivook-agents-local-evals.md | restricted/proyectos-datos.md |
| Saldo (monto) de una vivienda real | mem-qa-review/vivook-agents-local-evals.md | restricted/proyectos-datos.md |
| Llaves de Anthropic/OpenAI y llave del condominio (mencionadas, sin valor) | ídem | no se registran |
| Teléfonos personal y de oficina (OTP) | mem-qa-review/otp-whatsapp-verificacion-qa.md | restricted/proyectos-datos.md |
| Correo personal de trabajo (alias QA y Gmail del AVD) | mem-qa-review/qa-local-node-nest-sin-escribir.md, app-beta-play-emulador.md, tickets-nest-seguridad-5262.md | restricted/proyectos-datos.md (alias y Gmail); el de 5262 se omitió |
| Usuario de login del CRM | mem-qa-review/monato-epica-5283-qa.md | restricted/proyectos-datos.md |
| Nombre de persona real ligada a vivienda y pago STP | mem-qa-review/monato-epica-5283-qa.md | restricted/proyectos-datos.md |
| CLABE parcial de una vivienda | mem-qa-review/monato-epica-5283-qa.md | omitida |
| Secreto del CRM (CRM_SERVICE_JWT_SECRET) y rutas de archivos que lo contienen; credenciales de BD en `Downloads/env nest` | mem-qa-review/monato-epica-5283-qa.md | omitidos (solo el nombre de la variable) |
| `.env` de Node/Nest (JWT_SECRET, JWT_SECRET_MOVIL) | mem-qa-review/qa-local-node-nest-sin-escribir.md | solo nombres de variables |
| Correos alias de colegas (`<colega>+…@vivook.com`) | skill-revisar-ticket/referencia/estado-por-ticket.md | omitidos |
| Nombres de colegas (devs, producto, Workspace) y login de GitHub | estado-por-ticket.md, monato-epica-5283-qa.md, seo-northstar-qa-herramientas.md, mobile/app-release | sustituidos por rol |
| IPs públicas de api-nst/api-test (26/11/2026) | mem-qa-review/app-release-apunta-a-nest-prod.md | omitidas por efímeras (no sensibles) |

## Pendientes de validación

1. Papel exacto de `testrn79` frente a `mobile-canvas` (solo aparece en listas de repos).
2. A qué backend de Vivook llama `vivook-agents` (Aria) y si hay ambiente de prueba del canal de WhatsApp.
3. Cómo levantar PHP legacy en local: no hay fuente.
4. Repo `vivook-api-publica`: aparece en plataforma.md sin más datos; no se creó proyecto para él.
5. Estado de la épica 5154 (corte 22/10/2026) y si la cita de QA del 28/10 se canceló.
6. Pixel ID de Meta: confirmar que es de Vivook.
7. C1–C6 de la tabla de contradicciones.
8. `.htaccess` de www/webapp fuera del repo: quién lo despliega y cómo se verifica.
9. Si los crons de Monato ya filtran por condominio (observación del 25/11/2026).

## Documentos creados (id → archivo)

| id | Archivo |
|---|---|
| proj-web-angular | 20-proyectos/web-angular/README.md |
| proj-web-angular-herramientas-navegador | 20-proyectos/web-angular/herramientas-en-navegador.md |
| proj-legacy-php-mithril | 20-proyectos/legacy-php-mithril/README.md |
| proj-backend-node | 20-proyectos/backend-node/README.md |
| proj-backend-nest | 20-proyectos/backend-nest/README.md |
| proj-backend-nest-local | 20-proyectos/backend-nest/local-sin-escribir.md |
| proj-mobile | 20-proyectos/mobile/README.md |
| proj-mobile-emulador-y-builds | 20-proyectos/mobile/emulador-y-builds.md |
| proj-aria | 20-proyectos/aria/README.md |
| proj-monato | 20-proyectos/monato/README.md |
| proj-crm | 20-proyectos/crm/README.md |
| proj-marketing-seo | 20-proyectos/marketing-seo/README.md |
| epic-agsvk-5154-marketing-northstar | 40-epicas/agsvk-5154-marketing-northstar.md |
| meta-migracion-parte-proyectos | docs/migration/parts/proyectos.md |
| (sin frontmatter, no versionado) | restricted/proyectos-datos.md |
