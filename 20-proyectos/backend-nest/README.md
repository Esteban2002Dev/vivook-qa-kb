---
id: proj-backend-nest
title: Backend Nest (vivook-nest-api)
category: project
projects: [backend-nest]
tags: [nest, api-test, api-nst, jwt, migracion, jest, e2e]
repositories: [vivook-nest-api]
keywords: [nest, nestjs, api-test, api-nst, endpoint]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: descubrir rutas por el texto del 404
  - type: skill
    reference: skill-revisar-ticket/SKILL.md
    note: rama por defecto develop; testing/* no es producción
  - type: skill
    reference: skill-revisar-ticket/referencia/estado-por-ticket.md
    note: password-recovery movido a Nest (vivook-angular #1322)
  - type: memory
    reference: mem-qa-review/tickets-nest-seguridad-5262.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: AllExceptionsFilter, nest-monato, puerto 3306 fijo, DB_MAIN_PASSWORD vacío
  - type: memory
    reference: mem-qa-review/directorio-angular-ruta-y-7798.md
    note: PASSWORD_RECOVERY_EXCLUDED_CONDO_ID
  - type: memory
    reference: mem-qa-review/app-release-apunta-a-nest-prod.md
  - type: skill
    reference: skill-test-plan/SKILL.md
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest-local, proj-backend-node, proj-web-angular, proj-mobile, proj-monato]
---

# Backend Nest (`vivook-nest-api`)

## Qué es

El backend NestJS, destino de la migración desde [Node legacy](../backend-node/README.md). Es **el único backend con ambiente de test**.

| Dato | Valor |
|---|---|
| Repo | `AGS-Vivook/vivook-nest-api` |
| Rama por defecto (producción) | `develop` (no `master`); integración de test: `testing/backend`. `testing/*` no es producción. |
| Stack | NestJS (detección test-plan: `@nestjs/core`), MySQL (`mysql2`, `BaseRepository.query/queryOrThrow/queryWithConnection`), Mailgun (`mailgun.js`), firebase-admin, S3, crons con `SchedulerRegistry` |
| Módulos | En `src/` (catálogo por dominio en [30-dominios](../../30-dominios/)) |
| Procesos | `nest-api` (`dist/src/main.js`) y `nest-monato` (`main-monato.js`, ver [monato](../monato/README.md)) |
| Auth | JWT `Authorization: Bearer`. El payload trae `CondoId`, `UserId`, `UserIsAdmin`. |

‹documented · plataforma.md, skill-revisar-ticket/SKILL.md›

## Hosts por ambiente

| Host | Qué es | Uso en QA |
|---|---|---|
| `https://api-test.vivook.com` | Nest de test (`testing/backend`) | Aquí se prueban los PR de Nest: `https://api-test.vivook.com/api/...` |
| `https://api-nst.vivook.com` | Nest de producción | **Nunca** para probar un PR. El clasificador de Claude bloquea llamarlo. |
| `localhost:3001` | Nest local | Pruebas que escriben, con precargas ([local-sin-escribir.md](local-sin-escribir.md)) |

La BD de api-test **es la de producción**: los datos que se escriben en test son reales. Swagger JSON: `https://api-test.vivook.com/api-json`. api-test no expone versión. ‹documented · plataforma.md› ‹historical · monato-epica-5283-qa.md (24/11/2026)›

## Rutas relevantes conocidas

Prefijos con `--` son módulos migrados (p. ej. `/api/--tareas/`). Lista por uso de QA; la lógica va en los dominios.

| Ruta | Nota |
|---|---|
| `/api/v2/auth/login` | Login (lo usa la rama de Angular probada en AGSVK-5857). |
| `/api/v1/auth/password-recovery/{request,validate,reset}` | Recuperación de contraseña, movida de Node a Nest (vivook-angular #1322, AGSVK-5366, 22/10/2026). Excluye al condominio 7798 (`PASSWORD_RECOVERY_EXCLUDED_CONDO_ID = 7798`). |
| `/comunicacion/hello` | Devuelve el `data` que Angular guarda en `VVK_DATA`. **Inserta permisos faltantes en `acl_userfunciones`** (escribe). |
| `login-condo` | Los tokens se firman con `JWT_SECRET` del env de Nest; api-test los acepta (ver [tokens firmados](../../00-reglas-qa/seguridad-y-restricciones.md)). |
| `/api/--tareas/...`, `v2/admin/tasks`, `v2/admin/get/condos`, `PUT v2/admin/update/status/:id`, `config-employed` | Tickets (tareas). Detalles abajo. |
| `/api/--directorio-principal/{get/residents, update-user, request-access, reject}` | Directorio de residentes. |
| `/api/--financiero/{get/bank-statements-v2, add-empleado}` | Estados de cuenta / alta de empleado. |
| `/api/--reportes-financieros/{delete-cuota, delete-ingreso}` | Limpieza de movimientos de prueba. |
| `/api/--reportes/ingresos-egresos/<id>` | Estado de cuenta de una cuenta bancaria. |
| `/api/stp/pdf-clabes` | PDF de CLABEs (URL firmada). **El PDF escribe CLABEs faltantes en `stp_viviendas`.** |
| `/api/admin/monato/...` | Rutas de Monato (ver [monato](../monato/README.md)). |

### Tickets (`--tareas`) por rol (AGSVK-5262, PR #804, 27/11/2026)

‹historical · tickets-nest-seguridad-5262.md›

- Desde ese PR, **Nest lee el rol de la base** (`$ctx.$user`), no del token: se pueden probar roles cambiando el rol del usuario con un token de admin, sin otras cuentas.
- `update-user` usa `COALESCE`: lo que no se manda no cambia. `UserIsEmployed` no se puede cambiar en un usuario existente (solo `--financiero/add-empleado` crea uno nuevo, con otra contraseña, y Nest lo trata como otra persona).
- `config-employed` (asignar responsable) **no se deshace**: el responsable no se puede quitar y la primera asignación pone estatus D + StartDate. Regresar estatus con `PUT v2/admin/update/status/:id {status:'P'}`.
- `v2/admin/tasks` **se salta el primer elemento de `Condos`** (el front manda "Todos" primero): mandar `[{CondoId:'all'}, …]`.
- `v2/admin/get/condos` exige `UserType='A'` y admin: un empleado lo ve vacío.
- Las escrituras de residente sobre tickets ajenos las bloquea el modo automático aun con aprobación: se dan como snippet para la consola de la persona y se verifican después con admin.

Reglas de negocio de tickets: [30-dominios/tickets-incidencias](../../30-dominios/tickets-incidencias/README.md). IDs de tickets y usuarios de prueba: [60-datos-qa/entornos-autorizados.md](../../60-datos-qa/entornos-autorizados.md).

## Cómo levantarlo local

Ver [local-sin-escribir.md](local-sin-escribir.md): `.env`, instalación, precargas para correo y escrituras, MariaDB desechable, e2e y jest.

## Cómo se prueba

- Por API contra api-test: [50-estrategias-prueba/api](../../50-estrategias-prueba/api/README.md).
- Lectura del PR y paridad con Node: [50-estrategias-prueba/code-review](../../50-estrategias-prueba/code-review/README.md).
- Consumidores: buscar la ruta en `vivook-angular/src`, `mobile-canvas/src`, `testrn79/src` y `vivook-mas/src`; si una pantalla ya consume el endpoint, es regresión obligatoria; si ninguna lo consume, solo se prueba por API y se dice. ‹documented · skill-test-plan/SKILL.md›
- CA del tipo "las pruebas fallan si se quita la validación": mutación con worktrees detached + junction a `node_modules` (`New-Item -ItemType Junction`; `mklink` desde bash falla), `sed` por mutación y `jest --maxWorkers=1` de los specs del módulo (~8 min en paralelo; `jest src/tareas` completo ~7.5 min). Que falte un test automatizado no bloquea si lo demás funciona ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Dependencias

- MySQL de producción (o AWS Secrets Manager si la config local está incompleta), Mailgun, firebase-admin (push), S3, AWS.
- Consumidores: [web-angular](../web-angular/README.md), [mobile](../mobile/README.md), [crm](../crm/README.md) (rutas `admin/monato` con token de servicio), [monato](../monato/README.md).

## Riesgos y trampas conocidas

- **Descubrir si una ruta existe:** un 404 cuyo body dice `"Cannot GET/POST"` = ruta no registrada; un 404/403 sin ese texto = el handler existe y responde. El texto va al final del JSON: no truncar el body. ‹documented · repo-vivook-qa-docs/CLAUDE.md›
- **`AllExceptionsFilter` global** solo deja pasar `message`/`code`/`errores`: los campos extra de un `HttpException` (p. ej. `faltantes`, `errorCode`) no llegan al cliente. Revisarlo en cualquier ticket que dependa de campos extra en errores (AGSVK-5688, 19/11/2026). ‹historical · monato-epica-5283-qa.md›
- **Merge en `testing/backend` ≠ producción.** La app release llama a api-nst: si el fix solo está en testing, la app se comporta como producción ([mobile](../mobile/README.md)). Antes de probar una app contra un cambio de Nest, confirmar que llegó a `develop` y se desplegó.
- `hello` y el PDF de CLABEs escriben aunque parezcan lecturas.
- Crons: se saltan si `NODE_ENV` ≠ `production`, **salvo cobranza 8:30 y alerta Pinpeo 9:00**: apagarlos al terminar una corrida local.
- Node 22 local rompe 2 pruebas de formato de fecha ("a las") de nest-monato; CI usa Node 20 (27/11/2026).
