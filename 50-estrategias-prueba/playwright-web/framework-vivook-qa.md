---
id: strat-playwright-web-framework
title: Framework Vivook-QA (Playwright) — estructura, comandos, convenciones y CI
category: test-strategy
projects: [web-angular, legacy-php-mithril, backend-nest, backend-node, aria]
tags: [playwright, framework, vivook-qa, ci, pr-smoke, convenciones, comandos]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/README.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/COMMANDS.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/ONBOARDING.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/PLAYBOOK.md
    note: estructura de archivos, variables de entorno, ejecución de specs
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/ci/INTEGRACION-EQUIPO-DEV.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/ci/qa-pr.yml
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/por-que-existe.md
    note: propósito, límites y decisiones pendientes del framework
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [strat-playwright-web, strat-playwright-web-protocolos, strat-playwright-web-gotchas]
---

# Framework Vivook-QA (Playwright)

Suite de QA automatizado de la webapp: Playwright sobre la web, pruebas de contrato contra los dos backends y protocolos de exploración/documentación. Repositorio `AGS-Vivook/Vivook-QA` (en la documentación también aparece con la carpeta local `playwright-ai`). Todo lo de este documento es `documented` según los docs del repo con fecha de archivo 2026-10-22; no se ejecutó nada durante la migración.

## Para qué existe (resumen de `docs/por-que-existe.md`)

- Lo que se rompe en una migración (paridad) no se ve leyendo un diff: aparece al ejecutar y comparar contra lo anterior. Ejemplos reales en el [inbox de hallazgos](../../inbox/pendientes-de-validacion/estrategias-hallazgos-y-mapa-vivook-qa.md).
- El inventario de migración Node→Nest se desactualiza: el escáner de endpoints (Maullido Feroz) contrasta la plataforma real; la corrida completa tarda ~40 min y en su primera ejecución encontró 11 discrepancias (2026-09-11).
- Recorrer con el rol equivocado (URL directa) encuentra una clase de defecto que nadie busca.
- Lo que **no** resuelve: no sustituye revisión de código ni aprobación humana; no prueba lo que nadie escribió como criterio; no cubre PHP desde CI; no hay ambiente aislado; no es semáforo bloqueante.
- Decisiones pendientes registradas en la fuente: encender el workflow de CI en `vivook-angular` y decidir dónde vive el catálogo Supabase (hoy en una cuenta personal de capa gratuita).

## Stack

Playwright 1.60, TypeScript 5.x, Node 20 en CI, Supabase solo para los protocolos (la suite de PR no lo necesita).

## Estructura

```
test/
  fixtures/users.json          # credenciales (gitignored; plantilla users.example.json)
  fixtures/users.ts            # getUser(), getAuthFile(), getAllProfiles()
  helpers/urls.ts              # URLs centralizadas
  .auth/                       # sesiones cacheadas (gitignored)
  global-setup.ts              # login del perfil admin principal
  global-setup.pr.ts           # login para la suite de PR (navega a ${BASE}/sessions/signin)
  *.spec.ts                    # tests sueltos por flujo
  kronos/<modulo>-tests.spec.ts  # suite NEMESIS, un spec por módulo
scripts/
  kronos/ (scout.ts, supabase-client.ts, migrate.ts, migrate.sql)
  maullido-feroz/<modulo>.ts, juego-de-gemelas/, visual-baseline/, bola-de-nieve/
  guias/ (_template.html, _helpers.ts, _builder.js, <guia>/)
  <ticket>/                    # scripts desechables de un ticket
reports/                       # kronos/, godin/, pr-smoke/, guias/, bdn-log.json
docs/                          # documentación técnica por módulo
playwright.pr.config.ts        # suite pr-smoke
```

## Instalación

```bash
npm ci
npx playwright install chromium
cp .env.example .env
```

Al 2026-10-22 la copia local del repo no estaba configurada (sin `node_modules`, `.env` ni `users.json`): antes de correr nada hay que pedir ambos archivos. ‹historical · inbox/pendientes-de-validacion/plataforma-automatizacion-web.md›

Dos cosas no están en el repo y las entrega quien administra el framework: credenciales de usuarios de prueba (`test/fixtures/users.json`) y variables de conexión (`.env`). Ambas en `.gitignore`; en CI van como secretos. Entre los usuarios está la **cuenta de QA dedicada**, administradora de Las Nuevas Vegas, con un solo perfil (sin modal de selección). ‹dato restringido: la dirección de la cuenta no se versiona›

Variables de entorno: `VIVOOK_BASE_URL` (base de la app por ambiente), `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_DB_URL` (DDL), `KRONOS_TARGET_URL`, `KRONOS_MODULE_NAME`, `GODIN_MODULE_NAME`, `GODIN_PAGE_ID`, `GODIN_USER_ROLE`, `MF_TARGET_URL`, `MF_MODULE_A/B`, `MF_RUN_A/B`.

## Sesiones y autenticación

- `global-setup` hace login una vez y guarda `storageState` en `test/.auth/*.json`; los specs lo reutilizan. Sesión válida 1 hora; si falla con "sesión expirada", borrar el archivo y volver a correr.
- `global-setup` solo cubre el perfil admin principal. Scripts multi-perfil usan `loginIfNeeded()`: abre ventana **headed** solo si no hay sesión o tiene más de 1 hora, guarda `storageState` y el resto corre headless. Importar `chromium` desde `playwright`, no desde `@playwright/test` (en 1.59/1.60 el fixture `browserType` no está disponible en tests).
- Tests de login sobrescriben el estado: `test.use({ storageState: { cookies: [], origins: [] } })`.
- reCAPTCHA: si aparece, lo resuelve una persona en la ventana headed. La fuente indica que en previews no está activo; el doc de CI pide al equipo desactivarlo o usar la clave de test de Google en previews (ver contradicciones).
- ts-node: `require('.../fixtures/users')` sin extensión resuelve al `.json`, no al `.ts`: poner la extensión.

## Comandos

| Qué | Comando |
|---|---|
| Todo | `npx playwright test` |
| Un spec | `npx playwright test test/<spec>.spec.ts` |
| Suite de regresión completa (producción) | `npx playwright test test/kronos/` |
| Spec NEMESIS de un módulo | `npx playwright test test/kronos/<modulo>-tests.spec.ts` (**sin** `--reporter=list`) |
| Filtrar por nombre | `npx playwright test --grep "Comunicación"` |
| UI interactiva (debug) | `npx playwright test --ui` |
| Suite PR-safe contra un preview | `VIVOOK_BASE_URL=https://<preview>/2025 npx playwright test --config=playwright.pr.config.ts` |
| Ídem en PowerShell | `$env:VIVOOK_BASE_URL="https://<preview>/2025"; npx playwright test --config=playwright.pr.config.ts` |
| Sincronizar specs al catálogo | `npm run catalog:backfill-scripts` (idempotente; correr antes del commit de un spec nuevo) |
| Migrar tablas del catálogo | `npm run kronos:migrate` |

`--reporter=list` en la línea de comandos **reemplaza** los reporters del config: en specs NEMESIS desactiva el reporter que sincroniza ACs con Supabase.

### Specs y scripts existentes (según `COMMANDS.md`)

| Área | Spec/script | Escribe |
|---|---|---|
| Login | `test/signin.spec.ts` (validaciones, credenciales inválidas, happy path) | No |
| Comunicación | `comunicacion-post.spec.ts` (crea un post y valida endpoints), `bulk-posts.spec.ts` (10 posts), `bulk-30-posts-masivos.spec.ts` (3 admins, 10 c/u, urgente con imagen), `delete-last-post.spec.ts`, `delete-bulk-posts-masivos.spec.ts` (idempotente) | Sí: posts reales |
| Comunicación preview PR848 | `bulk-posts-pr848.spec.ts`, `5-posts-urgentes.spec.ts`, `bulk-encuestas-pr848.spec.ts` (50 encuestas), scouts `scout-pr848-full`, `scout-signin-pr848`, `scout-encuestas-pr848` | Sí (BD de producción) |
| Tickets | `vivook-ticket.spec.ts` (ticket sin adjunto) | Sí |
| Permisos | `explore-vigilante.spec.ts` (módulos accesibles del perfil vigilante) | No |
| Aria/dIAna local | `diana-api-scout.spec.ts`: 25+ preguntas (incomes, expenses, charges, account_statement, access_logs, facilities, residents, condo_info, taxes, off_topic) contra el front local en puerto 5173; reporte `reports/diana-scout-YYYY-MM-DD_HH-MM.md` | No |
| Encuestas | `scripts/maullido-feroz/encuestas.ts` (scout de endpoints a Supabase; `MF_TARGET_URL` para preview) | No (solo catálogo) |
| IA en posts | `scripts/crear-9posts-ia.ts`: crea posts, pulsa "Mejorar con IA" por tono (Formal/Amigable/Urgente) y compara texto. 5xx → revisar `POST api-nst…/ai/rewrite-post` | Sí: posts `[KRONOS]` |

Ver [Aria](../../20-proyectos/aria/README.md) para el contexto de dIAna.

## Convenciones

- Conventional Commits (`feat(scope):`, `fix(scope):`, `test:`).
- Un spec por módulo en `test/kronos/<modulo>-tests.spec.ts`; el sufijo `-tests` marca los que sincronizan al catálogo. Tests nombrados `AC1 — …`, `AC2 — …` para que el reporter los asocie.
- Un AC verifica **contrato y estructura**, no el texto exacto de una etiqueta.
- Datos de prueba prefijados `[PRUEBA QA]`; sin borrado automático.
- Scripts de un ticket en `scripts/<ticket>/`, desechables; lo que merece sobrevivir se promueve a `test/` o a un protocolo.
- Se versiona: scripts de protocolo re-ejecutables, specs y análisis del catálogo. No se versiona: diagnósticos puntuales, reportes con datos de residentes, capturas y videos.
- Credenciales: el riesgo es la exposición. Viven en secretos del entorno y nunca deben ser visibles ni copiables desde la interfaz que use una persona. No construir listas de acciones prohibidas como sustituto: el alcance de la cuenta y del condominio de pruebas delimita lo seguro.
- Guías de usuario: `.html` versionado en `scripts/guias/` ([guías](guias-de-usuario.md)).
- Documentos compartidos (hojas de cálculo): descargarlos y parsearlos (`openpyxl`, `pandas`), no navegarlos con clics; Google Sheets se dibuja en canvas y un clic mal colocado sobrescribió el título de un módulo de un documento del equipo.
- Feedback visual que no converge tras una o dos rondas: pedir captura anotada; manda sobre cualquier medición propia (`getComputedStyle`).
- Publicar hacia afuera (Jira, Confluence, canales) requiere aprobación explícita de una persona ([evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md)).
- Reportar estado real: separar cerrado y verificado / construido sin validar / roadmap.

## CI: suite `pr-smoke` en PRs de `vivook-angular`

Solo `vivook-angular` genera preview por PR (Firebase Hosting), así que es el único repo donde aplica. Plantilla: `docs/ci/qa-pr.yml` → `.github/workflows/qa-pr.yml`.

| Área | Spec | Validaciones aprox. |
|---|---|---|
| Login | `test/signin.spec.ts` | UI, validaciones, credenciales inválidas, happy path |
| Comunicación | `kronos/comunicacion-tests` | ~15 |
| Tickets | `kronos/listado-tickets-tests` | ~8 |
| Reservas | `kronos/instalaciones-tests` + `calendario-eventos-tests` | ~11 |
| Estado de cuenta | `kronos/estado-cuenta-individual` + `masivo` | ~20 |
| Control de accesos | `kronos/accesos-bitacora` + `accesos-config` | ~21 |
| API pública | `kronos/api-publica-tests` | ~10 |

Funcionamiento del workflow (`pull_request`: opened, synchronize, reopened; `ubuntu-latest`, 45 min):

1. Resuelve la URL del preview leyendo los comentarios del PR (regex `https://<x>--<y>.web.app…`), del más reciente al más antiguo, con hasta 20 intentos cada 30 s (10 min). El hash final de la URL es aleatorio por deploy.
2. Clona `AGS-Vivook/Vivook-QA` con el secreto `QA_REPO_TOKEN` (PAT fine-grained *Contents: Read* o token de GitHub App; el `GITHUB_TOKEN` no alcanza otro repo privado).
3. `npm ci`, `npx playwright install --with-deps chromium`, escribe `test/fixtures/users.json` desde el secreto `VIVOOK_USERS_JSON`.
4. Corre `playwright.pr.config.ts` con `VIVOOK_BASE_URL` = URL del preview. Sin variables de Supabase, el reporter NEMESIS se autodesactiva: nada del run efímero se persiste.
5. Sube `reports/pr-smoke/` como artifact `qa-smoke-report` (14 días).

Requisitos del ambiente de PR (responsabilidad de desarrollo): reCAPTCHA desactivado o con clave de test; la BD debe tener Las Nuevas Vegas con el admin de QA (si no, falsos rojos); la URL de Firebase es la raíz (sin `/2025`). El check es **informativo, no bloqueante**. Check rojo: revisar el artifact (HTML con captura y video); si parece de ambiente (datos faltantes, preview caído), reintentar antes de asumir regresión. Dudas y falsos positivos: responsable de QA del framework.

No hace: persistir en Supabase, cubrir PHP/Mithril, comparar contratos PR vs producción (Juego de Gemelas sigue manual/asistido).

## Qué no hay

Ambiente de pruebas aislado; cobertura de PHP con URL fija desde la suite de PR; reportes y evidencias de auditorías puntuales (no viven en el repo).

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| reCAPTCHA en previews | "Activo solo en producción; por eso el login automatizado funciona en previews" (`CLAUDE.md`) | "Con reCAPTCHA de producción el login automatizado puede fallar de forma intermitente"; se pide desactivarlo o usar clave de test (`docs/ci/INTEGRACION-EQUIPO-DEV.md`) | pendiente; ambas del 2026-10-22. Puede ser que el doc de CI describa un requisito y `CLAUDE.md` el estado observado. |
| Cantidad de specs NEMESIS | "36 specs en `test/kronos/`" (`PLAYBOOK.md`) | "132 specs" (`CLAUDE.md`) | pendiente; probablemente crecimiento no actualizado en el PLAYBOOK. |
| Estado de NEMESIS | "🔜 Pendiente" (`KRONOS.md`) | "✅ Activo" (`PLAYBOOK.md`, `CLAUDE.md`) | pendiente; `KRONOS.md` parece anterior. |
| Ambiente | "No existe staging" | QA de tickets usa test.vivook.com / api-test ([ambientes](../../10-plataforma/ambientes.md)) | pendiente |
