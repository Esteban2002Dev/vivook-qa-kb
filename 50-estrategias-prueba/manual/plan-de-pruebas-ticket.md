---
id: strat-manual-plan
title: Plan de pruebas de un ticket AGSVK (procedimiento, plantilla y calibración)
category: test-strategy
projects: []
tags: [plan-de-pruebas, plantilla, jira, casos, lee-escribe, calibracion]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/SKILL.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/ejemplos/plan-AGSVK-5360.md
  - type: memory
    reference: mem-qa-review/excel-csv-validar-formato.md
    note: casos de CSV/Excel como regla 10 de reglas-qa de la skill
documented_at: 2026-12-01
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [strat-manual, strat-code-review, strat-mobile]
---

# Plan de pruebas de un ticket

Procedimiento de la skill `plan-de-pruebas-vivook` (fecha de archivo 2026-12-01). El plan **no ejecuta nada**: solo lee (Jira, GitHub, código) y escribe. Nunca transiciona el ticket. Su valor está en **lo que nadie pidió probar** y en **descartar lo que no es bug** (comportamiento que ya existía en legacy). Las reglas de qué es bug y qué no viven en [00-reglas-qa](../../00-reglas-qa/criterios-y-veredictos.md); la plataforma en [10-plataforma](../../10-plataforma/arquitectura-general.md); los módulos en [30-dominios](../../30-dominios/); cuentas y dispositivos en [60-datos-qa](../../60-datos-qa/fixtures-publicables.md).

Si el ticket es de la épica de marketing AGSVK-5154, usar el material de esa épica ([AGSVK-5154](../../40-epicas/agsvk-5154-marketing-northstar.md)).

## Paso 1 · Leer el ticket

- Campos: summary, description, status, issuetype, parent, issuelinks, attachment, comment, assignee, reporter.
- Si no está en *Por revisar*, decirlo en la primera línea y armar el plan como re-prueba o referencia, resumiendo la última revisión QA.
- Numerar CA1..CAn, pasos de "cómo probarlo", fuera de alcance y dependencias. Si un ticket agrupa varios bugs, cada bug es un CA.
- Leer **todos** los comentarios: APK/build/preview compartido (versión, liga), PR mencionados, revisiones QA previas y respuestas del dev. Si el dev dice "así funcionaba desde legacy", ese punto pasa a fuera de alcance tras comprobarlo ([regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).
- Adjuntos: abrirlos si hay herramienta; si no, usar sus nombres y declarar que no se revisaron.
- Ticket tipo Error reportado por QA: sus "Pasos" y "Actual" son los casos base de re-prueba.

## Paso 2 · Ubicar el cambio

Módulo y superficie; PR y archivos (cambios silenciosos); dónde se prueba (rama `testing/*` en test, preview de `vivook-angular`, APK de pruebas, crm3 — ver [ambientes](../../10-plataforma/ambientes.md)); consumidores y a qué backend llaman; paridad si hay equivalente en `vivook2020-node`. Detalle en [CODE_REVIEW](../code-review/README.md). Decidir aquí si **produce algo que una persona ve** → revisión humana, qué mirar y contra qué (legacy lado a lado, Figma).

## Paso 3 · Armar los casos

Al menos un caso por CA. Luego casos QA (piso, no techo):

- Flujo real del usuario aunque el CA no lo pida.
- Cada rol del flujo (residente, vigilante, administrador); en flujos entre roles, un caso por dispositivo.
- Notificaciones: primer plano, segundo plano, app cerrada, in-app, sin duplicados.
- Listas paginadas: scroll (offset 0/20/40), pull-to-refresh, ítem nuevo con la pantalla abierta, lista vacía.
- Datos: montos con/sin centavos, fechas límite y zona horaria, textos largos/acentos/emoji, vacío, duplicado, doble tap/doble submit.
- Red y app (móvil): sin red, red lenta, segundo plano, cold start, Android/iOS.
- Permisos y aislamiento: otro rol, otro condo; en administración, un caso por nivel de permiso del grupo (Ninguno, Lectura, Alta, Sin restricciones) comparado con legacy y entrada por URL directa con "Ninguno" ([roles y permisos](../../10-plataforma/roles-y-permisos.md)).
- Paridad con legacy antes de llamar regresión.
- Regresión de lo vecino (mismo PR o pantalla).
- CSV/Excel: casos de formato ([entregables](verificaciones-de-entregables.md#csv-y-excel)).

Cada caso se marca `Lee` o `Escribe: <qué se crea> · lo ve <quién>` (residentes reales, Ventas, SAT, terceros). Lo que no se puede ver desde la UI (cron, webhook, push del backend) se dice y se propone cómo observarlo: logcat (`RNFirebaseMsgReceiver`, `ReactNativeJS`), red del navegador o un `SELECT` para quien tenga acceso a BD.

## Paso 4 · Escribir el plan

- Español directo; cada caso **acción → resultado verificable** (nada de "validar que funcione").
- Primera línea: **¿Requiere revisión humana? Sí/No** y qué mirar. Casos visuales con `⚠️ Revisión humana` en `Esperado`; el criterio de salida dice que no se aprueba sin esa revisión.
- Secciones **Fuera de alcance** (con el porqué y quién lo acordó, cuándo) y **Preguntas abiertas** (no se convierten en ❌).
- No inventar IDs, versiones ni nombres de pantalla: `<pendiente: …>`.
- Fecha real (`date '+%Y-%m-%d %H:%M'`).
- Salida por defecto: `plan-pruebas-<KEY>-<YYYYMMDD-HHMM>.md` y un resumen corto. Publicarlo en Jira sigue las reglas de [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md) (ver contradicción en [manual](README.md#contradicciones)).
- **Mantenimiento:** cuando QA corrige un plan (un caso que no era bug, un dato nuevo, una regla), se actualiza la referencia correspondiente; en esta base, la capa que corresponda.

## Plantilla

```markdown
# Plan de pruebas · <KEY> · <título corto>
<liga> · Tipo: <Error|Historia|Tarea> · Épica: <KEY o —>
Generado: <YYYY-MM-DD HH:MM> · Estado en Jira: <estado>

| | |
|---|---|
| **Superficie** | <app móvil / webapp Angular / Mithril / PHP / API Nest / CRM / WhatsApp> |
| **Módulo** | <módulo> |
| **Cambio** | <PR(s) con repo, rama destino y estado> · o "sin PR, solo APK <versión>" |
| **Dónde se prueba** | <test.vivook.com / preview / APK vX (build N) / crm3> |
| **Dev** | <rol o autor> |
| **Revisión humana** | <No · o Sí: qué produce y qué mirar> |

## Revisión humana   (solo si aplica: qué mirar y contra qué)
## Qué cambia        (2–4 líneas)
## Fuera de alcance  (- punto · por qué, con quién y cuándo)
## Contexto de prueba (condo, usuarios y dispositivos, datos a crear, evidencia a capturar)
## Casos
| # | Origen | Caso | Pasos | Esperado | Lee/Escribe |
## Regresión
| # | Caso | Esperado |
## Preguntas abiertas
## Criterio de salida (aprobado → Por liberar: qué debe pasar; rechazado: qué bloquea)
```

`Origen` = `CA<n>`, `TICKET` (pasos de un Error), `DEV` (pasos del dev) o `QA` (agregado).

## Calibración: ejemplo AGSVK-5360 (2026-10-29)

Error de app móvil con dos bugs: pull-to-refresh de Notificaciones que concatenaba la página `offset: 0` (corregido) y falta de aviso al residente al presionar **Autorizado** (no se corrige: nunca se envió en legacy Node ni en Nest, confirmado por el dev en comentario del 28/10/2026 → fuera de alcance). Qué hace bien el ejemplo:

- Declara que el ticket ya estaba en *Por liberar* y sirve como re-prueba.
- Sin PR (solo APK): lo dice y deja preguntas abiertas (repo y archivo del fix, componente compartido, backend del APK, versionName que bajó de 5.5.2 a 5.4.3 mientras el versionCode subió de 239 a 240).
- Concepto clave explícito: paginación de 20 en 20 observada en logcat `ReactNativeJS` (`'Pa', {limit, offset, endReached, unread}`); tras un refresh el siguiente scroll debe pedir `offset: 20`, no `60`.
- 22 casos: re-prueba de los pasos del ticket; refresh sin paginar, a mitad de lista, repetido, doble y durante carga; filtro "sin leer"; marcar leída; `endReached`; lista vacía; ítem nuevo en primer plano, segundo plano y app cerrada; sin red y red lenta; volver de segundo plano; cambio de vivienda; aislamiento; otro tipo de notificación; el fuera de alcance solo se **constata** sin ❌; doble tap en Autorizado.
- Cada caso que escribe dice qué crea y quién lo ve (solicitud de acceso + push + chat → residente de prueba y caseta del condo de QA); datos nombrados `Visita <lugar de Oaxaca> QA5360`.
- Evidencia: versión por `dumpsys`, logcat filtrado, capturas antes/después.
- Regresión: solicitud de autorización, respuesta por chat, navegación desde la notificación, badge de no leídas, otras listas paginadas que podrían compartir componente, sesión (relacionado con AGSVK-5143).
- Criterio de salida explícito, con el caso fuera de alcance declarado como no bloqueante.
- Advierte confirmar con la persona qué emulador es de qué rol (estaban invertidos en ticket y revisión previa).

Condo y usuarios del ejemplo: condominio de prueba Oaxaca city test, ver [fixtures](../../60-datos-qa/fixtures-publicables.md).
