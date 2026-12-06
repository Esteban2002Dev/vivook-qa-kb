---
id: plat-ambientes
title: Ambientes de Vivook y a qué backend apunta cada superficie
category: platform
projects: [web-angular, legacy-php-mithril, backend-node, backend-nest, mobile, crm, aria]
tags: [ambientes, test, produccion, backends, base-de-datos, riesgos]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: tabla de hosts por ambiente leída de vivook-angular/src/environments (31/08/2026), reglas para casos por API
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: previews por PR, BD compartida, reCAPTCHA, "no existe staging"
  - type: memory
    reference: mem-qa-review/node-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/php-legacy-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/crm-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/cfdi-test-sin-sandbox.md
  - type: memory
    reference: mem-qa-review/app-release-apunta-a-nest-prod.md
  - type: memory
    reference: mem-qa-review/flujo-test-antes-de-master.md
  - type: memory
    reference: mem-qa-review/pestanas-comparten-sesion-test.md
  - type: memory
    reference: mem-qa-review/tokens-nest-firmados-api-test.md
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: conflict
sensitivity: internal
related: [plat-arquitectura-general, plat-servicios-e-integraciones, data-entornos-autorizados, data-fixtures-publicables]
---

# Ambientes de Vivook

**Idea central:** en Vivook solo **Nest** tiene un backend de test separado (`api-test.vivook.com`). Todo lo demás (Node legacy, PHP, Mithril, CRM) existe una sola vez, en producción, y **la base de datos es la misma para test y producción**. "Estar en test" no protege los datos: lo que escribe una pantalla de test cae en datos reales salvo que el condominio sea de QA.

Las reglas QA que se derivan de esto (qué se puede escribir, notificaciones, veredictos) viven en [../00-reglas-qa/seguridad-y-restricciones.md](../00-reglas-qa/seguridad-y-restricciones.md) y [../00-reglas-qa/regresion-y-legacy.md](../00-reglas-qa/regresion-y-legacy.md); aquí solo se describe la topología.

## Matriz superficie → backend

| Superficie | Ambiente de test (URL / build) | Backend legacy que llama en test | Backend Nest que llama en test | En producción | ¿Tiene test propio? | Qué implica para QA |
|---|---|---|---|---|---|---|
| Webapp Angular (`vivook-angular`) | `test.vivook.com` (ramas `testing/frontend`) | `api-vvk.vivook.com/api` (**Node de producción**) | `api-test.vivook.com` (Nest de test, rama `testing/backend`) | `webapp.vivook.com/2025/...` → `api-vvk` + `api-nst.vivook.com` | Sí, pero solo para la parte Nest | Toda llamada de `apiURL` (Node) escribe y **envía correos en producción** aunque se esté en test |
| Preview por PR de `vivook-angular` | URL efímera de Firebase Hosting comentada en el PR por la Action | El que traiga el build | El que traiga el build | — | Es el único repo con preview | BD de producción; reCAPTCHA apagado; no persistir la URL |
| Mithril (`vivook-mas`) | No hay | `api-vvk` | — | `webapp.vivook.com/vvk-2020/index.html#!/...` y `financiero.html#!/...` | **No** | Que en Mithril siga lo viejo es normal; no rechazar sin confirmar alcance |
| PHP legacy (`vivook-php`) | No hay; los enlaces PHP del panel de test abren `https://webapp.vivook.com/Accounting/...` | Sesión PHP propia | — | `webapp.vivook.com/Accounting/*.php`, `/Configuracion/*.php`, `/CondoAdmin/*` | **No** | Ve los mismos datos que test; probar solo en condos de QA. Abrir `test.vivook.com/Accounting/*.php` (o cualquier ruta sin `/condominio`) **cierra la sesión de Angular** |
| Backend Node (`vivook2020-node`) | No hay | Es `api-vvk.vivook.com` | — | `api-vvk.vivook.com` | **No** | Mismo host en test y prod; escribir = escribir en producción |
| Backend Nest (`vivook-nest-api`) | `api-test.vivook.com` (rama `testing/backend`); Swagger JSON en `/api-json` | — | Es el propio | `api-nst.vivook.com` | **Sí** | Casos por API contra un PR de Nest van a `api-test`, **nunca** a `api-nst` |
| App móvil release (`mobile-canvas`) | APK que comparte el dev (release) | `api-vvk` | **`api-nst` (Nest de producción)**; solo en `__DEV__` usa `localhost:3001` | Tiendas | No hay build "de test" por defecto | Un fix de Nest que solo está en `testing/backend` **no se ve en la app**; los cambios de datos hechos en test sí se ven (misma BD) |
| CRM (`crm-nest` + `crm-angular`) | No hay | — | — | crm3 (merge a `main` = despliegue) | **No** | Que el PR ya esté en `main` antes de QA no es observación; probar solo sobre oportunidades de QA |
| CRM legacy PHP | No hay | — | — | `crm.vivook.com` (PHP, se sube por FTP) | **No** | Ver [../20-proyectos/crm/README.md](../20-proyectos/crm/README.md) |
| WhatsApp / ARIA (`vivook-whatsapp`) | No documentado en estas fuentes | — | — | `asistente.vivook.com` | Sin dato | Ver [../20-proyectos/aria/README.md](../20-proyectos/aria/README.md) |
| Facturación CFDI | Desde test.vivook.com | — | — | — | **Sin sandbox de timbrado** | Cada timbre en test es un CFDI real ante el SAT y gasta timbres; ver [../30-dominios/facturacion-cfdi/README.md](../30-dominios/facturacion-cfdi/README.md) |

Hosts por ambiente según `vivook-angular/src/environments/` ‹historical · skill-plan-de-pruebas-vivook/referencia/plataforma.md · leído 31/08/2026›:

| Ambiente | `apiURL` (legacy Node) | `apiURLNest` (Nest) |
|---|---|---|
| test (`test.vivook.com`) | `https://api-vvk.vivook.com/api` | `https://api-test.vivook.com` |
| producción | `https://api-vvk.vivook.com/api` | `https://api-nst.vivook.com` |

## Flujo de ramas y despliegue

| Repo | Flujo | Fuente |
|---|---|---|
| Vivook (Angular, Nest) | PR a `testing/frontend` / `testing/backend` → QA en `test.vivook.com` → aprobación → **después** PR a `master` | ‹documented · mem-qa-review/flujo-test-antes-de-master.md · 2026-10-26› |
| CRM | PR a `main` = desplegado en crm3 (producción), sin paso intermedio | ‹documented · mem-qa-review/crm-sin-ambiente-test.md · 2026-10-28› |
| CRM legacy PHP | Se sube por FTP, sin PR | memoria `crm-legacy-php-ftp-sin-pr` (no asignada a esta parte) |

Consecuencias: que un cambio no esté en `master` mientras está en QA es lo esperado y no es observación. Para la app, antes de probar contra un cambio de Nest hay que confirmar que el PR de Nest ya llegó a producción; si no, la app queda en pausa (⏸) y se pide un build contra `api-test` ‹historical · mem-qa-review/app-release-apunta-a-nest-prod.md · 2026-11-26›.

## Qué escribe en producción aunque se esté "en test"

| Acción desde test | Por qué escribe en prod | Mitigación |
|---|---|---|
| Cualquier pantalla de `test.vivook.com` que llame a `apiURL` (Node) | Node solo existe en producción | Usar condos de QA; revisar destinatarios de correo antes |
| Pantallas PHP y Mithril | No tienen ambiente de test | Solo condos de QA |
| Escrituras por `api-test` | Nest de test usa la misma BD | Solo condos de QA; limpiar con los endpoints de borrado (ver [../60-datos-qa/fixtures-publicables.md](../60-datos-qa/fixtures-publicables.md)) |
| Timbrar o cancelar CFDI | Sin sandbox del PAC/SAT | Timbrar solo lo necesario; preferir casos fallidos y revisar código |
| Asignar RFID con Syscom | Crea persona y tarjeta en GoCheck, no se revierte desde Vivook | Pedir OK antes |
| CRM | crm3 es producción | Solo oportunidades de QA, nada destructivo |
| Envíos de correo/WhatsApp masivos | Destinatarios reales | Ver [../00-reglas-qa/seguridad-y-restricciones.md](../00-reglas-qa/seguridad-y-restricciones.md) |

## Sesión y tokens en test

- `test.vivook.com` guarda la sesión en `localStorage`: `JWT_TOKEN` (Nest, `Authorization: Bearer`), `vvk:token` (Node, se manda en `Authorization` **sin** `Bearer`) y `VVK_DATA`. El payload del JWT trae `CondoId`, `UserId` y `UserIsAdmin`.
- **Todas las pestañas comparten ese `localStorage`.** Si se cambia de condominio en una, las demás siguen mostrando el condo anterior pero sus llamadas nuevas salen con el token nuevo (datos "mezclados" hasta recargar). No es hallazgo de ticket. Antes de probar, confirmar el `CondoId` del token en la pestaña que se usa ‹historical · mem-qa-review/pestanas-comparten-sesion-test.md · 2026-11-23›.
- Un token emitido al iniciar sesión en `webapp.vivook.com` sirvió contra `api-test` (con la residente de prueba de Oaxaca) ‹historical · mem-qa-review/condo-oaxaca-city-test.md›. Que ambos Nest compartan el secreto de firma es una deducción ‹inferred›.
- Desde una página de `test.vivook.com` se puede llamar a `https://api-test.vivook.com/api/...` con `fetch` (CORS lo permite) usando el token del `localStorage`, sin copiarlo. Los detalles operativos están en [../60-datos-qa/fixtures-publicables.md](../60-datos-qa/fixtures-publicables.md#cómo-obtener-tokens-de-prueba-sin-escribirlos).
- Llamar a `api-nst` (producción) desde el agente está bloqueado por el clasificador; no intentarlo ‹historical · mem-qa-review/app-release-apunta-a-nest-prod.md›.

## App móvil contra test sin pedir build

Técnica que funcionó el 26/11/2026 ‹historical›: en un emulador `userdebug` con root, una regla `iptables` NAT que redirige la IP de `api-nst` a la de `api-test` (el certificado y el nginx de test atienden el Host de `api-nst`). `/etc/hosts` no sirve en Android 14. Las IP cambian: resolverlas en el momento. Detalle y pasos en [../50-estrategias-prueba/mobile/README.md](../50-estrategias-prueba/mobile/README.md).

## Lo que NO existe

- No existe staging aislado ni BD de pruebas separada.
- No hay PHP de test ("no hay php de test, solo angular", Esteban, 18/11/2026).
- No hay Node ni Mithril de test (Esteban, 01/12/2026).
- No hay CRM de test (2026-10-28).
- No hay sandbox de CFDI (2026-10-27).
- Solo `vivook-angular` genera previews por PR.

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| 1 | `repo-vivook-qa-docs/CLAUDE.md` (copia 2026-10-22): "No existe staging"; el único ambiente previo mencionado es el preview por PR de Angular; "no hay ambiente de pruebas aislado" | `skill-plan-de-pruebas-vivook/referencia/plataforma.md` (2026-11-10) y memorias: existe `test.vivook.com` con `api-test` (Nest de test) sobre ramas `testing/*` | El doc del repo es anterior o se centra en la suite Playwright; ambos coinciden en que la BD es la de producción | pendiente |
| 2 | `CLAUDE.md`: `api-vvk` es "Legacy (Express/Phalcon), sesión PHP" | Skill: `api-vvk` = `vivook2020-node` (Express) | Phalcon podría referirse a parte PHP; sin confirmar | pendiente |
| 3 | `CLAUDE.md`: reCAPTCHA activo **solo en producción** (por eso el login automatizado funciona en previews) | No consta si `test.vivook.com` tiene reCAPTCHA | Falta dato | pendiente de validación |
