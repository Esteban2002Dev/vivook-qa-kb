---
id: qa-flujo-de-qa
title: Flujo de QA de un ticket (de link de Jira a veredicto)
category: qa-rule
domain: null
projects: []
tags: [flujo, jira, plan-de-pruebas, ramas, ambientes, estados-jira]
sources:
  - type: memory
    reference: mem-qa-review/flujo-link-ticket-jira.md
    note: pasos 0-5 al recibir un link de Jira (instrucción del 2026-11-09)
  - type: memory
    reference: mem-qa-review/flujo-test-antes-de-master.md
  - type: memory
    reference: mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md
  - type: memory
    reference: mem-qa-review/revision-humana-si-hay-front.md
  - type: memory
    reference: mem-qa-review-claude/qa-workspace-folder.md
    note: idéntica a mem-vivook-qa/qa-workspace-folder.md (mismo SHA-256)
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
    note: flujo de ramas y estados de Jira
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: reglas del checklist pre-PR del desarrollador
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
    note: publicar hacia afuera requiere aprobación (ver Contradicciones)
documented_at: 2026-12-01
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [qa-principios, qa-criterios-y-veredictos, qa-evidencias-y-reportes, qa-preferencias-del-operador]
---

# Flujo de QA de un ticket

Secuencia estándar desde que llega un link de Jira (`vivook.atlassian.net/browse/AGSVK-NNNN`) hasta el veredicto. Las reglas para decidir el veredicto están en [criterios-y-veredictos.md](criterios-y-veredictos.md); el formato del comentario en [evidencias-y-reportes.md](evidencias-y-reportes.md).

## Pasos al recibir un link de ticket

| Paso | Qué se hace | Regla de origen |
|---|---|---|
| 0 | Decir de entrada si el ticket requiere también **revisión humana** y qué mirar | [P9](principios.md#p9-lo-que-una-persona-ve-requiere-revisión-humana) |
| 1 | Leer el ticket **y su épica**. Si ya hay contexto de esa épica en la base ([40-epicas](../40-epicas/), skills), reciclarlo en vez de releer todo | instrucción del 2026-11-09 |
| 2 | Armar el plan **apegado a los criterios de aceptación** del ticket, más el flujo natural de la pantalla y su regresión directa | [C1](criterios-y-veredictos.md#c1-el-veredicto-se-decide-solo-por-lo-que-reporta-el-ticket), [P2](principios.md#p2-no-limitarse-al-ca-literal-al-probar) |
| 3 | Cualquier hallazgo fuera de esos criterios = **observación no bloqueante** | [C2](criterios-y-veredictos.md#c2-observaciones-con-prioridad) |
| 4 | Publicar el plan en Jira como comentario del ticket (en tablas) | [evidencias](evidencias-y-reportes.md#comentarios-en-jira) — ver Contradicciones |
| 5 | Empezar a ejecutarlo en automático, sin pedir confirmación, salvo que el operador diga lo contrario | instrucción del 2026-11-09 |

- **Por qué:** el operador (Esteban, líder de QA) lo pidió el 2026-11-09 como flujo estándar.
- Al iniciar, renombrar la sesión con el título del ticket ([preferencias](preferencias-del-operador.md#título-de-las-sesiones-de-qa)).
- El formato del plan es el de la skill `plan-de-pruebas-vivook` (ver [Estructura del plan](#estructura-del-plan)).

### Paso 0. Avisar si requiere revisión humana

La primera línea de la respuesta y del plan dice **"¿Requiere revisión humana? Sí/No"** y, si es Sí, qué produce que se ve (pantalla, PDF, exportable, correo) y contra qué compararlo (legacy lado a lado o Figma). Fuente: `mem-qa-review/revision-humana-si-hay-front.md`.

## Dónde se prueba

| Situación | Dónde | Fuente |
|---|---|---|
| Web y API de Vivook | Rama `testing/frontend` / `testing/backend` desplegada en test (test.vivook.com / api-test) | `flujo-test-antes-de-master.md` |
| Se puede probar en el ambiente desplegado esperando **≤ ~15 min** (crons, colas) | En el ambiente desplegado (api-test/test.vivook.com, que usan la base de producción, o crm3) | `probar-en-ambiente-real-si-menos-15-min.md` (2026-11-11) |
| No está desplegado, o tarda más de ~15 min | Local (base desechable, servicios simulados) | ídem; ver [QA local sin escribir](../50-estrategias-prueba/api/qa-local-node-nest-sin-escribir.md) |
| CRM (`crm-nest`, `crm-angular`) | crm3, que **es producción**; solo con oportunidades de QA | `reglas-qa.md`; ver [proyecto CRM](../20-proyectos/crm/README.md) |
| App móvil | APK de pruebas que comparte el dev (normalmente en Drive); anotar `versionName` y `versionCode` | `reglas-qa.md`; ver [mobile](../20-proyectos/mobile/README.md) |

- **Cómo aplicar el criterio de 15 min:** al armar el plan, marcar qué casos van en el ambiente desplegado y cuáles en local, y empezar por los desplegados. Sigue valiendo no escribir de más: usar los datos de QA que indique el dev ([seguridad](seguridad-y-restricciones.md)). El antecedente fue AGSVK-5571 (MON-4), después de que MON-7 se probó todo en local.
- Qué es cada ambiente y qué base usa: [10-plataforma/ambientes.md](../10-plataforma/ambientes.md).

## Flujo de ramas y estados

| Superficie | Flujo | Qué **no** es observación |
|---|---|---|
| Web y API | PR a `testing/frontend` / `testing/backend` → QA en test → aprobación → después PR a `master` | Que el cambio no esté en `master`/producción durante QA |
| CRM | `main` se despliega directo a crm3 (producción) | Que ya esté en `main` antes de QA |
| App móvil | Normalmente **no hay PR**; las liberaciones de mobile se gestionan distinto a web. Se prueba el APK y la rama se lee solo como apoyo | Que falte PR o que la rama vaya atrás de `master` (decisión del 19/11/2026, AGSVK-5435) |
| CRM legacy PHP | Se sube por FTP, sin PR | Que no haya PR (ver [proyecto CRM](../20-proyectos/crm/README.md)) |

- **Por qué (web):** en la revisión de AGSVK-5080 (2026-10-26) se marcó como observación que el PR a `master` estaba cerrado y `master` no tenía el código; Esteban lo corrigió.
- **Estados de Jira usados por QA:** *Por revisar* → *Por liberar* (aprobado) o *Rechazado*. El plan no cambia estados.

## Estructura del plan

Plantilla de la skill `plan-de-pruebas-vivook` (`referencia/plantilla-plan.md`); las tablas son el cuerpo y el texto alrededor es corto:

| Sección | Contenido |
|---|---|
| Encabezado | Liga, tipo (Error/Historia/Tarea), épica, fecha, estado en Jira |
| Ficha | Superficie, módulo, cambio (PR con repo, rama destino y estado, o "sin PR, solo APK"), dónde se prueba, dev, **revisión humana** |
| Revisión humana | Solo si aplica: qué mirar y contra qué; la IA no da ✅ a estos puntos |
| Qué cambia | 2–4 líneas |
| Fuera de alcance | Punto + por qué (comportamiento legacy, otro ticket, decisión de producto: con quién y cuándo) |
| Contexto de prueba | Condo, usuarios y dispositivos, datos a crear, evidencia a capturar |
| Casos | `# · Origen (CA/QA) · Caso · Pasos · Esperado · Lee/Escribe` (si escribe: qué se crea y quién lo ve) |
| Regresión | `# · Caso · Esperado` |
| Preguntas abiertas | Para dev o producto, con el dato que la origina ([P7](principios.md#p7-una-definición-que-no-cuadra-no-es--del-dev)) |
| Criterio de salida | Qué debe pasar para Aprobado (→ Por liberar; con revisión humana, solo después de la persona) y qué falla bloquea |

## Plan pre-PR del desarrollador (skill `test-plan`)

Checklist **manual** que genera el dev antes de abrir su PR, a partir del diff, el ticket y el repo. Reglas de QA que trae (lo operativo está en [estrategia de API](../50-estrategias-prueba/api/README.md)):

- Cada caso es verificable (acción → resultado); "probar que funciona" no vale. La plantilla es un **piso**, no un techo: hay que leer la lógica y agregar los casos de negocio.
- Una subsección por unidad (endpoint/pantalla) con **todos** sus casos juntos; lo idéntico para todos (p. ej. 401 sin token, token de otro condo) va una vez en "Transversal".
- Si es **migración** (rama `migration/*`/`integration/*`, documento de mapeo o equivalente en `vivook2020-node`): cada endpoint lleva su caso de **paridad con legacy** (mismo input → misma salida y efectos); las diferencias intencionales se anotan.
- Si hay **migraciones de BD**: up, rollback, integridad, idempotencia, índices.
- **Consumidores:** si un endpoint migrado ya lo consume una pantalla, esa pantalla es **regresión obligatoria**; si ninguna lo consume, se dice (solo probable por API).
- Contextos de prueba: decir **qué** condo/rol usar (principal, aislamiento, permisos), no cómo loguearse.
- Fuente: `skill-test-plan/SKILL.md`, `README.md`, `template.md` (2026-07-15).

## Dónde vive el trabajo

| Qué | Dónde | Notas |
|---|---|---|
| Código de pruebas (specs, scripts Playwright) | Repo `Vivook-QA` (org `AGS-Vivook`) | Reusar helpers/specs; scripts de un ticket en `scripts/<ticket>/` (desechables); lo durable se promueve a `test/`. Trabajar en rama propia + PR; el repo lo mantiene su autor |
| Revisión de un ticket | `vivook_work\QA REVIEW\AGSVK-<n> <título>\` con `README.md`, `comentario-QA-<fecha>.md` y `evidencias/` | Convención existente del operador; los reportes y evidencias **no** viven en `Vivook-QA` |
| Resto de `vivook_work` y otros repos | Solo lectura (contexto) | — |

- **Por qué:** evitar duplicar el framework existente y dejar la evidencia donde ya se guarda (decisión del 2026-10-22; la carpeta temporal `QA REVIEW\Claude` se descartó por redundante).
- Fuente: `mem-qa-review-claude/qa-workspace-folder.md` = `mem-vivook-qa/qa-workspace-folder.md` (duplicadas).

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| F1 | "Comentar en un ticket de Jira … nunca se hace sin que una persona lo apruebe" (`repo-vivook-qa-docs/docs/practicas-de-trabajo.md`, 2026-10-22) | Publicar el plan en Jira y ejecutarlo en automático sin pedir confirmación (`mem-qa-review/flujo-link-ticket-jira.md`, instrucción del 2026-11-09) | La regla del repo es general para el framework; la memoria es una instrucción posterior y explícita del operador para sus sesiones, que se publican con su propia sesión ([evidencias](evidencias-y-reportes.md#comentarios-en-jira)) | pendiente |
