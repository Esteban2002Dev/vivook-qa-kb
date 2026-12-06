---
id: proj-backend-node
title: Backend Node legacy (vivook2020-node, api-vvk)
category: project
projects: [backend-node]
tags: [node, express, api-vvk, legacy, sin-ambiente-test, paridad]
repositories: [vivook2020-node]
keywords: [node, api-vvk, legacy]
sources:
  - type: memory
    reference: mem-qa-review/node-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
  - type: memory
    reference: mem-qa-review/angular-local-contra-backends-test.md
    note: api-vvk rechaza localhost por CORS
  - type: memory
    reference: mem-qa-review/directorio-angular-ruta-y-7798.md
    note: /api/v1/verify del autorregistro
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: change-user de Node
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: carpetas de dominio del legacy para paridad
documented_at: 2026-12-01
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest, proj-web-angular, proj-legacy-php-mithril, proj-backend-nest-local]
---

# Backend Node legacy (`vivook2020-node`)

## Qué es

El backend legacy de la webapp y de la app. Es el **origen de la migración a Nest** y la referencia de paridad para los PR de migración (ver [regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).

| Dato | Valor |
|---|---|
| Repo | `AGS-Vivook/vivook2020-node` |
| Stack | Node + Express (detección test-plan: solo `express`/`fastify` sin Nest/Angular/RN/Mithril) |
| Host | `https://api-vvk.vivook.com` (prefijo `/api`, p. ej. `/api/v1/...`) |
| Auth | Cabecera `app-token: <jwt>` (no `Bearer`) en las llamadas con curl; la app usa `JWT_SECRET_MOVIL` |
| Carpetas de dominio (para paridad) | `facturacion`, `financiero`, `comunicacion`, `crm-legacy`, `integrations`, `app`, etc. |

‹historical · qa-local-node-nest-sin-escribir.md (AGSVK-5327, 18/11/2026)› ‹documented · skill-test-plan/SKILL.md›

## Ambiente: no hay test

**Node no tiene ambiente de test.** `test.vivook.com` (Angular) manda las rutas de `apiURL` a `api-vvk.vivook.com`, que es **Node de producción**. Solo Nest tiene test (`api-test`). Cualquier acción en test.vivook.com que pegue a Node escribe y envía en producción. ‹historical · node-sin-ambiente-test.md · 2026-12-01› ‹documented · plataforma.md: "es el mismo en test y en producción"›

Caso que lo fijó: en AGSVK-5738 se rechazó porque el envío masivo de estados de cuenta (Angular → Node `send-multi-edo-cta`) seguía con el diseño anterior; el dev confirmó que el ticket era solo Nest, quedó ✅ y el masivo pasó a AGSVK-5873/5874 (01/12/2026). Regla: si un ticket solo toca Nest y lo viejo pasa por Node, confirmar alcance con el dev antes de rechazar ([alcance acordado](../../00-reglas-qa/criterios-y-veredictos.md)).

## Rutas relevantes conocidas

| Ruta | Uso |
|---|---|
| `GET /api/v1/auth/change-user/<UserId>` | Cambio de condominio/usuario (lo usa Angular). Con Bearer en api-vvk o en Node local `:3000`. |
| `POST /api/v1/verify` {CondoId, Email} | Inicio de autorregistro en el directorio (envía correo con token). |
| `send-multi-edo-cta` | Envío masivo de estados de cuenta desde Angular. |
| `createPasses` | Pases de visita desde la app (en logcat aparece como `'visitData'`). |
| `hello` | Igual que en Nest, **inserta permisos faltantes en `acl_userfunciones`** (escribe). |

## Cómo levantarlo local (sin escribir)

Detalle completo en [backend-nest/local-sin-escribir.md](../backend-nest/local-sin-escribir.md). Lo específico de Node: ‹historical · qa-local-node-nest-sin-escribir.md›

- `.env`: lo pasa el equipo de backend; al de Node le faltan `JWT_SECRET` y `JWT_SECRET_MOVIL` (se copian del de Nest). Node toma la base de AWS Secrets Manager con `~/.aws` (es decir, **producción**).
- No trae `package-lock`: copiar el `package-lock.json` de un worktree previo y `npm ci`. Con `npm ci --ignore-scripts` faltan binarios nativos → `npm rebuild` (bcrypt, canvas).
- `node index.js` escucha en **3000 fijo**. Para correr `master` en paralelo: precarga que reasigna `net.Server.listen` (`QA_PORT=3002`).
- Crons: comentados en Node.
- Bloqueo de escrituras: precarga que parchea `query`/`execute` de `mysql/lib/Connection.js`. Correo: envolver `mailgun-js`.

## Cómo se prueba

- Por API: [50-estrategias-prueba/api](../../50-estrategias-prueba/api/README.md). Desde el navegador, api-vvk responde **500 "Not allowed by CORS"** a `localhost:4200`: usar proxy con `Origin: https://test.vivook.com` ([web-angular](../web-angular/README.md)).
- Paridad de un endpoint migrado: mismo input → misma salida y mismos efectos que el equivalente de Nest ([code-review](../../50-estrategias-prueba/code-review/README.md)).
- Cualquier caso que escriba vía Node: local con precargas, nunca en test.vivook.com sin OK ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).

## Dependencias

- BD de producción (MySQL), Mailgun (`mailgun-js`), AWS Secrets Manager.
- Consumidores: [web-angular](../web-angular/README.md) (`apiURL`), [legacy-php-mithril](../legacy-php-mithril/README.md) (Mithril), [mobile](../mobile/README.md) (la app release y debug siguen en api-vvk para Node).

## Riesgos y trampas conocidas

- Probar en test una pantalla que usa Node = escribir en producción (correos, notificaciones y datos reales).
- `hello` escribe permisos faltantes; un "solo lectura" que llama a `hello` no es solo lectura.
- Puerto fijo 3000 y sin package-lock: dos Node en paralelo necesitan precarga.
- El repo de QA describe api-vvk como "Legacy (Express/Phalcon), sesión PHP"; la referencia de plataforma lo describe como `vivook2020-node` (Express). Ver contradicciones en [docs/migration/parts/proyectos.md](../../docs/migration/parts/proyectos.md).
