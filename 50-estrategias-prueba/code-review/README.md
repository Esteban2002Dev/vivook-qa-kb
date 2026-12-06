---
id: strat-code-review
title: Estrategia CODE_REVIEW — lectura del PR, consumidores y tests del repo
category: test-strategy
projects: [backend-nest, backend-node, web-angular, legacy-php-mithril, mobile]
tags: [code-review, pr, gh, diff, consumidores, test-plan, paridad, estrategia]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/SKILL.md
    note: paso 2 (ubicar el cambio, PR, consumidores, cambios silenciosos)
  - type: skill
    reference: skill-revisar-ticket/SKILL.md
    note: fase 1 puntos 3-4 (PR por rama, rama de producción por repo, merge ≠ desplegado, trazabilidad por commit, repetir búsqueda antes de entregar)
  - type: qa-review
    reference: qa-review-text/mejoras-auto-qa-AGSVK-5190.md
    note: mejoras 1-2 (PR no encontrado por rama; PR posterior reescribió el flujo, git log del archivo después del merge)
  - type: skill
    reference: skill-test-plan/SKILL.md
  - type: skill
    reference: skill-test-plan/README.md
  - type: skill
    reference: skill-test-plan/template.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/SKILL.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: tests e2e del repo
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
    note: Lighthouse antes/después con worktrees
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [strat-api, strat-api-comparar-endpoints, strat-manual-plan]
---

# Estrategia CODE_REVIEW

Ejecutor: **CODE_REVIEW**. Leer el cambio (PR, diff, archivos completos, tests) para decidir qué probar, encontrar cambios silenciosos y responder lo que no se puede ejecutar. **No sustituye ejecutar**: lo que rompe una migración muchas veces no se ve en el diff ([framework](../playwright-web/framework-vivook-qa.md)). Un "el código hace X" sin repo/archivo/PR no es `verified-code` ([convenciones](../../docs/conventions.md)).

## Cuándo usarla

- Siempre como paso de preparación de un plan ([plan de pruebas](../manual/plan-de-pruebas-ticket.md)).
- Como ejecutor principal cuando el comportamiento no se puede disparar en un ambiente seguro: CFDI sin XML no reproducible, crons, webhooks, procesos que escriben en terceros. Ver [facturación CFDI](../../30-dominios/facturacion-cfdi/README.md).
- Comparar contrato Node vs Nest sin servidores ([modo contrato](../api/comparar-endpoints-migracion.md)).
- Para el dev, antes del PR: checklist generado con la skill `test-plan` (abajo).

## Precondiciones

`gh` autenticado con acceso a la organización `AGS-Vivook`, o clones locales en `Development/Repositories` (`git log`, `grep`). Si nada responde, trabajar sobre el clon, anotar su fecha y marcar qué casos repetir cuando aparezca el PR.

## Procedimiento

1. **Encontrar el PR en cada repo que pueda tocar el ticket** (Nest, Node, Angular, Mithril, app): comentarios del ticket; `gh search prs --owner AGS-Vivook "<KEY>"`; y por repo **las dos búsquedas**: por llave `gh pr list -R AGS-Vivook/<repo> --state all --search "<KEY>"` **y** por nombre de rama `gh pr list -R AGS-Vivook/<repo> --state all --head <rama>` (la búsqueda por texto no mira el nombre de la rama; una rama `AGSVK-NNNN` sin la llave en el título solo aparece con `--head`). Sin PR (solo APK), decirlo y armar casos desde ticket y dominio.
2. **Leer los archivos del PR, no solo la descripción.** Un archivo cambiado que la descripción no menciona = cambio silencioso → caso de regresión. Leer completos controller, service, repository, DTO, componentes.
3. **Commits posteriores al merge.** Revisar `git log` del archivo en la rama destino después del merge: otro PR o commit directo puede haber reescrito el flujo y lo que se prueba ya no es lo del PR. ‹documented · skill-revisar-ticket/SKILL.md fase 1.4 y qa-review-text/mejoras-auto-qa-AGSVK-5190.md §2›
4. **Merge ≠ desplegado.** Confirmar que el commit está en la rama que alimenta el ambiente donde se prueba (`testing/*` en test, rama de producción de cada repo en producción; tabla por repo en [ambientes](../../10-plataforma/ambientes.md)). Sin eso, el resultado en el ambiente no dice nada del PR. ‹documented · skill-revisar-ticket/SKILL.md fase 1.4 (atribuir por commit, no por PR)›
5. **Atribución por commit.** Cuando el ambiente cambió entre dos pruebas, atribuir el comportamiento al commit concreto (SHA, autor, fecha) y no al PR o al dev en general; citar el SHA en la evidencia. ‹documented · skill-revisar-ticket/SKILL.md fase 1.4 (atribuir por commit, no por PR)›
6. **Rama base** del repo (no asumir): `git symbolic-ref refs/remotes/origin/HEAD`; si falla, `develop`, `master`, `main`. Diff con `git diff --stat BASE...HEAD`, `git diff BASE...HEAD`, `git log --oneline BASE..HEAD`.
7. **Tipo de repo** por `package.json`: `@nestjs/core` → Nest; `@angular/core`/`angular.json` → Angular; `react-native`/`metro.config.*` → RN; `mithril` → Mithril; solo `express`/`fastify` → Node. Monorepo: por carpeta.
8. **¿Es migración?** Rama `migration/*` o `integration/*`, mención en `migracion-endpoints.md` del contenedor, o equivalente en `vivook2020-node` (`facturacion`, `financiero`, `comunicacion`, `crm-legacy`, `integrations`, `app`…). Entonces, casos de paridad por endpoint ([regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).
9. **Migraciones de BD** (`scripts/migrations`, `docs/migration`, `MigrationInterface` de TypeORM, Sequelize/Knex): `up` sin error con datos reales, `down` limpio, integridad, re-ejecución, índices que no bloqueen.
10. **Consumidores** (cambio de backend): `grep -rl` de la ruta o módulo en `vivook-angular/src`, `mobile-canvas/src`, `testrn79/src`, `vivook-mas/src`. Por consumidor: pantalla, service y **a qué backend llama** (`environment.apiURL` = Node legacy, `environment.apiURLNest` = Nest). Endpoint migrado ya consumido = regresión obligatoria de esa pantalla; endpoint sin consumidor = solo API, decirlo.
11. **Plan automático previo**: si el ticket ya tiene un comentario "Plan de QA" de Auto-QA, leerlo y decir en qué cambia el propio.
12. **Tests del repo**: correrlos en local cuando aporten (Nest `npm run test:e2e` con `.env.test` copiado de `.env.test.example`; Angular `npx ng test --watch=false --browsers=ChromeHeadless --include=<spec>`). La falta de test automatizado no bloquea por sí sola ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).
13. **Antes/después medido**: para rendimiento o SEO, worktrees del commit base y del merge, y Lighthouse local de ambos con capturas lado a lado (AGSVK-5936, 2026). ‹historical · mem-qa-review/seo-northstar-qa-herramientas.md · 2026-12-04›

## Skill `test-plan` (checklist pre-PR para el dev)

Genera un checklist **manual** a partir del diff, el ticket y el repo; no escribe tests. Uso: desde el repo, `/test-plan de la rama <rama> el ticket dice: <criterios>`. Salida: `test-plan-<YYYYMMDD-HHMM>.md` en la raíz (timestamp para no sobrescribir; fecha real en `Generado:` y en el pie). Reglas: la plantilla es un piso; una subsección por unidad (endpoint/componente/pantalla) con **todos** sus casos dentro, en tabla `# | Qué probar (acción) | Qué debe pasar`, sin columna de resultado ni iconos; bloque "Transversal" para lo idéntico en todos (401, aislamiento); contextos de prueba dicen **qué** condo/rol/IDs usar, no cómo autenticarse; secciones de E2E en la app solo si hay consumidores y de BD solo si hay migraciones de schema; casos no verificables a mano (job, webhook) se señalan con cómo simularlos; diff vacío = no se genera plan. Plantilla en la fuente `skill-test-plan/template.md` (encabezado repo/tipo/base/commits/ticket/migración, qué hace, contextos, precondiciones, aceptación, transversal, endpoints, E2E web/móvil, nota de cobertura, migración de BD, regresión, evidencia).

## Cómo evitar escribir en producción

La lectura de código no escribe. Ejecutar tests e2e del repo solo con `.env.test` local; nunca con el `.env` que apunta a la base real. Worktrees en el scratchpad; nunca commitear ni empujar a repos de Vivook.

## Evidencia

Ruta y línea (o permalink al SHA del head) de cada afirmación sobre el código; lista de archivos del PR revisados y no revisados; consumidores encontrados con su backend; salida de los tests corridos. Así una afirmación puede subir a `verified-code`.

## Límites conocidos

- Lo inferido del código es `inferred` hasta ejecutarlo.
- `search/code` de GitHub solo indexa la rama por defecto.
- El código no muestra configuración del condominio (moneda, idioma, módulos activos).
