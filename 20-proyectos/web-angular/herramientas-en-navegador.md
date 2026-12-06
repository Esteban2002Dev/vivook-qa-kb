---
id: proj-web-angular-herramientas-navegador
title: Técnicas de navegador para QA de la webapp Angular
category: project
projects: [web-angular]
tags: [angular, navegador, posthog, responsive, descargas, xhr, excel]
sources:
  - type: memory
    reference: mem-qa-review/posthog-captura-en-navegador.md
  - type: memory
    reference: mem-qa-review/responsive-con-iframe-mismo-origen.md
  - type: memory
    reference: mem-qa-review/angular-local-contra-backends-test.md
    note: lectura de Excel generado en el navegador
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: capturar el body de un envío sin mandarlo (AGSVK-5829)
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: hook de XHR para cambiar respuestas; descargas sin archivo; PDF en iframe con blob
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: llamar a api-test con fetch desde la propia página; Swagger JSON
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-web-angular]
---

# Técnicas de navegador para QA de la webapp Angular

Ver también [50-estrategias-prueba/playwright-web/tecnicas-en-navegador.md](../../50-estrategias-prueba/playwright-web/tecnicas-en-navegador.md) (parte estrategias), que puede solaparse con esta tabla.

Trucos que funcionaron en `test.vivook.com` (y en Angular local) cuando falta un acceso o una acción escribiría. Todas son de solo lectura o interceptan antes de que algo salga. La estrategia general está en [playwright-web](../../50-estrategias-prueba/playwright-web/README.md).

| Necesidad | Técnica | Fuente y fecha |
|---|---|---|
| Ver eventos de PostHog sin acceso a PostHog | posthog-js no está en `window` y guarda su propio `fetch`, pero arma el payload con `new Blob([jsonString])`. Sobrescribir `window.Blob` con una subclase que parsee el string captura cada evento; deduplicar por `uuid` (los reintentos lo reusan). Se pierde en cada recarga completa: reinstalar, y navegar con `history.pushState` + `popstate`. | posthog-captura-en-navegador.md, 27/10/2026 |
| Revisar propiedades de un evento PostHog en el código servido | El bundle de test no está minificado: desde `main-*.js` localizar los chunks (`/[\w.-]+-[A-Z0-9]{8}\.js/`) y buscar `trackOperation(this.posthogService, "<evento>", …)`. | ídem |
| Responsive / zoom con Chrome maximizado | `resize_window` no cambia la ventana maximizada y `window.open` como popup se bloquea. Insertar en la misma pestaña un `<iframe src="/condominio/panel-del-administrador">` con `position:fixed` y ancho/alto en px: comparte `localStorage` (sesión), test no lo bloquea por X-Frame-Options y se mide desde `contentDocument`. Zoom = ancho ÷ factor (1920 al 125 % → 1536; al 150 % → 1280). Celular acostado: 844×390 y 667×300. Quitar el iframe al terminar. | responsive-con-iframe-mismo-origen.md, AGSVK-5929, 03/12/2026 |
| Leer un Excel generado en el navegador sin guardarlo | Interceptar `URL.createObjectURL` y `HTMLAnchorElement.click`; descomprimir el xlsx con `DecompressionStream('deflate-raw')` y leer `sheet1.xml`. El formato visual se revisa además en Excel real (ver [criterios](../../00-reglas-qa/criterios-y-veredictos.md)). | angular-local-contra-backends-test.md, 25/11/2026 |
| Capturar el body de un envío sin mandarlo | Parchear `XMLHttpRequest.prototype.send` para guardar el body y hacer `abort()`; luego repetirlo contra Nest local sin escrituras. | qa-local-node-nest-sin-escribir.md, AGSVK-5829, 27/11/2026 |
| Forzar un dato que no existe en la respuesta | Hook de XHR que cambia un campo de la respuesta (p. ej. una referencia o una clave de rastreo) para ver cómo lo pinta la pantalla. | monato-epica-5283-qa.md, AGSVK-5562 / 5716 |
| Ver un PDF de URL firmada | Cargarlo en un iframe con blob. Cargar pdf.js desde un CDN en la página lo bloquea el clasificador de Claude. | monato-epica-5283-qa.md, AGSVK-5719 |
| Llamar a Nest de test sin copiar el token | Con la sesión abierta en test, `fetch('https://api-test.vivook.com/api/...', {headers:{Authorization:'Bearer '+token}})` leyendo el token de `localStorage.JWT_TOKEN`; CORS lo permite. El JWT trae `CondoId`, `UserId`, `UserIsAdmin`. | plataforma.md, 10/11/2026 |
| Revisar rutas y códigos de Nest | `https://api-test.vivook.com/api-json` (Swagger en JSON). | plataforma.md |

Reglas que aplican: las escrituras desde una pestaña de test que pasan por Node son reales ([backend-node](../backend-node/README.md)); los tokens no se imprimen ni se pegan en reportes ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
