---
id: strat-playwright-web-guias-usuario
title: Guías de usuario con capturas reales (skill guias-usuario del framework Vivook-QA)
category: test-strategy
projects: [web-angular, legacy-php-mithril]
tags: [guias-usuario, playwright, capturas, html, documentacion]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/guias-usuario/SKILL.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [strat-playwright-web-framework, strat-playwright-web-gotchas]
---

# Guías de usuario con capturas reales

Sistema propio del framework que reemplaza a Scribe: HTML con capturas reales tomadas por Playwright y redacción, plantilla "Vivook Design System". No es QA de un ticket, pero usa la misma infraestructura y las mismas reglas de escritura.

## Piezas (ya existen, no recrear)

- `scripts/guias/_template.html`: colores `--v-blue`/`--v-dark`, tipografías Plus Jakarta Sans / DM Sans / JetBrains Mono. **Tema único claro**, sin `prefers-color-scheme: dark` (ya causó un bug de contraste; no reintroducirlo sin probar con el SO en oscuro).
- `scripts/guias/_helpers.ts`: interacciones Angular Material + ag-Grid ([gotchas](gotchas-y-selectores.md#helpers-de-scriptsguias_helpersts)).
- `scripts/guias/_builder.js`: `node scripts/guias/_builder.js <manifest.json> <salida.html>`; referencia imágenes por ruta relativa, nunca base64.
- Una carpeta por guía `scripts/guias/<guia>/` con `01-capturar.ts` (y `02-editar-eliminar.ts`), `manifest.json` y capturas. Salida `reports/guias/<guia>.html` + carpeta de capturas homónima.
- Guías existentes (referencia de formato): `convenios-pago`, `ingresos-estado-cuenta`, `adeudos-estado-cuenta`, `penalidades-estado-cuenta`, `descuentos-estado-cuenta`.

## Convención

Una guía por **tipo de movimiento/módulo** con secciones internas `1. Capturar`, `2. Editar`, `3. Eliminar` (decisión del 2026-08-11; plantilla: `ingresos-estado-cuenta/manifest.json`). Nombre en kebab-case: `<tipo>-estado-cuenta` dentro de Estado de Cuenta; si no, el nombre del módulo.

## Procedimiento

1. Confirmar módulo y alcance (por defecto Capturar + Editar + Eliminar si existen).
2. Buscar selectores validados: `test/kronos/*.spec.ts`, notas previas, `_helpers.ts`.
3. **Confirmar con una persona antes de cualquier acción real en producción**, siempre, aunque haya precedente. Con confirmación: monto mínimo (típicamente $1), marcar el registro `[PRUEBA QA] Guía de usuario — <descripción>`, reutilizarlo para Editar y cerrarlo con Eliminar.
4. Script de captura con sesión cacheada de `test/.auth/` (Playwright, no navegador en vivo), capturas `fullPage` con prefijo numérico (`00-`, `01-`…; el builder no reordena), y log de status/body de la respuesta relevante.
5. `manifest.json`: por paso `badge` ("PASO N DE M"), `title`, `text`, `img` (sin extensión), `extra` opcional (`<span class="tag tag--blue|green|orange|red">`, `<div class="callout">`); cada sección puede cerrar con `result`.
6. Build y revisión: abrir el `.html` local; imágenes cargan, sin HTML roto, tamaño del orden de 15–20 KB sin imágenes (si pesa MB, se coló base64).

Reglas fijas: entregable `.html` en el repo (no artefacto web), imágenes sueltas por ruta relativa, tema claro, preguntar antes de escribir, una guía por tipo, y documentar la UI tal como se ve (incluido un typo real). Un bug real encontrado se documenta como nota y se reporta aparte tras contrastar con legacy y con aprobación ([regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).
