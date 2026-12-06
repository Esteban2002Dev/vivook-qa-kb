---
id: proj-legacy-php-mithril
title: Legacy PHP y Mithril (vivook-php, vivook-mas)
category: project
projects: [legacy-php-mithril]
tags: [legacy, php, mithril, paridad, sin-ambiente-test]
repositories: [vivook-php, vivook-mas]
keywords: [legacy, php, mithril, vvk-2020, accounting]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: superficies legacy, sesión PHP propia, trampa de pantallas no enlazadas
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: repo vivook-php como fuente de paridad; pantallas PHP abiertas con sesión
  - type: memory
    reference: mem-qa-review/php-legacy-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/node-sin-ambiente-test.md
    note: Mithril tampoco tiene test
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: Mithril local (build, token, stub de gtag, estado de cuenta)
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: Mithril local con token desde Angular local (AGSVK-5562)
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
    note: Mithril/PHP son legacy; lo legacy que redirige a /2025 cuenta como noindex
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: detección de repo Mithril
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-web-angular, proj-backend-node, proj-crm]
---

# Legacy PHP y Mithril

Dos superficies legacy de la webapp que conviven en producción con Angular. Sirven sobre todo como **referencia de paridad** en migraciones: un comportamiento que ya existía igual en el legacy no es regresión (ver [regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)). Desde el 04/12/2026 la webapp principal es Angular `/2025`; PHP y Mithril son legacy ‹documented · seo-northstar-qa-herramientas.md›.

## Superficies y repos

| Superficie | URL | Repo | Stack | Backend |
|---|---|---|---|---|
| Legacy intermedia (Mithril SPA) | `webapp.vivook.com/vvk-2020/index.html#!/...` (también `financiero.html#!/...`) | `AGS-Vivook/vivook-mas` (con submódulo) | Mithril | Node legacy (`api-vvk`) y Nest en algunos módulos |
| Legacy vieja (PHP) | `webapp.vivook.com/Accounting/*.php`, `/Configuracion/*.php` | `AGS-Vivook/vivook-php` (`Accounting/*.php`, `*_events.php` con las reglas) | PHP, **sesión propia** | Directo a la BD |

Detección en la skill test-plan: `mithril` en dependencias o `from 'mithril'` / `require('mithril')` en `src`. ‹documented · skill-test-plan/SKILL.md›

El CRM legacy (`crm.vivook.com`, PHP) es otro sistema: ver [crm](../crm/README.md).

## Ambientes

- **No hay PHP de test** ("no hay php de test, solo angular", 18/11/2026). Los enlaces PHP del panel de `test.vivook.com` apuntan a `https://webapp.vivook.com/Accounting/...`, y ese PHP ve los mismos datos que test (Oaxaca 234363 muestra los mismos movimientos en PHP y en api-test). ‹historical · php-legacy-sin-ambiente-test.md›
- **Mithril tampoco tiene test**; que ahí siga lo viejo es normal (01/12/2026). Si un ticket solo toca Nest y lo viejo pasa por Mithril, confirmar alcance con el dev antes de rechazar. ‹historical · node-sin-ambiente-test.md›
- Toda prueba de pantallas PHP es en producción (`webapp.vivook.com`) y solo en condominios de QA: ver [60-datos-qa/entornos-autorizados.md](../../60-datos-qa/entornos-autorizados.md).

## Cómo levantarlo local (Mithril)

‹historical · qa-local-node-nest-sin-escribir.md · 2026-11-10 y 2026-11-18›

1. Clonar `vivook-mas` con el submódulo por HTTPS.
2. `node build.js development`; sirve en el puerto 8080.
3. Toma el token de `localStorage['vvk:token']`. El login en `localhost:8080` deja `vvk:token` en localhost y redirige a `webapp.vivook.com`: regresar a mano a `localhost:8080/financiero.html#!/...`.
4. El bundle truena sin `gtag`: poner un stub en `public/*.html`.
5. Estado de cuenta: `index.html#!/estado-cta?apptoId=`; a veces hay que recargar para que se pinte.
6. Para usarlo contra Node/Nest locales sin escribir: [backend-nest/local-sin-escribir.md](../backend-nest/local-sin-escribir.md).
7. Llevar el token desde Angular local (4200) a Mithril: copiar `vvk:token` por `window.name`; apagarlo al terminar porque consume mucha memoria. ‹historical · monato-epica-5283-qa.md · AGSVK-5562›

No hay documentación de cómo levantar PHP en local: falta.

## Cómo se prueba

- PHP: en el navegador, abriendo `webapp.vivook.com/Accounting/...` directo en otra pestaña (la sesión PHP ya está activa allí). Para escribir como un usuario real, llenar el formulario y pulsar su botón; no mandar el POST con `fetch`. La página es UTF-8. ‹documented · plataforma.md›
- Paridad: leer las reglas en `vivook-php` (`*_events.php`). Si el repo no está clonado, leer el archivo con `gh api "repos/AGS-Vivook/vivook-php/contents/<ruta>" -H "Accept: application/vnd.github.raw"`. El repo casi no se mueve: lo que diga es hipótesis hasta confirmarlo con un dato de producción. Ver [code-review](../../50-estrategias-prueba/code-review/README.md).
- Verificar y limpiar datos creados en una pantalla PHP desde la pestaña de test (token `JWT_TOKEN`): `POST api-test.vivook.com/api/--financiero/get/bank-statements-v2` {periodo:true, fechaInicio, fechaFin, aptmId, year}; borrar con `POST /api/--reportes-financieros/delete-cuota` {idMovimiento} (sirve para recargos) y `delete-ingreso` {IdMovimiento}. ‹historical · php-legacy-sin-ambiente-test.md›
- Estrategias: [manual](../../50-estrategias-prueba/manual/README.md), [playwright-web](../../50-estrategias-prueba/playwright-web/README.md) (los módulos PHP se tratan con un skip guard por URL final, no con aserción dura).

## Dependencias

- [backend-node](../backend-node/README.md) (Mithril) y la BD de producción compartida.
- Reglas de negocio de los módulos financieros: [control de ingresos](../../30-dominios/control-ingresos/README.md), [control de egresos](../../30-dominios/control-egresos/README.md), [pagos](../../30-dominios/pagos/README.md).

## Riesgos y trampas conocidas

- **Abrir `test.vivook.com/Accounting/*.php`** (o cualquier ruta sin `/condominio`) **cierra la sesión de Angular** en test. En AGSVK-5525 se perdió la sesión dos veces así.
- `/Accounting` desde un contexto Angular redirige al login porque la sesión PHP es otra: no es un bug de la pantalla.
- El menú puede seguir abriendo Mithril aunque exista la pantalla Angular (caso Estado de Cuenta): confirmar qué superficie es "producción" antes de comparar. ‹documented · repo-vivook-qa-docs/CLAUDE.md›
- Lo legacy que redirige a `/2025` cuenta como noindex para SEO ([marketing-seo](../marketing-seo/README.md)).
