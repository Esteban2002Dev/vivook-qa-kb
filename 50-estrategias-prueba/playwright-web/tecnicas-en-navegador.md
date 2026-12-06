---
id: strat-playwright-web-tecnicas-navegador
title: Técnicas probadas en navegador en vivo (PostHog, responsive, front local, capturas sin envío)
category: test-strategy
projects: [web-angular, legacy-php-mithril, marketing-seo]
tags: [navegador, posthog, responsive, iframe, angular-local, proxy, xhr, excel, analitica]
sources:
  - type: memory
    reference: mem-qa-review/posthog-captura-en-navegador.md
  - type: memory
    reference: mem-qa-review/responsive-con-iframe-mismo-origen.md
  - type: memory
    reference: mem-qa-review/angular-local-contra-backends-test.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: captura de body XHR con abort (AGSVK-5829) y Private Network Access
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [strat-playwright-web, strat-api-qa-local, strat-manual]
---

# Técnicas en navegador en vivo

Técnicas que funcionaron en QA de tickets usando el navegador integrado o Chrome con la sesión de la persona operadora en `test.vivook.com`. Son `historical`: se usaron en las fechas indicadas y pueden dejar de funcionar si cambia el bundle o el navegador. Todas son de solo lectura sobre el sistema; inyectan código solo en la pestaña propia y se retiran al terminar.

## Eventos PostHog sin acceso a PostHog

‹historical · mem-qa-review/posthog-captura-en-navegador.md · 2026-10-27›

Contexto: la persona operadora no tiene acceso a PostHog. `posthog-js` no queda en `window` y guarda su propio `fetch`, pero arma el payload con `new Blob([jsonString])`.

1. Sobrescribir `window.Blob` con una subclase que parsee el string recibido y guarde cada evento.
2. Deduplicar por `uuid` (los reintentos reusan el mismo).
3. Navegar con `history.pushState` + evento `popstate` para no recargar; una recarga completa pierde el hook (reinstalar).
4. Para revisar qué propiedades manda cada evento: el bundle de test no está minificado; desde `main-*.js` localizar los chunks (`/[\w.-]+-[A-Z0-9]{8}\.js/`) y buscar `trackOperation(this.posthogService, "<evento>", …)`.

Límite observado: en la QA de AGSVK-5234 PostHog respondía 503 a todo envío desde test; el hook igual muestra lo que la app intenta mandar. Para GA4/Pixel/atribución ver [AGSVK-5154](../../40-epicas/agsvk-5154-marketing-northstar.md) y [marketing-seo](../../20-proyectos/marketing-seo/README.md).

## Responsive y zoom con iframe del mismo origen

‹historical · mem-qa-review/responsive-con-iframe-mismo-origen.md · 2026-12-03 (AGSVK-5929)›

Problema: con la ventana maximizada, `resize_window` no cambia el tamaño real (`innerWidth` sigue en 1920) y `window.open` como popup lo bloquea el navegador.

1. En la misma pestaña de `test.vivook.com`, insertar `<iframe src="/condominio/panel-del-administrador">` (o la ruta a probar) con `position:fixed` y ancho/alto fijos en px.
2. Comparte `localStorage` (sesión y JWT) y test no lo bloquea por `X-Frame-Options`.
3. Medir posiciones desde `iframe.contentDocument`.
4. Equivalencias: zoom del navegador = ancho / factor (1920 al 125 % → 1536; al 150 % → 1280). Celular acostado: 844×390 y 667×300.
5. Quitar el iframe al terminar.

La ✅ visual la da una persona ([revisión humana](../../00-reglas-qa/evidencias-y-reportes.md)).

## Angular local contra backends de test

‹historical · mem-qa-review/angular-local-contra-backends-test.md · 2026-11-25 (AGSVK-5717)›

Para un PR de `vivook-angular` que solo toca front y aún no está en `testing/frontend`:

1. Clonar la rama por HTTPS en el scratchpad; si `package-lock` no cambia, enlazar `node_modules` con `mklink /J` al clon principal de `vivook-angular`.
2. Solo en local, `src/environments/environment.ts`: `apiURL: '/__node/api'`, `apiURLNest: '/__nest'`.
3. `proxy.json`: `/__node` → `https://api-vvk.vivook.com`, `/__nest` → `https://api-test.vivook.com`, con `pathRewrite`, `changeOrigin` y `headers: { Origin: 'https://test.vivook.com' }`. Motivo: **api-vvk (Node) responde 500 "Not allowed by CORS"** a `localhost:4200`; api-test sí lo acepta.
4. `npx ng serve --port 4200 --proxy-config proxy.json`. La persona inicia sesión en el navegador integrado (el reCAPTCHA funcionó en localhost).
5. Cambio de condominio: panel del administrador → «Cambiar de Condominio».
6. Pruebas unitarias de un componente: `npx ng test --watch=false --browsers=ChromeHeadless --include=<spec>`.

Ojo: api-vvk es Node de **producción** ([node sin ambiente de test](../../10-plataforma/ambientes.md)); lo que escriba la pantalla vía Node escribe en producción. Si se necesita Node o Nest con el código del PR, ver [QA local sin escribir](../api/qa-local-node-nest-sin-escribir.md) (Angular `master` ya apunta a localhost:3000/3001). `test.vivook.com` no puede llamar a `localhost` (Private Network Access): sacar el token y usar curl, o usar los fronts locales.

## Capturar lo que una pantalla enviaría sin enviarlo

‹historical · mem-qa-review/qa-local-node-nest-sin-escribir.md · 2026-11-27 (AGSVK-5829)›

Parchear `XMLHttpRequest.prototype.send` para guardar el body y hacer `abort()`. Luego repetir ese body contra nest local con la precarga que bloquea escrituras y falsea correo/push. Sirve para validar el payload de envíos (correos, notificaciones, pagos) sin efectos.

## Excel generado en el navegador

‹historical · mem-qa-review/angular-local-contra-backends-test.md · 2026-11-25›

Interceptar `URL.createObjectURL` y `HTMLAnchorElement.click` para quedarse con el Blob; descomprimir el `.xlsx` con `DecompressionStream('deflate-raw')` y leer `xl/worksheets/sheet1.xml`. Valida contenido; el formato en Excel real se valida aparte ([manual](../manual/verificaciones-de-entregables.md#csv-y-excel)).

## Mithril local

Ver [QA local](../api/qa-local-node-nest-sin-escribir.md#fronts-locales): `vivook-mas` con submódulo, `node build.js development` (puerto 8080), token en `localStorage['vvk:token']`, stub de `gtag`.
