---
id: strat-api-qa-local
title: QA local de node/nest (y fronts) contra la base de producción sin escribir ni enviar
category: test-strategy
projects: [backend-node, backend-nest, web-angular, legacy-php-mithril, mobile, monato]
tags: [local, node, nest, precarga, mailgun, bloqueo-escrituras, mariadb, e2e, monato]
sources:
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: AGSVK-5561, 5327, 5566, 5792, 5829, 5459, 5560
documented_at: 2026-11-30
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [strat-api, strat-playwright-web-tecnicas-navegador, strat-mobile]
---

# QA local de node/nest sin escribir

Probado entre el 2026-11-10 (AGSVK-5561) y el 2026-11-30 (AGSVK-5459). Todo `historical`. Objetivo: ejecutar el SQL y la lógica reales de un PR contra la base de producción sin escribir datos ni mandar correos o push reales.

## Preparación

- Repos en `Development/Repositories`; ramas del PR en **worktrees en el scratchpad**, clonando por HTTPS (`gh auth setup-git`).
- `.env`: los entrega el dev (archivos "env node" y "env nest"). Al de node le faltan `JWT_SECRET` y `JWT_SECRET_MOVIL`: se copian del de nest. Node toma la base desde AWS Secrets Manager con las credenciales de `~/.aws`. Ningún valor se versiona ni se imprime.
- Instalar: `npm ci --ignore-scripts` deja sin binarios nativos → `npm rebuild` (bcrypt, canvas). `vivook2020-node` no trae `package-lock`: copiar uno de un worktree previo y `npm ci` (AGSVK-5327). Los `node_modules` de scratchpads viejos quedan incompletos (Windows limpia Temp): reinstalar, no enlazar.
- Arranque: nest `node dist/src/main.js` (3001); node `node index.js` (3000 fijo). Para correr master en paralelo, precarga que reasigna `net.Server.listen` (`QA_PORT=3002`).
- `nest-api` de `testing/backend` (con MON-3) exige `MONATO_BASE_URL` (https), `MONATO_CLIENT_ID`, `MONATO_API_KEY`, `MONATO_CLIENT_SECRET`: en local se ponen falsos. Ver [Monato](../../20-proyectos/monato/README.md).

## Crons

Node los tiene comentados. Los de Nest se saltan si `NODE_ENV` ≠ `production`, **salvo** cobranza (8:30) y alerta Pinpeo (9:00): apagar el proceso al terminar.

## Precargas (`node -r <precarga>`)

| Precarga | Qué hace | Ticket |
|---|---|---|
| `mail-redirect.js` | Envuelve `mailgun-js` (node) y `mailgun.js` (nest): cambia destinatarios por el alias QA de la persona operadora (`+qa<ticket>`), quita cc/bcc y guarda el HTML | 5561 |
| Tablas simuladas | Reescribe solo las consultas a tablas que no existen (p. ej. `monato_*`) por subconsultas `SELECT … UNION ALL`, envolviendo `db.query` (node) y `BaseRepository.query/queryOrThrow` (nest). MySQL ejecuta el SQL real del PR sin escribir. Preferible a insertar filas en producción | 5561 |
| Bloqueo genérico de escrituras | Parchea `query`/`execute` del driver: `mysql/lib/Connection.js` (node) y `mysql2/lib/base/connection.js` (nest) | 5566 |
| Log de escrituras | Guarda cada INSERT/UPDATE/DELETE en `jsonl` y responde un resultado falso; con variables de entorno fuerza fallas (INSERT del log, error de SQL no de conexión → 500) | 5792 |
| `qa-preload.js` | mailgun.js falso + firebase-admin falso + bloqueo de escrituras + log de SQL (reutilizable) | 5829 |
| `qa-preload-bdcaida.js` | Simula BD caída: `QA_FAIL=ECONNREFUSED|PROTOCOL_CONNECTION_LOST`, `QA_FAIL_MATCH` (regex), cuenta intentos en `writes.jsonl`; `QA_REAL_WRITES=1` deja pasar escrituras reales con correo/push falsos (solo con autorización). Con `run-modes.sh` / `probe.js` | 5459 |
| Log de SQL + Mailgun falso | Para comparar la rama contra master | 5327 |

Trampa: en mysql2 hay que cargar el módulo por **ruta absoluta** (`dirname(require.resolve('mysql2/package.json'))`); `require('mysql2/lib/...')` falla por `exports` y la precarga queda sin efecto **sin avisar**. Registrar "patched" al arrancar y comprobarlo.

Las copias de estos scripts están en las carpetas `QA REVIEW/evidencia-AGSVK-<n>/` (fuera de esta base).

## Procesos que necesitan escribir

Base desechable con MariaDB de XAMPP (AGSVK-5560, `nest-monato`): `mysql_install_db.exe --datadir=<scratchpad>`, `mysqld.exe --no-defaults --port=3306 --bind-address=127.0.0.1`; aplicar la migración del repo + tablas de apoyo `condo`/`apartment` con `INT UNSIGNED`. Nest usa el puerto 3306 fijo (no hay `DB_MAIN_PORT`). `.env` aparte, solo con la base local.

## Tests del repo

`npm run test:e2e` aborta sin `.env.test`: `cp .env.test.example .env.test` (hosts locales); las suites con todo simulado corren sin MySQL (AGSVK-5829). La falta de test automatizado no bloquea por sí sola ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Llamadas

- curl contra node: `app-token: <jwt>`. Contra nest: `Authorization: Bearer <jwt>`. Tokens firmados: [API](README.md#tokens).
- Git Bash: `MSYS_NO_PATHCONV=1` y `pwd -W` para rutas con espacios.
- La base de producción no se consulta directamente: datos por las rutas de la app.

## Fronts locales

- **Angular:** `master` ya apunta a localhost:3000/3001 (`ng serve`). Variante sin backends locales: [Angular local contra test](../playwright-web/tecnicas-en-navegador.md#angular-local-contra-backends-de-test).
- **Mithril:** `vivook-mas` + submódulo por HTTPS, `node build.js development`, puerto 8080; toma `localStorage['vvk:token']`. El login en `localhost:8080` deja el token y redirige a `webapp.vivook.com`: volver a `localhost:8080/financiero.html#!/...`. El bundle truena sin `gtag` → stub en `public/*.html`. Estado de cuenta en `index.html#!/estado-cta?apptoId=`; a veces hay que recargar.
- `test.vivook.com` no puede llamar a `localhost` (Private Network Access): sacar el token y usar curl, o usar los fronts locales.
- **App móvil contra node local:** debug con `localEnvironment` = localhost:3000 compilada en ruta corta (`C:\q61`; `subst` no sirve), `-PreactNativeArchitectures=x86_64`, `adb reverse` 3000/3001/8081. El AVD con Play tiene la app de producción y no deja downgrade: usar `QA_LowRAM_2GB`. Ver [mobile](../mobile/README.md).
