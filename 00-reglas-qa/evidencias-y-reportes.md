---
id: qa-evidencias-y-reportes
title: Evidencias, comentarios en Jira y reportes de QA
category: qa-rule
domain: null
projects: []
tags: [evidencia, jira, comentarios, adjuntos, reportes, tablas]
sources:
  - type: memory
    reference: mem-qa-review/comentarios-jira-con-tablas.md
  - type: memory
    reference: mem-qa-review/comentarios-jira-sin-marca-claude.md
  - type: memory
    reference: mem-qa-review/adjuntar-evidencia-jira-chrome.md
  - type: memory
    reference: mem-qa-review/alcance-qa-solo-lo-reportado.md
    note: tabla de observaciones con prioridad
  - type: memory
    reference: mem-qa-review/alcance-acordado-por-dev.md
    note: sección "Alcance revisado"
  - type: memory
    reference: mem-qa-review/replicar-bug-natural-no-forzado.md
  - type: memory
    reference: mem-qa-review/correo-formato-mejorable-rechaza.md
  - type: memory
    reference: mem-qa-review/rotacion-secretos-pendiente-no-rechaza.md
  - type: memory
    reference: mem-qa-review-claude/qa-workspace-folder.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
    note: sección "Evidencia que espera un comentario QA"
  - type: skill
    reference: skill-test-plan/template.md
    note: sección Evidencia del checklist pre-PR
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
    note: qué se versiona y qué no; guías de usuario
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [qa-criterios-y-veredictos, qa-flujo-de-qa, qa-preferencias-del-operador]
---

# Evidencias, comentarios en Jira y reportes

## Qué debe traer un comentario de resultados

| Bloque | Contenido |
|---|---|
| Entorno | App/build (en móvil `versionName` y `versionCode` del APK), dispositivo o navegador, condo, usuarios, fecha |
| Revisión humana | Si aplica: ⚠️ con la lista concreta de qué mirar y contra qué ([C9](criterios-y-veredictos.md#c9-revisión-humana-pendiente)) |
| Alcance revisado | Qué quedó fuera por acuerdo documentado y quién/cuándo lo acordó ([C3](criterios-y-veredictos.md#c3-alcance-recortado-por-acuerdo-documentado)) |
| Resultados | Por caso: resultado (✅ / ❌ / ⚠️ / ⏸ / fuera de alcance) y evidencia (captura, log, request/response) |
| Observaciones | Tabla con prioridad ([C2](criterios-y-veredictos.md#c2-observaciones-con-prioridad)) |
| Pendientes | ⏸ con qué falta, responsable y cómo se valida (p. ej. rotaciones de secretos, casos que envían notificaciones) |

Evidencia útil por superficie:

| Superficie | Qué capturar |
|---|---|
| Web | Pestaña Red (endpoint, status, payload) y consola |
| Móvil | Logcat: `ReactNativeJS` (llamadas de la app, p. ej. `{ limit: 20, offset: 0 }`); `RNFirebaseMsgReceiver: broadcast received` y `onMessageReceived` para la llegada de push FCM (0 eventos = el backend no envió). Más en [mobile](../50-estrategias-prueba/mobile/README.md) |
| Correos | HTML real capturado con Mailgun falso; si se propone cambio, prototipo HTML + PNG sobre la misma plantilla ([C8](criterios-y-veredictos.md#c8-correos-formato-y-diseño)) |
| CSV/Excel | Archivo guardado por Excel como CSV UTF-8 (`SaveAs(..., 62)`) y resultado de importarlo con `soloValidar` ([P10](principios.md#p10-todo-csvexcel-se-valida-en-excel-real)) |
| Bug intermitente | Separar "se replicó de forma natural: sí/no" de "mecanismo confirmado forzándolo" ([P11](principios.md#p11-replicar-un-bug--que-ocurra-solo)) |

Además: separar en el reporte qué es del front y qué del back ([C7](criterios-y-veredictos.md#c7-bug-del-backend-en-un-ticket-de-front)); en el plan, cada caso que escribe dice qué se crea, dónde y quién lo ve.

Fuente: `reglas-qa.md` (Evidencia, flujo de ramas), memorias citadas en cada fila.

## Comentarios en Jira

### Siempre en tablas

| Comentario | Columnas |
|---|---|
| Plan de pruebas | `# · Dónde · Esperado` |
| Resultados | `# · Caso · Resultado · Evidencia` |
| Observaciones | `Dónde · Qué pasa · Impacto` — ver contradicción E1 |
| Adjuntos | `Archivo · Qué muestra` |

- **Por qué:** el 23/11/2026, en AGSVK-5719, se publicó con viñetas y el operador preguntó por qué ya no se usaban tablas; es el formato que espera.
- **Cómo aplicar:** armar el cuerpo en ADF con nodos `table` / `tableHeader` / `tableCell` desde el inicio.
- **Fuente:** `comentarios-jira-con-tablas.md` (2026-11-23).

### Publicar sin marca de agente

- **Qué:** los comentarios de QA no deben aparecer como subidos por medio de un asistente de IA (pedido del operador el 2026-12-04, AGSVK-5858). El conector MCP de Atlassian publica a través de una app OAuth y Jira lo marca así; desde la sesión del operador en su navegador sale como comentario normal suyo.
- **Cómo aplicar:** el MCP de Atlassian solo para **leer**. Para comentar, desde el navegador con la sesión del operador en `vivook.atlassian.net`:
  1. Verificar sesión: `GET /rest/api/3/myself` = 200.
  2. `POST /rest/api/3/issue/<KEY>/comment` con `Content-Type: application/json`, cabecera `X-Atlassian-Token: no-check` y cuerpo `{"body": <ADF>}`.
- **Fuente:** `comentarios-jira-sin-marca-claude.md` (2026-12-04). Preferencia personal también listada en [preferencias](preferencias-del-operador.md).

### Adjuntar evidencia

El conector MCP de Jira no sube adjuntos. Mecanismo que funcionó (AGSVK-5824, 01/12/2026), desde el navegador con la sesión del operador:

| Paso | Acción |
|---|---|
| 1 | Abrir el ticket; verificar sesión con `GET /rest/api/3/myself` = 200; crear con JavaScript un `<input type=file multiple>` con id y `aria-label` propios |
| 2 | Localizar ese input y subirle los archivos locales (máx. 10 MB por llamada) |
| 3 | En la página, `FormData` con cada archivo y `POST /rest/api/3/issue/<KEY>/attachments` con `X-Atlassian-Token: no-check`; devuelve un id por archivo. Quitar el input |
| 4 | En el comentario de resultados, enlazar cada adjunto como `https://vivook.atlassian.net/rest/api/3/attachment/content/<id>` en la tabla `Archivo · Qué muestra` |

Fuente: `adjuntar-evidencia-jira-chrome.md` (2026-12-01).

## Dónde se guarda la evidencia

- Por ticket: `vivook_work\QA REVIEW\AGSVK-<n> <título>\` con `README.md`, `comentario-QA-<fecha>.md` y `evidencias/` ([flujo](flujo-de-qa.md#dónde-vive-el-trabajo)).
- En el repo del framework de QA **no** se versionan: scripts de diagnóstico de un ticket, reportes con datos de residentes, capturas ni videos. Sí: scripts de protocolo re-ejecutables, specs y análisis del catálogo.
- Las guías de usuario paso a paso con capturas se entregan como `.html` versionado en el repo del framework (`scripts/guias/`), no como adjunto efímero.
- Fuente: `qa-workspace-folder.md`; `repo-vivook-qa-docs/docs/practicas-de-trabajo.md`.

## Checklist pre-PR del desarrollador

El checklist de la skill `test-plan` termina con una sección **Evidencia** (resultado general, casos que fallaron, ejecutado por y fecha) que el dev adjunta a su PR. Fuente: `skill-test-plan/template.md`, `README.md`.

## Material para terceros

Separar lo verificado, lo construido sin validar y lo que es roadmap ([P15](principios.md#p15-reportar-estado-real-no-visión)).

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| E1 | Tabla de observaciones `Prioridad · Observación · Detalle` (`alcance-qa-solo-lo-reportado.md`, 2026-10-30) | Tabla de observaciones `Dónde · Qué pasa · Impacto` (`comentarios-jira-con-tablas.md`, 2026-11-23) | Evolución del formato; la prioridad (Alta/Media/Baja) sigue siendo obligatoria por C2, así que una opción es `Prioridad · Dónde · Qué pasa · Impacto` | pendiente |
