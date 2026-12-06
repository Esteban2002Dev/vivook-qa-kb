---
id: strat-manual
title: Estrategia MANUAL — plan de pruebas, revisión humana y verificación de entregables
category: test-strategy
projects: []
tags: [manual, plan-de-pruebas, revision-humana, evidencia, jira, estrategia]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/SKILL.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md
  - type: memory
    reference: mem-qa-review/adjuntar-evidencia-jira-chrome.md
  - type: memory
    reference: mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md
  - type: memory
    reference: mem-qa-review/replicar-bug-natural-no-forzado.md
  - type: memory
    reference: mem-qa-review/excel-csv-validar-formato.md
  - type: memory
    reference: mem-qa-review/correos-celular-tabla-sin-scroll.md
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [strat-manual-plan, strat-manual-entregables, strat-playwright-web, strat-mobile, strat-api, strat-code-review]
---

# Estrategia MANUAL

Ejecutor: **MANUAL**. Lo que requiere criterio o ojos de una persona, o una herramienta externa operada a mano: armar el plan de un ticket, revisar lo visual (pantalla, PDF, Excel, correo), validar entregables fuera de la app (Excel real, cliente de correo, herramientas de Google para SEO) y publicar evidencia. El flujo general de QA (link de Jira → plan → ejecución) está en [flujo de QA](../../00-reglas-qa/flujo-de-qa.md); aquí el cómo.

## Cuándo usarla

| Situación | Documento |
|---|---|
| Llega un ticket: armar el plan de casos | [plan-de-pruebas-ticket.md](plan-de-pruebas-ticket.md) |
| El ticket produce algo que una persona ve (pantalla, PDF, exportable/plantilla CSV-Excel, correo HTML, plantilla de WhatsApp), aunque diga "solo back" | Revisión humana: regla en [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md); qué mirar en [verificaciones de entregables](verificaciones-de-entregables.md) |
| CSV / Excel | [verificaciones de entregables](verificaciones-de-entregables.md#csv-y-excel) |
| Correos HTML (rediseño con tablas) | [verificaciones de entregables](verificaciones-de-entregables.md#correos-html) |
| SEO técnico (indexación, redirecciones, velocidad) | [verificaciones de entregables](verificaciones-de-entregables.md#seo-técnico) |
| Publicar resultados y adjuntar evidencia en Jira | [abajo](#adjuntar-evidencia-a-jira) |

## Precondiciones

- Ticket leído completo (descripción, CA, comentarios, adjuntos, PR) y alcance acordado ([criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md)).
- Ambiente y datos de QA definidos ([entornos autorizados](../../60-datos-qa/entornos-autorizados.md)).

## Procedimiento general

1. Plan con casos `Lee` / `Escribe` y `Origen` ([plan](plan-de-pruebas-ticket.md)).
2. **Orden de ejecución:** primero lo que se puede probar en el ambiente desplegado (api-test / test.vivook.com / crm3) sin esperar más de ~15 min por crons o colas; local (base desechable, servicios simulados) solo para lo no desplegado o lento. Decisión de la persona operadora del 2026-11-11 (AGSVK-5571, MON-4), tras haber probado MON-7 todo en local. Sigue valiendo no escribir de más: usar los datos de QA que indique el dev. ‹documented · mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md›
3. Ejecutar con la estrategia que toque ([PLAYWRIGHT](../playwright-web/README.md), [API](../api/README.md), [MOBILE](../mobile/README.md), [CODE_REVIEW](../code-review/README.md)).
4. Bugs intermitentes: "replicar" = que ocurra solo en condiciones reales; forzarlo solo confirma el mecanismo. Reportar ambos resultados por separado ([mobile](../mobile/README.md#procedimiento)).
5. Lo visual: preparar capturas/archivos y pedir la revisión a la persona; la IA no da ✅ visual. Cuando la persona confirma que ya lo revisó, se retira la marca ⚠️ y el veredicto queda según lo demás ([evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md)).
6. Resultados en tablas y veredicto según [criterios](../../00-reglas-qa/criterios-y-veredictos.md).

## Cómo evitar escribir en producción

Ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md). En lo manual: los casos que envían correos o notificaciones a terceros quedan pendientes salvo captura local; cambios temporales de configuración del condominio (p. ej. separador decimal) se revierten al terminar y solo en condominios de prueba.

## Adjuntar evidencia a Jira

‹historical · mem-qa-review/adjuntar-evidencia-jira-chrome.md · 2026-12-01 (AGSVK-5824)›

El conector MCP de Jira no sube adjuntos. Funcionó con Chrome, donde la persona operadora ya tiene sesión en Jira:

1. Abrir el ticket y verificar sesión con `fetch('/rest/api/3/myself')` = 200.
2. Crear en el body un `<input type=file multiple>` con id y `aria-label` propios.
3. Localizarlo y cargar las rutas locales (máx. 10 MB por llamada).
4. En la página: `FormData` con cada archivo y `fetch('/rest/api/3/issue/<KEY>/attachments', {method:'POST', headers:{'X-Atlassian-Token':'no-check'}, body})`; devuelve un id por archivo. Quitar el input.
5. En el comentario de resultados, enlazar cada adjunto como `https://vivook.atlassian.net/rest/api/3/attachment/content/<id>` en una tabla `Archivo | Qué muestra`.

Publicar comentarios o adjuntos es una acción hacia afuera: sigue las reglas de aprobación y formato de [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md) y de [preferencias del operador](../../00-reglas-qa/preferencias-del-operador.md). Nunca adjuntar logs con credenciales o datos de residentes.

## Evidencia

Plan publicado, tabla de resultados por caso, capturas/archivos enlazados, versión/build/commit probado y ambiente.

## Límites conocidos

- Sin acceso a PostHog, Search Console ni consola de Firebase: se usan las técnicas indirectas ([navegador](../playwright-web/tecnicas-en-navegador.md), [móvil](../mobile/README.md#firebase-analytics-sin-consola), [SEO](verificaciones-de-entregables.md#seo-técnico)).
- iOS sin build no se prueba.

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Cómo se publica el plan en Jira | Skill: con salida `comentario-jira`, `addCommentToJiraIssue` (MCP) con título "Plan de pruebas QA (borrador automático)" (`skill-plan-de-pruebas-vivook/SKILL.md`, 2026-12-01) | Índice de memorias: el MCP solo lee; comentar con fetch REST desde Chrome con la sesión de la persona, sin marca de Claude (`mem-qa-review/comentarios-jira-sin-marca-claude.md`, fuera de esta parte) | pendiente; lo resuelve [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md). |
