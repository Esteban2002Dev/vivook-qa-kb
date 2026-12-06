---
id: proj-backend-nest-local
title: Node y Nest en local sin escribir datos ni mandar correos
category: project
projects: [backend-nest, backend-node, web-angular, legacy-php-mithril, mobile]
tags: [local, precarga, mailgun-falso, mariadb, sin-escrituras, e2e]
sources:
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: fuente principal (AGSVK-5561, 5327, 5566, 5792, 5829, 5459)
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: MariaDB desechable, DB_MAIN_PASSWORD vacío, CA local para TLS, MariaDB 10.4 FOR SHARE
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest, proj-backend-node, proj-monato]
---

# Node y Nest en local sin escribir datos ni mandar correos

> La estrategia de prueba asociada está en [50-estrategias-prueba/api/qa-local-node-nest-sin-escribir.md](../../50-estrategias-prueba/api/qa-local-node-nest-sin-escribir.md) (parte estrategias). Este documento es la referencia técnica del proyecto; si difieren, registrar la diferencia.

Por qué existe: Node no tiene test y la BD de test es la de producción ([ambientes](../../10-plataforma/ambientes.md)). Para probar un PR que escribe o envía correos se corre el backend en local contra la base de producción **con precargas que bloquean escrituras y correos**, o contra una base desechable. Primero se probó en AGSVK-5561 (10/11/2026). La regla de no mandar correos ni notificaciones está en [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).

## Preparación

| Paso | Detalle |
|---|---|
| Código | Worktrees de las ramas del PR en el scratchpad, clonando por **HTTPS** (`gh auth setup-git`); el remoto SSH del clon local falla. |
| `.env` | Los pasa el equipo de backend (archivos "env node" y "env nest"). Al de Node le faltan `JWT_SECRET` y `JWT_SECRET_MOVIL`: copiarlos del de Nest. Nunca versionar ni pegar valores. |
| Instalar | `npm ci --ignore-scripts` deja sin binarios nativos → `npm rebuild` (bcrypt, canvas). Los `node_modules` de scratchpads viejos quedan incompletos (Windows limpia Temp): reinstalar en vez de enlazarlos. |
| Arrancar | Nest: `node dist/src/main.js` (3001). Node: `node index.js` (3000). |
| `nest-api` de `testing/backend` | Desde MON-3 exige `MONATO_BASE_URL` (https), `MONATO_CLIENT_ID`, `MONATO_API_KEY`, `MONATO_CLIENT_SECRET`: en local poner valores falsos. |
| Crons | Node los tiene comentados; Nest los salta si `NODE_ENV` ≠ `production`, salvo cobranza 8:30 y alerta Pinpeo 9:00 (apagar al terminar). |
| Git Bash | `MSYS_NO_PATHCONV=1` (si no, `/api/...` se vuelve `C:/Program Files/Git/api/...`) y `pwd -W` para rutas de `node -r` con espacios. |

## Precargas (`node -r <archivo>`)

| Precarga | Qué hace | Trampa |
|---|---|---|
| `mail-redirect.js` | Envuelve `mailgun-js` (Node) y `mailgun.js` (Nest): cambia destinatarios por el alias QA del ticket, quita cc/bcc y guarda el HTML. Alternativa: Mailgun falso que no envía. | — |
| Bloqueo de escrituras | Parchea `query`/`execute` del driver: `mysql/lib/Connection.js` (Node) y `mysql2/lib/base/connection.js` (Nest). Guarda cada INSERT/UPDATE/DELETE en jsonl y responde un resultado falso. Con variables de entorno puede forzar fallas (INSERT del log, error de SQL que no sea de conexión → 500). | En mysql2 hay que cargarlo por **ruta absoluta** (`dirname(require.resolve('mysql2/package.json'))`): `require('mysql2/lib/...')` falla por `exports` y la precarga queda sin efecto **sin avisar**. Registrar "patched" al arrancar. |
| Tablas que no existen (p. ej. `monato_*`) | Reescribe solo las consultas de esas tablas por subconsultas `SELECT … UNION ALL` (envolviendo `db.query` de Node y `BaseRepository.query/queryOrThrow` de Nest). MySQL ejecuta el SQL real del PR y no se escribe nada. Preferible a insertar filas en producción. | Los valores llegan posicionales (`?`). |
| Precarga reutilizable (AGSVK-5829) | mailgun.js falso + firebase-admin falso + bloqueo de escrituras + log de SQL. Copia en `QA REVIEW/evidencia-AGSVK-5829/qa-preload.js`. | — |
| BD caída (AGSVK-5459) | `QA REVIEW/evidencia-AGSVK-5459/qa-preload-bdcaida.js`: `QA_FAIL=ECONNREFUSED|PROTOCOL_CONNECTION_LOST`, `QA_FAIL_MATCH` (regex), cuenta intentos en `writes.jsonl`; `QA_REAL_WRITES=1` deja pasar escrituras reales con correo/push falsos. Más `run-modes.sh`/`probe.js`. | — |
| Escrituras en `condo_logs` (AGSVK-5792) | Igual que el bloqueo, para revisar las filas que escribiría un endpoint. Scripts en `QA REVIEW/evidencia-AGSVK-5792`. | — |
| Puerto alterno (Node) | Reasigna `net.Server.listen` (`QA_PORT=3002`) para correr `master` en paralelo. | Node escucha en 3000 fijo. |
| Comparar contra `master` | Precarga que registra el SQL formateado + Mailgun falso. | — |

## Tokens

- `login-condo` con JWT firmado con `JWT_SECRET` del env de Nest: sirve en local y en api-test sin que la persona inicie sesión (AGSVK-5459, 5792). Autorización y reglas en [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md); IDs en [60-datos-qa](../../60-datos-qa/entornos-autorizados.md).
- curl contra Node: cabecera `app-token: <jwt>`.

## Base desechable (procesos que escriben)

Para procesos que escriben (p. ej. `nest-monato`, AGSVK-5560) o cuando no basta bloquear:

1. MariaDB de XAMPP: `mysql_install_db.exe --datadir=<scratchpad>` y `mysqld.exe --no-defaults --port=3306 --bind-address=127.0.0.1`.
2. Aplicar la migración del repo + tablas de apoyo (`condo`/`apartment` con `INT UNSIGNED`). La estructura se puede copiar de producción con `SHOW CREATE TABLE` (cambiar `utf8mb4_0900_ai_ci`); `sql_mode=''` como producción.
3. `.env` aparte solo con la base local.

Trampas:

- **Nest usa el puerto 3306 fijo** (no hay `DB_MAIN_PORT`).
- **Si `DB_MAIN_PASSWORD` va vacío, Nest ignora `DB_MAIN_*` y va a AWS Secrets Manager = producción.** Crear un usuario con contraseña.
- S3Service exige llaves AWS: poner falsas.
- MariaDB 10.4 no tiene `FOR SHARE`: la precarga lo traduce con `QA_MARIADB_COMPAT=1`.
- Consultas reales de solo lectura: pool a la base con `SET SESSION TRANSACTION READ ONLY`.
- El modo automático de Claude bloquea consultas directas a la base de producción: sacar datos por las rutas de la propia app.

## Pruebas automatizadas del repo

- `npm run test:e2e` aborta sin `.env.test` → `cp .env.test.example .env.test` (hosts locales; las suites con todo simulado corren sin MySQL). AGSVK-5829, 27/11/2026.
- Mutaciones con jest: ver [README](README.md#cómo-se-prueba).

## Fronts locales contra estos backends

- Angular `master` ya apunta a `localhost:3000/3001` ([web-angular](../web-angular/README.md)).
- Mithril local en 8080 ([legacy-php-mithril](../legacy-php-mithril/README.md)).
- App debug contra `localhost:3000` ([mobile](../mobile/emulador-y-builds.md)).
- El navegador no deja que `test.vivook.com` llame a `localhost` (Private Network Access): sacar el token y usar curl, o usar los fronts locales.
