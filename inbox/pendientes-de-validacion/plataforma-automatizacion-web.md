---
id: inbox-plataforma-automatizacion-web
title: Automatización web de Vivook (selectores, gotchas y protocolos) — para absorber en 50-estrategias-prueba
category: inbox
projects: [web-angular, legacy-php-mithril]
tags: [playwright, selectores, gotchas, kronos, automatizacion]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-login.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-comunicacion.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-tickets.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/KRONOS.md
documented_at: 2026-10-22
verified_at: null
confidence: historical
status: requires-validation
sensitivity: internal
related: [plat-servicios-e-integraciones, plat-arquitectura-general]
---

# Automatización web — material para la parte `estrategias`

Material de las fuentes de la parte plataforma que pertenece a [../../50-estrategias-prueba/playwright-web/README.md](../../50-estrategias-prueba/playwright-web/README.md). Se deja aquí para no duplicar ni perderlo; la parte `estrategias` (o una revisión posterior) debe absorberlo y marcarlo. Fecha de las fuentes: copia del repo `Vivook-QA` del 2026-10-22 (algunos datos de mayo de 2026). Selectores frágiles: validar antes de usar.

## Suite `Vivook-QA`

- `npm ci`, `npx playwright install chromium`; suite completa `npx playwright test test/kronos/`; suite PR-safe (~85 validaciones, solo rutas SPA) con `VIVOOK_BASE_URL=https://<preview>/2025 npx playwright test --config=playwright.pr.config.ts`.
- Sesiones cacheadas en `test/.auth/*.json` (gitignored); `global-setup` hace login una vez y los specs reusan el `storageState` (válido ~1 h). Credenciales en `test/fixtures/users.json` (gitignored) y como secret en CI; nunca en un spec. Con ts-node, `require('.../fixtures/users')` sin extensión resuelve al `.json`: poner la extensión.
- Convenciones: Conventional Commits; un spec por módulo en `test/kronos/<modulo>-tests.spec.ts` (el sufijo `-tests` marca los specs que sincronizan resultados al catálogo); los AC verifican contrato y estructura, no texto exacto; datos con prefijo `[PRUEBA QA]`; scripts de un ticket en `scripts/<ticket>/` (desechables). Las reglas de operación del repo están en `docs/practicas-de-trabajo.md` (no incluido en el respaldo de esta parte). Reportes y evidencias de auditorías no viven en el repo. Al 2026-10-22 el repo no estaba configurado localmente (sin `node_modules`, `.env` ni `users.json`).
- La suite de PR no cubre los módulos PHP con URL fija a producción.

## Protocolos

| Protocolo | Qué hace | Estado (fuente) |
|---|---|---|
| KRONOS | Scout de un módulo: navega, intercepta red, screenshots, captura DOM, guarda en Supabase y en `reports/kronos/` | Activo |
| GODIN | Extrae reglas de negocio, AC y hallazgos de lo que capturó KRONOS; puede correr por rol (`GODIN_USER_ROLE=residente`); `npm run godin`, `npm run godin:persistir -- <page_id> <json>` | Activo |
| NEMESIS | Regresión (132 specs según CLAUDE.md); compara visualmente prod vs PR | "Pendiente" según KRONOS.md (contradicción interna del repo) |
| Maullido Feroz | Scanner de endpoints por módulo; detecta cambios de contrato | Activo |
| Juego de Gemelas | Diff de dos snapshots de Maullido Feroz (ambiente A vs B) | Activo |
| Bola de Nieve | Datos de prueba a escala en varios condos | Activo |

KRONOS: `KRONOS_TARGET_URL` y `KRONOS_MODULE_NAME` + `npx playwright test test/kronos/kronos.spec.ts`; fases 0 (contexto Supabase) a 8 (reporte `reports/kronos/[module]-[fecha].md`). Tablas Supabase en [../../10-plataforma/servicios-e-integraciones.md](../../10-plataforma/servicios-e-integraciones.md).

## Gotchas de Angular / Material / ag-Grid

- `locator.fill()` deja el control `pristine`: siempre `press('Tab')` después.
- `mat-select`: usar `getByRole('option')` (el CDK overlay pre-renderiza opciones de todos los selects); en headless `isVisible()` y `getBoundingClientRect()` mienten en el overlay.
- `mat-icon` es `aria-hidden`: `page.locator('mat-icon').filter({ hasText: 'more_vert' })`; con overlay, disparar el click desde `page.evaluate()`.
- ag-Grid virtualiza columnas: scroll a 0, leer, scroll a 99999, leer y unir `col-id`; `scrollLeft` persiste en localStorage. En recorridos-supervisor el body del grid colapsa a 0px en headless: asertar sobre `col-id` del header.
- Cell renderers custom: la columna de foto es un SVG con `title="Ver imágenes"`.
- TinyMCE registra sus `[role="menuitem"]`: escopar a `.mat-mdc-menu-panel [role="menuitem"]`.
- `/condominio/comunicacion` abre un `mat-dialog-container.ann-html-scope` después del init: esperar a Angular, luego `Escape`, luego esperar backdrop `hidden`.
- `networkidle` cuelga en varios módulos: `domcontentloaded` + espera explícita.
- Módulos PHP desde contexto Angular redirigen a login: skip guard por URL final.

## Login

Selectores: Email `#mat-input-0`, Password `#mat-input-1`, botón `button:has-text("Log in")`, diálogo `[role="dialog"]`, búsqueda `[role="dialog"] input`, confirmar `button:has-text("Ingresar")` (last). reCAPTCHA invisible bloquea el click: enviar con `press('Enter')` sobre el password tras `networkidle` + 1 s. Tests de login: `test.use({ storageState: { cookies: [], origins: [] } })`. Multi-perfil: patrón `loginIfNeeded` (login headed por reCAPTCHA, guarda `storageState` por correo y perfil, reusa si tiene menos de 1 h; luego headless); importar `chromium` de `playwright`, no de `@playwright/test` (Playwright 1.59/1.60). El `global-setup` cubre solo el perfil admin principal.

## Comunicación (nuevo post)

URL `/2025/condominio/comunicacion`. Pasos: Nuevo Post → título (`[placeholder="Ej: Notificación a todos los usuarios"]`) → sección (`mat-form-field:has(mat-label:text("Sección")) mat-select`, no `#mat-select-N`) → descripción TinyMCE (último `.tox-edit-area__iframe`, click en body + Ctrl+A + `keyboard.type`; `setContent()` no fue confiable) → adjunto `input#files` con `setInputFiles` → `Agregar post` (esperar `waitForResponse` de `new-post`). Tipo de notificación: primer radio group índice 0 Normal, 1 Urgente, 2 No enviar; segundo grupo = tono del correo. Escopar a `mat-dialog-container.mdc-dialog--open`. Menú del post: `button:has([data-mat-icon-name="more_vert"])`; eliminar por `menuitem` /eliminar|borrar|delete/ y confirmar `OK`. Aprobación por sección: post queda "Sin aprobar" si la sección la requiere (configuración por sección; hallazgo UX: no se avisa antes). Paginación `Next page` no siempre navega: el borrado masivo es idempotente, re-ejecutar (`test/delete-bulk-posts-masivos.spec.ts`).

## Tickets

URL `/2025/condominio/comunicacion/tickets-administrador/<condoId>` (la fuente usa 454910 "Las Nuevas Vegas - 04"). Nuevo Ticket → título `#mat-input-1` → descripción Quill `.ql-editor` → `Agregar ticket`. Sin flujo de aprobación. `networkidle` + 3 s para el listado.
