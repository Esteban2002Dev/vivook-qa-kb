---
id: proj-web-angular
title: Webapp Angular (vivook-angular)
category: project
projects: [web-angular]
tags: [angular, webapp, test-vivook, proxy-local, sesion, rutas]
repositories: [vivook-angular]
keywords: [angular, webapp, pantalla, test.vivook.com]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: superficies, hosts por ambiente (environments al 31/08/2026), repos y herramientas
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: superficies, previews por PR, gotchas de Material/ag-Grid/TinyMCE, trampa de pantallas no enlazadas
  - type: memory
    reference: mem-qa-review/angular-local-contra-backends-test.md
  - type: memory
    reference: mem-qa-review/directorio-angular-ruta-y-7798.md
  - type: memory
    reference: mem-qa-review/node-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: cambio de condominio por consola, login de la rama contra Nest, VVK_DATA
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
    note: decisión de que la webapp principal es Angular /2025
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: detección del tipo de repo y búsqueda de consumidores
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest, proj-backend-node, proj-legacy-php-mithril, proj-web-angular-herramientas-navegador]
---

# Webapp Angular (`vivook-angular`)

## Qué es

La webapp nueva de administración de condominios. Es la **referencia de comportamiento vigente**: PHP y Mithril son legacy (decisión del líder de QA, 04/12/2026, al cerrar SEO-1; ver [regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)). La usa sobre todo el administrador (panel del administrador, panel financiero, directorio, comunicación, configuración).

| Dato | Valor |
|---|---|
| Repo | `AGS-Vivook/vivook-angular` (rama por defecto `master`; integración en `testing/frontend`) |
| Stack | Angular + Angular Material + ag-Grid + TinyMCE (y Quill en tickets) |
| Detección (skill test-plan) | `@angular/core` en `package.json` o existe `angular.json` |
| URL producción | `webapp.vivook.com/2025/...` |
| URL test | `test.vivook.com/...` (rama `testing/frontend`) |
| Preview por PR | Sí: Firebase Hosting, la Action comenta la URL en el PR. Efímera, no guardarla en catálogos. **Es el único repo con preview** |

‹documented · repo-vivook-qa-docs/CLAUDE.md · 2026-10-22› ‹documented · skill-plan-de-pruebas-vivook/referencia/plataforma.md · 2026-11-10›

## A qué backend apunta

Angular llama a **dos** backends con dos variables de `src/environments/`:

| Ambiente | `apiURL` (Node legacy) | `apiURLNest` (Nest) |
|---|---|---|
| test (`test.vivook.com`) | `https://api-vvk.vivook.com/api` | `https://api-test.vivook.com` |
| producción | `https://api-vvk.vivook.com/api` | `https://api-nst.vivook.com` |
| local (`master`, `ng serve`) | `localhost:3000` | `localhost:3001` |

‹documented · plataforma.md (environments al 31/08/2026)› ‹historical · qa-local-node-nest-sin-escribir.md · 2026-11-10 (local)›

Consecuencias para QA (detalle en [ambientes](../../10-plataforma/ambientes.md)):

- **Node no tiene ambiente de test**: cualquier pantalla de test que use `apiURL` escribe y envía en producción ([backend-node](../backend-node/README.md)).
- La base de datos de test y del preview **es la de producción**. No hay staging.
- reCAPTCHA del login está activo solo en producción según el repo de QA; en `localhost:4200` también funcionó el 25/11/2026.
- La rama de Angular que se probó en AGSVK-5857 inicia sesión contra Nest (`/api/v2/auth/login`). ‹historical · monato-epica-5283-qa.md · 2026-12-01›

## Rutas relevantes conocidas

| Ruta | Nota |
|---|---|
| `/condominio/panel-del-administrador/<opción>` | Panel del administrador (p. ej. `datos-financieros`). |
| `/condominio/panel-del-administrador/directorios/residentes` | Directorio de residentes Angular (menú «Administrador y Residentes (nuevo)»). |
| `/condominio/configuracion/grupo-administradores` | Grupos de administradores (para quitar o dar permisos a un admin de prueba). |
| `/condominio/panel-financiero/ver-reporte?Clave=Bank&IdCuenta=<id>&Nombre=<n>&Rubro=Activo` | Estado de cuenta de una cuenta bancaria. |
| `/condominio/comunicacion` | Abre solo un diálogo (`mat-dialog-container.ann-html-scope`) después del init. |
| `/login-redirect?redirectURL=…&antkn=<antkn>` | Pasa una sesión de `webapp.vivook.com` a test (ver trampas). |
| `webapp.vivook.com/2025/sessions/signup` | Registro de cuenta (formulario de prospectos, ver [marketing-seo](../marketing-seo/README.md)). |
| `/sessions/signin` | En local, abrirlo borra la sesión armada a mano. |

Antes de navegar a una ruta adivinada, verificarla en `app.routing.ts` y `*.routing.ts` o llegar con clics (ver trampas).

## Cómo levantarlo local (sin escribir datos)

Caso típico: un PR que solo toca front y aún no está en `testing/frontend` (AGSVK-5717, 25/11/2026). ‹historical · angular-local-contra-backends-test.md›

1. Clonar la rama por HTTPS en el scratchpad. Si el `package-lock` no cambia, enlazar `node_modules` con junction (`mklink /J` o `New-Item -ItemType Junction`) al clon principal.
2. Solo en local, `src/environments/environment.ts`: `apiURL: '/__node/api'`, `apiURLNest: '/__nest'`.
3. `proxy.json`: `/__node` → `https://api-vvk.vivook.com`, `/__nest` → `https://api-test.vivook.com`, con `pathRewrite`, `changeOrigin` y cabecera `Origin: https://test.vivook.com`. **api-vvk responde 500 "Not allowed by CORS" a `localhost:4200`**; api-test sí lo acepta.
4. `npx ng serve --port 4200 --proxy-config proxy.json`. La persona inicia sesión en el navegador.
5. Pruebas unitarias de un componente: `npx ng test --watch=false --browsers=ChromeHeadless --include=<spec>`.

Variantes:

- Contra Node/Nest locales (para no escribir): ver [backend-nest/local-sin-escribir.md](../backend-nest/local-sin-escribir.md). `master` ya apunta a `localhost:3000/3001`. El navegador no deja que `test.vivook.com` llame a `localhost` (Private Network Access): usar el front local o curl.
- Cambio de condominio en Angular local sin pasar por la pantalla: `GET :3000/api/v1/auth/change-user/<UserId>`, guardar el token en `JWT_TOKEN`/`vvk:token` y `VVK_DATA` = `data` del `hello` de Nest (`:3001/comunicacion/hello`). ‹historical · monato-epica-5283-qa.md · 2026-11-19›

## Cómo se prueba

- Navegador y Playwright: [50-estrategias-prueba/playwright-web](../../50-estrategias-prueba/playwright-web/README.md) (gotchas de Material, ag-Grid y TinyMCE viven ahí).
- Endpoints que consume: [50-estrategias-prueba/api](../../50-estrategias-prueba/api/README.md).
- Revisión de PR: [50-estrategias-prueba/code-review](../../50-estrategias-prueba/code-review/README.md).
- Pasos manuales y revisión visual humana: [50-estrategias-prueba/manual](../../50-estrategias-prueba/manual/README.md) y [criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md).
- Técnicas de navegador propias de esta app (PostHog sin acceso, responsive con iframe, descargas sin archivo, capturar un envío sin mandarlo): [herramientas-en-navegador.md](herramientas-en-navegador.md).

Si un PR de backend cambia un endpoint, buscar el consumidor en `vivook-angular/src` (servicio y pantalla): una pantalla que ya consume un endpoint migrado (`apiURLNest`) es regresión obligatoria. ‹documented · skill-test-plan/SKILL.md›

## Dependencias

- [backend-nest](../backend-nest/README.md) (`apiURLNest`) y [backend-node](../backend-node/README.md) (`apiURL`, incluye cambio de condominio y `hello`).
- Enlaces a pantallas PHP (`webapp.vivook.com/Accounting/...`): [legacy-php-mithril](../legacy-php-mithril/README.md).
- PostHog (eventos de producto) y reCAPTCHA. Ver [servicios e integraciones](../../10-plataforma/servicios-e-integraciones.md).
- Lógica de negocio por módulo: [30-dominios](../../30-dominios/) (p. ej. [residentes](../../30-dominios/residentes/README.md), [control de ingresos](../../30-dominios/control-ingresos/README.md), [control de egresos](../../30-dominios/control-egresos/README.md)).

## Riesgos y trampas conocidas

- **Ruta inexistente = cierre de sesión en test.** Sin el prefijo `/condominio`, o con cualquier ruta que no exista (p. ej. `/condominio/panel-admin/datos-financieros`, 09/11/2026), test borra `JWT_TOKEN` y la persona tiene que volver a entrar. Lo mismo al abrir `test.vivook.com/Accounting/*.php`. ‹historical · directorio-angular-ruta-y-7798.md, php-legacy-sin-ambiente-test.md›
- **`localStorage.clear()` al cerrar o iniciar sesión y al cambiar de condominio.** Solo se conservan las llaves de `LLAVES_CONSERVADAS_AL_CERRAR_SESION` (al 24/11/2026 solo `vvk-directorio-autorregistro-pendiente`, desde #1470 / AGSVK-5690).
- **Cerrar sesión en test manda al login de `webapp.vivook.com`** y tras entrar cae en producción, no en test. Para regresar la sesión a test: `https://test.vivook.com/login-redirect?redirectURL=https:__test.vivook.com_condominio_comunicacion&antkn=<antkn de la URL de webapp>`. Con una sesión abierta, el mismo enlace reproduce el "cambio de condominio" (`signout(false)`).
- **Cambio de condominio por consola** (`change-user` de Node + reescribir `vvk:token`/`JWT_TOKEN`/`VVK_DATA`): funcionó el 20/11/2026 (AGSVK-5718) pero **cerró la sesión de test en Chrome el 23/11/2026** (AGSVK-5719). Preferir el selector «Cambiar de Condominio» del panel del administrador o que la persona entre directo con el usuario del condominio. ‹historical · monato-epica-5283-qa.md, angular-local-contra-backends-test.md›
- `getVvkSync` lee `localStorage` al momento: cambiar `UserIsAdmin` en `VVK_DATA` simula un no admin sin recargar (y al revés). Algunos usuarios de prueba entran a test con `UserIsAdmin='N'`.
- **Pestañas comparten sesión**: cambiar de condominio en una pestaña mezcla datos en las otras hasta recargar. Ver [preferencias y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).
- **Pantalla Angular desplegada ≠ pantalla que usan los administradores.** Varias rutas Angular existen pero el menú sigue abriendo Mithril (caso Estado de Cuenta: se auditó `/2025/condominio/estado-cuenta-nuevo` creyendo que era producción; el menú abría `vvk-2020/index.html#!/estado-cta`). Confirmar qué abre el menú antes de comparar contra "producción". ‹documented · repo-vivook-qa-docs/CLAUDE.md›
- Módulos PHP abiertos desde Angular redirigen al login (otra sesión): no es fallo de Angular.
- Las pantallas que escriben vía Node desde test.vivook.com escriben en producción (correos y notificaciones reales incluidos). Ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).
- El condominio 7798 ("Vivook suscritos") es de clientes reales: solo lectura. Detalle de datos en [60-datos-qa/entornos-autorizados.md](../../60-datos-qa/entornos-autorizados.md).
- Autorregistro en el directorio (para crear solicitudes de prueba): `POST api-vvk /api/v1/verify` {CondoId, correo alias} → el token llega al correo del alias → `POST api-test /api/--directorio-principal/request-access`. El `fillId` viene en el payload del token del enlace "Rechazar" del correo al admin; limpieza con `POST reject` y ese token. Envía correos: ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md). ‹historical · directorio-angular-ruta-y-7798.md›
