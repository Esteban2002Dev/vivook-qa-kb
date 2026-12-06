---
id: strat-playwright-web-protocolos
title: Protocolos del framework Vivook-QA (KRONOS, GODIN, NEMESIS, Maullido Feroz, Juego de Gemelas, Bola de Nieve)
category: test-strategy
projects: [web-angular, backend-nest, backend-node]
tags: [kronos, godin, nemesis, maullido-feroz, juego-de-gemelas, bola-de-nieve, supabase, protocolos]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/KRONOS.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/PLAYBOOK.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/protocolos.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [strat-playwright-web-framework, strat-api]
---

# Protocolos del framework Vivook-QA

Rutinas con nombre propio, más allá de la suite de regresión. Comandos en PowerShell desde la raíz del repo.

```
KRONOS ──scoutea──> GODIN ──escribe ACs──> NEMESIS ──ejecuta y reporta──┐
   └──────────────────────────── catálogo (Supabase) ───────────────────┘
MAULLIDO FEROZ ──snapshot de endpoints──> JUEGO DE GEMELAS (A vs B)
BOLA DE NIEVE ── datos a escala (independiente)
```

## Cadena de prerequisitos

KRONOS + GODIN (siempre primero en un módulo nuevo) → Maullido Feroz (requiere `page` en Supabase) → Juego de Gemelas (requiere runs de MF en ambos ambientes) → NEMESIS (requiere ACs de GODIN y ambos ambientes accesibles). Si se pide un protocolo sin prerequisitos, se corre la cadena completa en orden.

Flujo completo para validar un PR: Juego de Gemelas (¿cambió el contrato?) → NEMESIS (¿se rompió una función visible?). Si ambos pasan, el PR es seguro para merge según la fuente; en QA de tickets el veredicto sigue las [reglas QA](../../00-reglas-qa/criterios-y-veredictos.md).

## KRONOS — reconocimiento de un módulo

```powershell
$env:KRONOS_TARGET_URL = "https://webapp.vivook.com/2025/condominio/<modulo>"
$env:KRONOS_MODULE_NAME = "<modulo>"
npm run kronos   # o: npx playwright test test/kronos/kronos.spec.ts --reporter=list
```

| Fase | Actor | Qué hace |
|---|---|---|
| 0 Context load | spec | Consulta qué se sabe del módulo en Supabase |
| 1 Scout | Playwright | Navega, intercepta red, screenshots |
| 2 DOM capture | Playwright | Botones, formularios, tablas, navegación |
| 3 Supabase save | spec | `pages`, `endpoints`, `scrape_results`, `protocol_runs` |
| 4 Raw save | spec | JSON crudo en `reports/kronos/<modulo>-raw-<fecha>.json` |
| 5–6 GODIN | modelo + script | Reglas, ACs, hallazgos → Supabase |
| 7 Tests | modelo | `test/kronos/<modulo>-tests.spec.ts` |
| 8 Reporte | modelo | `reports/kronos/<modulo>-<fecha>.md` |

Imprime el `page_id` al terminar (se usa en GODIN). Screenshots en `reports/kronos/screenshots/<modulo>-full-<fecha>.png`. Cobertura reportada: Angular 38/38, PHP 21/21, Mithril 13/14 (falta *Pagos en Línea*, confirmado inactivo) con perfil admin. Pendiente de diseño: scout multi-rol y flujos CRUD completos.

Re-análisis: corregir el scout, re-scoutear y re-analizar; `persistir` siempre **sobrescribe** (borra filas previas del `page_id`).

## GODIN — reglas y criterios

Híbrido: script arma contexto, un modelo analiza, otro script persiste reglas de negocio, ACs en Gherkin y hallazgos.

```powershell
$env:GODIN_MODULE_NAME = "<modulo>"      # o GODIN_PAGE_ID
$env:GODIN_USER_ROLE = "residente"        # admin por defecto
npm run godin
npm run godin:persistir -- "<page_id>" "reports/godin/<modulo>[-residente]-analysis.json"
```

El análisis por rol sobrescribe el anterior: guardar el JSON previo si se necesitan ambos.

## NEMESIS — regresión funcional

Ejecuta como tests los ACs de GODIN y devuelve `covered` / `failed` / `skipped` (`pending` = escrito sin ejecutar) a `acceptance_criteria`. Reporter `nemesis-supabase-reporter.ts`, que se anula con `--reporter=list`. Alta de módulo: KRONOS+GODIN → pedir el spec → `test/kronos/<modulo>-tests.spec.ts` → `npm run catalog:backfill-scripts` → correr y verificar.

Ejemplo de suite generada (Comunicación, 9–10 tests): carga del listado del año, botón Nuevo Post habilitado para admin, navegación por año, formulario con TinyMCE, menú de opciones del post, endpoint `/comunicacion/hello` (secciones, usuario, condo; admin no moroso; secciones activas con `SectStatus A`; `porAprobar` como array), campo de búsqueda. El flujo `comunicacion-post.spec.ts` valida `POST /secciones-disponibles` (201), `POST /condo-torres-notIn` (200), `GET /users/at-condos` (200), `POST /v2/users/new-post`, `GET /secciones/posts-summary` (200) y **crea un post real**.

## Maullido Feroz — scanner de endpoints

Navega módulos, intercepta todas las llamadas y sincroniza: endpoints nuevos, cambios de contrato (fingerprint de claves de respuesta), `last_seen`.

```powershell
npx ts-node --project tsconfig.json scripts/maullido-feroz/<modulo>.ts            # producción
$env:MF_TARGET_URL = "https://<pr-url>/condominio/<ruta>"; npx ts-node --project tsconfig.json scripts/maullido-feroz/<modulo>.ts
```

Módulos con script: Comunicación (carga ~7 ep, formulario Nuevo Post ~4, detalle ~1), Datos Generales (carga ~4, selector de país, zona horaria), Encuestas. Módulo nuevo: copiar el patrón (`PROD_URL`, `MODULE_NAME`, `navegarXxx()`).

Salida: `✨ NUEVO`, `⚡ MODIFICADO`, `✓ SIN CAMBIO`. Las primeras 2–3 corridas de un módulo pueden dar MODIFICADO mientras se fija el baseline. Tablas: `endpoints`, `endpoint_changelog`, `protocol_run_endpoints`, `protocol_runs`.

**Gotcha:** cuando no logra describir el cuerpo lo resume como `object:{length,sample,type}`, y eso oscila entre corridas (barrido 2026-09-11: `--ads/get/active/:id` y `--financiero/.../payments/get` en sentidos opuestos). Un diff con `{length,sample,type}` en cualquier lado es ruido: comparar los cuerpos reales. Valen los NUEVO (sobre todo cuando el host pasa de `api-vvk` a `api-nst`: es una migración) y los MODIFICADO que nombran campos (p. ej. `--stripe/v1/config` al ganar `defaultPaymentGateway`). Así se detectó que endpoints marcados como migrados seguían respondiendo desde legacy.

## Juego de Gemelas — comparar dos ambientes

Fase API (requiere MF en ambos):

```powershell
$env:MF_MODULE_A = "comunicacion"; $env:MF_MODULE_B = "comunicacion-pr848"
npx ts-node --project tsconfig.json scripts/juego-de-gemelas/comparar.ts
# o por run: $env:MF_RUN_A = "<uuid-prod>"; $env:MF_RUN_B = "<uuid-pr>"
```

Lectura: `✅ Sin diferencias`; `⚠️ Solo en A` (falta en el PR: funcionalidad bloqueada); `✨ Solo en B` (nuevo); `⚡ Modificado` (misma URL, otro contrato).

Fase visual (baseline de producción ya tomado; 29 páginas Angular):

```powershell
$env:VIVOOK_BASE_URL = "https://<pr-url>"; npx ts-node scripts/visual-baseline/capture-baseline.ts
npx ts-node --project tsconfig.json scripts/juego-de-gemelas/comparar-visual.ts
```

Lectura: `ℹ️ INFO` (fuente o color: esperado en renovación), `⚠️ WARN` (botones/formularios/headings con diferencia > 2), `❌ FAIL` (elementos o página ausentes). Capturas en `reports/visual-baseline/`. Resultados en `protocol_runs` (`juego_de_gemelas`) y `visual_baselines`.

## Bola de Nieve — datos a escala

Escala un flujo ya validado a varios condominios de prueba, sin re-validar endpoints. Scripts en `scripts/bola-de-nieve/` con config en `_config.ts`; cada corrida escribe en `reports/bdn-log.json` (fecha, acción, prefijo, condos con resultado, resumen, estado, config): leerlo al iniciar sesión.

| Acción | Script | Nota |
|---|---|---|
| Crear posts | `crear-posts.ts` | `POSTS_POR_CONDO`, `NOTIFICACION` (Normal/Urgente/No enviar), `MENSAJE`, `CONDOS`; un navegador por condo; prefijo `[BDN]` |
| Eliminar posts | `eliminar-posts.ts` | `PREFIJO_A_ELIMINAR`, `MAX_POR_CONDO` (límite de seguridad 20); `⋮` → Borrar → "¿Está seguro?" → OK → `DELETE …/comunicacion/post/{id}` 200. Las entradas "POST - [BDN]…" que quedan son notificaciones push, no posts |
| Crear tickets / recorridos | `crear-tickets.ts`, `crear-recorridos.ts` | prefijo `[BDN]` |
| Crear encuestas | `crear-encuestas.ts` | 3 encuestas, todos los tipos; `withOptionImages: false` por bug pendiente |
| Editar encuestas | `editar-encuestas.ts` | captura `POST edit-poll 201`; busca `[bdn]` en minúsculas (la app pone el título en minúsculas en el DOM) |
| Estado de cuenta masivo | `enviar-estado-cuenta-masivo.ts` | **Envía correos reales a residentes reales.** No usar en QA de tickets ([seguridad](../../00-reglas-qa/seguridad-y-restricciones.md)) |

Todo escribe en la base de producción: solo con confirmación humana y en condominios de prueba.

## Catálogo Supabase

Tablas: `pages`, `scrape_results`, `endpoints` (método, URL, `api_server` nest/legacy, `consulted_at`, `first_seen`/`last_seen`), `screenshots`, `business_rules`, `acceptance_criteria`, `scripts`, `protocol_runs`, `endpoint_changelog`, `protocol_run_endpoints`, `visual_baselines` (fuente, colores, conteos, `screenshot_path`, `env`), `migration_tracker` (tracker Node→Nest, ver [comparar endpoints](../api/comparar-endpoints-migracion.md)). DDL en `scripts/kronos/migrate.sql`.

Capa gratuita: se suspende tras unos días sin actividad (pasó tres veces). `ENOTFOUND` en el host de la base = suspendida; se reactiva desde su panel sin pérdida. La suite `pr-smoke` no depende de él por diseño. Las URLs de previews son efímeras: no persistirlas en el catálogo.

## Contradicciones

Ver [framework](framework-vivook-qa.md#contradicciones): estado de NEMESIS (pendiente en `KRONOS.md`, activo en `PLAYBOOK.md`) y número de specs (36 vs 132).
