---
id: strat-playwright-web-gotchas
title: Gotchas de Playwright en Vivook y selectores validados por módulo
category: test-strategy
projects: [web-angular, legacy-php-mithril, backend-nest]
tags: [playwright, selectores, angular-material, ag-grid, tinymce, quill, login, comunicacion, tickets]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: sección Gotchas
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-login.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-comunicacion.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-tickets.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-endpoints.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/guias-usuario/SKILL.md
    note: helpers reutilizables de _helpers.ts
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/plataforma.md
    note: acceso a módulos PHP desde Playwright
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [strat-playwright-web, strat-playwright-web-framework, strat-playwright-web-guias-usuario]
---

# Gotchas y selectores validados

Cada gotcha costó al menos una sesión de depuración a alguien. Los selectores son los confirmados por el framework; antes de escribir uno nuevo, buscar en `test/` y en `scripts/guias/_helpers.ts`.

## Gotchas de la webapp Angular

| Gotcha | Qué hacer |
|---|---|
| `locator.fill()` deja el control *pristine*: el submit parece habilitado y no dispara nada | Siempre `await input.press('Tab')` después de `fill()` (o `type` + `Tab` para disparar `blur`) |
| `mat-select`: Material pre-renderiza opciones de **todos** los selects en el overlay CDK (cerrados con `aria-hidden`) | `getByRole('option')`, no `locator('mat-option').nth(n)`. En headless, `isVisible()` y `getBoundingClientRect()` mienten sobre el overlay |
| `mat-icon` emite `aria-hidden="true"`: `getByRole('img', {name:'more_vert'})` = 0 | `page.locator('mat-icon').filter({ hasText: 'more_vert' })`; con overlay de por medio, click desde `page.evaluate()` (`.click()` espera los 120 s del timeout) |
| ag-Grid virtualiza columnas: fuera del viewport no existen en el DOM | Dos pasadas: `scrollLeft` 0, leer `.ag-header-cell`; 99999, leer; unir `col-id`. ag-Grid guarda `scrollLeft` en `localStorage`: el `scrollHoriz(0)` explícito no es opcional |
| ag-Grid virtualiza filas | Hacer scroll hasta encontrar el texto (`buscarFilaConScroll`) |
| En algunos módulos (Recorridos del Supervisor) el body del grid colapsa a 0 px en headless y `.ag-row` no aparece aunque el API traiga datos | Aseverar sobre los `col-id` del header |
| Cell renderers custom: la columna de foto es un SVG inline con `title="Ver imágenes"`, no `mat-icon`; íconos de acción son `<button title="Editar"|"Ver">` | Inspeccionar el `innerHTML` real de la celda antes de escribir el selector |
| TinyMCE registra sus propios `[role="menuitem"]` (File, Edit, View…) en cada post | Escopar a `.mat-mdc-menu-panel [role="menuitem"]` |
| En previews puede faltar `license_key` de TinyMCE ("evaluation mode"): más lento y elementos condicionales no aparecen | Buscar el warning en consola antes de declarar fallo de UI |
| `/condominio/comunicacion` abre un `mat-dialog-container.ann-html-scope` **después** del init, con backdrop que intercepta clics | Esperar a Angular → `Escape` → esperar backdrop `hidden`. En otro orden no funciona |
| `networkidle` cuelga en varios módulos (conexiones abiertas) | `{ waitUntil: 'domcontentloaded' }` + espera explícita (`waitForResponse` del endpoint) |
| Módulos PHP desde contexto Angular redirigen a login (la sesión PHP es otra; `storageState` no la crea) | Skip guard por URL final, no aserción dura. Para alcanzarlos, visitar antes el login de `vvk-2020` con credenciales |
| IDs dinámicos (`#mat-select-N`, iframes de TinyMCE por timestamp) | Anclar en `mat-label`, placeholder o rol; scopear al diálogo abierto `mat-dialog-container.mdc-dialog--open` |
| Fecha inline en celda ag-Grid | Doble clic → ícono calendario → clic en el día vía `evaluate` (el mini-calendario no usa `.mat-calendar-body-*`) → botón "Close calendar"; **nunca Escape** (cancela la edición) |
| Checkbox de fila ag-Grid: el wrapper intercepta el clic | Clic forzado sobre el `input`; verificar selección con `aria-selected` de la fila, no `.checked` |
| Permisos: el panel que ve un rol no refleja lo que alcanza | Probar por URL directa |

## Descubrir rutas en NestJS

Un 404 cuyo body dice `"Cannot GET/POST"` = ruta no registrada. Un 404 o 403 **sin** ese texto = el handler existe y responde. No truncar el body: el `"Cannot GET"` va al final del JSON de error. Útil también en [API](../api/README.md).

## Helpers de `scripts/guias/_helpers.ts`

`seleccionarMatSelect(page, select, texto, exact?)` (opciones en `.cdk-overlay-container`), `marcarCheckboxAgGrid(row)`, `filaEstaSeleccionada(row)`, `asignarFechaCeldaAgGrid(page, row, diaDelMes)`, `elegirFechaDatepicker(page, container, offsetDias)` (datepicker estándar de wizards y Capturar pago), `buscarFilaConScroll(page, texto, maxIntentos?)`, `clickIconoPorTitle(row, title)`.

## Login (`/2025/sessions/signin`)

| Elemento | Selector |
|---|---|
| Email | `#mat-input-0` |
| Password | `#mat-input-1` |
| Botón | `button:has-text("Log in")` (deshabilitado si falta un campo o el email es inválido) |
| Diálogo de condominio | `[role="dialog"]`, input `[role="dialog"] input`, confirmar `button:has-text("Ingresar")` (último) |

Comportamiento observado: no hay `mat-error` para vacíos o formato inválido (solo se deshabilita el botón); con credenciales incorrectas vuelve a `/signin` sin mensaje (hallazgo UX de prioridad alta en la fuente). reCAPTCHA invisible en producción: el login automatizado lo evita reutilizando `storageState` del global setup; si aparece, lo resuelve una persona. Tests de login: `test.use({ storageState: { cookies: [], origins: [] } })`.

## Comunicación — Nuevo Post (`/2025/condominio/comunicacion`)

Flujo: Nuevo Post → título → sección → descripción (TinyMCE) → Agregar post → verificar en lista.

| Elemento | Selector |
|---|---|
| Nuevo post | `getByRole('button', { name: 'Nuevo Post' })` |
| Título | `[placeholder="Ej: Notificación a todos los usuarios"]` |
| Tipo de notificación (1er radio group: 0 Normal, 1 Urgente, 2 No enviar) | `dialog.locator('mat-radio-group').first().locator('mat-radio-button').nth(i)` |
| Tono del email (2º radio group: Formal / Amigable / Urgente) | independiente del primero |
| Sección | `mat-form-field:has(mat-label:text("Sección")) mat-select` |
| Editor | `dialog.frameLocator('.tox-edit-area__iframe')`; el del formulario es el **último** de la página |
| Adjuntar | `dialog.locator('input#files')` con `setInputFiles(path)` |
| Enviar | `dialog.getByRole('button', { name: 'Agregar post' })` |
| Menú del post | `button:has([data-mat-icon-name="more_vert"]), button mat-icon:text("more_vert")` |
| Eliminar / confirmar | `getByRole('menuitem', { name: /eliminar|borrar|delete/i })` → `getByRole('button', { name: 'OK' })` |

Escribir en TinyMCE: clic en el `body` del iframe + `Control+A` + `keyboard.type()`; `tinymce.editors[last].setContent()` no fue confiable. Esperar `waitForResponse(r => r.url().includes('new-post'))`. Algunas secciones requieren aprobación (configuración por sección): el post queda "Sin aprobar". Paginación `button[aria-label="Next page"]` no siempre navega: el borrado masivo es idempotente y se re-ejecuta.

## Tickets (`/2025/condominio/comunicacion/tickets-administrador/<condoId>`)

Flujo: Nuevo Ticket → título `#mat-input-1` (placeholder "Título del ticket") → descripción `.ql-editor` (Quill, no TinyMCE) → `getByRole('button', { name: 'Agregar ticket' })`. Los tickets aparecen sin flujo de aprobación. La fuente usa `networkidle` + 3 s para el listado; preferir `domcontentloaded` + espera de respuesta.

## Endpoints observados por flujo (captura del 2026-05-09)

| Flujo | Endpoints |
|---|---|
| Login | `POST api-nst/api/v2/auth/login`, `POST api-nst/api/v1/auth/login-condo`, `GET api-nst/comunicacion/hello` |
| Ticket | `GET api-nst/--tareas/form-options`, `GET api-nst/api/--tareas/v3/users/tasks`, `POST api-nst/api/--tareas/v2/users/new-task` |
| Post | `GET api-vvk/api/--comunicacion/secciones/posts-summary`, `POST api-nst/comunicacion/secciones-disponibles`, `GET api-nst/ai/status`, `POST api-nst/comunicacion/v2/users/new-post` |

Posts mezclan backends (listado en legacy, creación en Nest). Adjuntos e imágenes salen de S3 (`uploads.vivook.com`) con URLs firmadas de corta duración. Mapa vigente de endpoints por proyecto: [backend-nest](../../20-proyectos/backend-nest/README.md), [backend-node](../../20-proyectos/backend-node/README.md).
