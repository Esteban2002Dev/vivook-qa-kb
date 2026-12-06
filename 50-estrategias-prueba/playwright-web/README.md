---
id: strat-playwright-web
title: Estrategia PLAYWRIGHT — pruebas web automatizadas y en navegador
category: test-strategy
projects: [web-angular, legacy-php-mithril, marketing-seo]
tags: [playwright, navegador, web, angular, mithril, e2e, estrategia]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: plataforma bajo prueba, gotchas, método, convenciones del framework Vivook-QA
  - type: repo-doc
    reference: repo-vivook-qa-docs/README.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/ONBOARDING.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
  - type: memory
    reference: mem-qa-review/posthog-captura-en-navegador.md
  - type: memory
    reference: mem-qa-review/responsive-con-iframe-mismo-origen.md
  - type: memory
    reference: mem-qa-review/angular-local-contra-backends-test.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: captura de body XHR sin enviarlo
documented_at: 2026-12-03
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [strat-playwright-web-framework, strat-playwright-web-protocolos, strat-playwright-web-gotchas, strat-playwright-web-tecnicas-navegador, strat-playwright-web-guias-usuario, strat-api, strat-manual]
---

# Estrategia PLAYWRIGHT (web)

Ejecutor: **PLAYWRIGHT**. Cubre dos formas de probar la web de Vivook desde un navegador:

1. **Suite automatizada** del framework Vivook-QA (Playwright + TypeScript), para regresión, matrices de casos y protocolos de exploración. Detalle en [framework-vivook-qa.md](framework-vivook-qa.md) y [protocolos.md](protocolos.md).
2. **Navegador en vivo instrumentado** (navegador integrado o Chrome con sesión de la persona operadora), para un ticket concreto: leer eventos de analítica, simular anchos de pantalla, capturar lo que una pantalla enviaría sin enviarlo, probar un front local. Detalle en [tecnicas-en-navegador.md](tecnicas-en-navegador.md).

## Cuándo usarla

| Situación | Usar | Notas |
|---|---|---|
| El ticket cambia una pantalla de webapp Angular (`/2025`), Mithril (`vvk-2020`) o PHP | PLAYWRIGHT | Si además produce algo que una persona ve, la ✅ visual la da una persona (ver [revisión humana](../../00-reglas-qa/evidencias-y-reportes.md)). |
| Regresión de módulos ya cubiertos por specs NEMESIS | PLAYWRIGHT (suite) | `npx playwright test test/kronos/<modulo>-tests.spec.ts`. |
| Matrices repetitivas (montos, fechas, roles) | PLAYWRIGHT (suite) | Playwright con sesión cacheada corre matrices reproducibles sin supervisión. |
| Eventos PostHog / GA4 / Pixel de la web | PLAYWRIGHT (navegador en vivo) | Hook a `Blob` ([técnica](tecnicas-en-navegador.md#eventos-posthog-sin-acceso-a-posthog)). Épica de marketing: [AGSVK-5154](../../40-epicas/agsvk-5154-marketing-northstar.md). |
| Responsive / zoom con la ventana maximizada | PLAYWRIGHT (navegador en vivo) | iframe del mismo origen ([técnica](tecnicas-en-navegador.md#responsive-y-zoom-con-iframe-del-mismo-origen)). |
| PR de `vivook-angular` que aún no está en `testing/frontend` | PLAYWRIGHT + front local | `ng serve` con proxy a backends de test ([técnica](tecnicas-en-navegador.md#angular-local-contra-backends-de-test)). |
| El cambio es solo de endpoint, sin pantalla que lo consuma | [API](../api/README.md) | Si la pantalla sigue llamando a legacy (`environment.apiURL`), el fix de Nest no se ve desde la UI. |
| Leer el diff, tests del PR, consumidores | [CODE_REVIEW](../code-review/README.md) | Complementa; no sustituye ejecutar. |
| Correo, PDF, Excel, SEO | [MANUAL](../manual/README.md) | Con apoyo de esta estrategia para disparar el flujo. |

## Precondiciones

- Saber **qué superficie abre el menú de verdad**. Que una pantalla exista en Angular no significa que sea la que usan los administradores (caso Estado de Cuenta: el menú abre Mithril `#!/estado-cta`, la Angular `estado-cuenta-nuevo` existe pero no está enlazada). Ver [arquitectura general](../../10-plataforma/arquitectura-general.md) y [web-angular](../../20-proyectos/web-angular/README.md). ‹documented · repo-vivook-qa-docs/CLAUDE.md · 2026-10-22›
- Saber a qué ambiente y a qué base apunta lo que se prueba ([ambientes](../../10-plataforma/ambientes.md), [entornos autorizados](../../60-datos-qa/entornos-autorizados.md)). Todas las fuentes coinciden en que la base de lo que se prueba en web (preview o test) es la de producción.
- Cuenta y condominio de prueba adecuados ([fixtures](../../60-datos-qa/fixtures-publicables.md)); credenciales fuera de cualquier spec o documento.
- Para la suite: `npm ci`, `npx playwright install chromium`, `.env` y `test/fixtures/users.json` entregados por quien administra el framework ([framework](framework-vivook-qa.md#instalación)).

## Procedimiento

1. **Ubicar superficie y backend.** Confirmar ruta del menú, framework y si los servicios del front llaman a legacy (`api-vvk`) o Nest (`api-nst` / `api-test`).
2. **Buscar antes de implementar.** `grep -r "<modulo>\|<flujo>" test/ scripts/`: `test/` es la fuente de selectores validados, `scripts/` la de flujos operativos. Se perdió una sesión reimplementando un borrado masivo que ya existía. ‹documented · repo-vivook-qa-docs/docs/practicas-de-trabajo.md›
3. **Clasificar cada caso como Lee / Escribe** y, si escribe, qué crea y quién lo ve (ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
4. **Ejecutar lo que solo lee primero.** Navegación, carga, columnas, contratos de respuesta.
5. **Para lo que escribe:** preferir capturar el request sin enviarlo ([XHR con abort](tecnicas-en-navegador.md#capturar-lo-que-una-pantalla-enviaría-sin-enviarlo)) y repetirlo contra un backend local sin escritura ([API](../api/qa-local-node-nest-sin-escribir.md)). Si hace falta escribir de verdad: datos de QA marcados, monto mínimo, y confirmación humana previa.
6. **Aplicar los gotchas** de Angular Material, ag-Grid y TinyMCE antes de declarar un fallo ([gotchas](gotchas-y-selectores.md)).
7. **Probar matrices, no un caso** (montos con/sin centavos, comas, fechas límite, roles) y por URL directa para permisos: el panel que ve un rol no refleja lo que puede alcanzar.
8. **Contrastar contra legacy** antes de llamar regresión a algo ([regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).
9. **Registrar evidencia** (abajo) y dejar el veredicto según [criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md).

## Cómo evitar escribir en producción

- No hay ambiente aislado: lo que escriba una prueba web es real y visible para residentes. ‹documented · repo-vivook-qa-docs/ONBOARDING.md›
- Todo dato generado por la suite va prefijado `[PRUEBA QA]` (o `[BDN]` / `[KRONOS]` en protocolos). El borrado es decisión humana, nunca automático.
- Scripts que **envían correos reales** (p. ej. `enviar-estado-cuenta-masivo.ts` de Bola de Nieve) no se corren en QA de tickets: choca con la regla de no enviar correos ni notificaciones a terceros ([seguridad](../../00-reglas-qa/seguridad-y-restricciones.md)).
- Capturar el body con `XMLHttpRequest.prototype.send` + `abort()` y reproducirlo contra nest local con precarga que bloquea escrituras ([api](../api/qa-local-node-nest-sin-escribir.md)).
- Usar la cuenta de QA dedicada en CI, nunca la personal de alguien: cada escritura queda a nombre del usuario y la disparan PRs de terceros.
- Quitar del DOM los elementos inyectados (iframes, inputs) y restaurar hooks (`Blob`, `XMLHttpRequest`) al terminar.

## Evidencia

- Capturas con nombre ordenado (`00-`, `01-`…), del estado antes/después.
- Status y body de la respuesta HTTP relevante (`waitForResponse` / `page.on('response')`): confirma que la acción ocurrió, no solo que la UI cambió.
- Para la suite: reporte HTML (`reports/pr-smoke/html/` en CI, artifact `qa-smoke-report` 14 días); en protocolos, `reports/kronos/…` y Supabase.
- Para eventos de analítica: lista de eventos deduplicados por `uuid` con sus propiedades.
- Para responsive: medidas tomadas desde `contentDocument` y capturas por ancho.
- Dónde se publican y cómo se adjuntan: [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md) y [adjuntar a Jira](../manual/README.md#adjuntar-evidencia-a-jira).

## Límites conocidos

- La suite de PR no cubre módulos PHP/Mithril (URLs fijas a producción; la sesión PHP no se establece con el login de Angular).
- Datos de una fila no prueban que un filtro esté roto; símbolos de moneda, textos o idioma pueden ser configuración del condominio.
- reCAPTCHA del login: lo resuelve una persona en ventana headed o se reutiliza `storageState`; un agente no lo resuelve.
- El catálogo Supabase de los protocolos es de capa gratuita y se suspende tras días sin uso (`ENOTFOUND` = suspendido).
- La decisión visual final (alineación, márgenes, legibilidad) no la da la automatización.

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Herramienta para la app web | "Para la aplicación Vivook, usa siempre Playwright"; navegador en vivo solo para explorar (`repo-vivook-qa-docs/docs/practicas-de-trabajo.md`, 2026-10-22) | Las memorias de QA REVIEW usan Claude in Chrome / navegador integrado para PostHog, responsive, Jira y front local (`mem-qa-review/*`, oct–dic 2026) | pendiente. Causa posible: el framework es de otro equipo de QA y está pensado para regresión; QA de tickets usa navegador en vivo para técnicas que Playwright no necesita. |
| Existencia de ambiente de test | "No existe staging"; solo previews de Angular con BD de producción (`repo-vivook-qa-docs/CLAUDE.md`) | Se prueba en `test.vivook.com` / `api-test` (ramas `testing/*`), también sobre la base de producción (`mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md`, 2026-11-11) | pendiente; lo resuelve [ambientes](../../10-plataforma/ambientes.md). |

## Fuentes

Ver frontmatter y los documentos hijos. Trazabilidad completa en [parts/estrategias.md](../../docs/migration/parts/estrategias.md).
