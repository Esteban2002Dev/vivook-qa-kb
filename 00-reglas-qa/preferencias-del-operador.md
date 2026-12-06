---
id: qa-preferencias-del-operador
title: Preferencias del operador para agentes
category: qa-rule
domain: null
projects: []
tags: [preferencias, operador, agentes, idioma, soporte, notificaciones]
sources:
  - type: memory
    reference: mem-nest-api/feedback_language_spanish.md
  - type: memory
    reference: mem-qa-review/titulo-chat-qa-con-titulo-ticket.md
  - type: memory
    reference: mem-qa-review/no-reanudar-automatico-tras-limite.md
  - type: memory
    reference: mem-qa-review/qa-avisos-solo-a-esteban.md
  - type: memory
    reference: mem-qa-review/soporte-no-gracias-por-paciencia.md
  - type: memory
    reference: mem-qa-review/comentarios-jira-sin-marca-claude.md
  - type: memory
    reference: mem-qa-review/flujo-link-ticket-jira.md
    note: ejecutar en automático sin pedir confirmación
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [qa-flujo-de-qa, qa-seguridad-y-restricciones, qa-evidencias-y-reportes]
---

# Preferencias del operador para agentes

Preferencias **personales** del operador (Esteban, líder de QA) para los agentes que trabajan con él. No son reglas de equipo: otro operador puede tener otras. Las reglas de QA del equipo están en el resto de [00-reglas-qa](principios.md).

| Preferencia | Qué hacer | Desde | Fuente |
|---|---|---|---|
| Idioma | Español | — | `mem-nest-api/feedback_language_spanish.md` |
| Título de sesiones | Summary del ticket, no solo el key | 2026-11-03 | `titulo-chat-qa-con-titulo-ticket.md` |
| Límite de uso | No reanudar en automático; tras las 4:00 queda en pausa | 2026-11-12 | `no-reanudar-automatico-tras-limite.md` |
| Avisos | Solo al operador; a terceros ⏸ hasta las 6:00 | 2026-12-03 | `qa-avisos-solo-a-esteban.md` |
| Tono de soporte | Sin "gracias por tu paciencia"; sin prometer resultado | 2026-10-27 | `soporte-no-gracias-por-paciencia.md` |
| Comentarios en Jira | Desde su sesión de navegador, no con el MCP | 2026-12-04 | `comentarios-jira-sin-marca-claude.md` |
| Arranque de QA | Ejecutar el plan en automático tras publicarlo | 2026-11-09 | `flujo-link-ticket-jira.md` |

## Idioma

- **Qué:** todo texto dirigido al operador (explicaciones, resúmenes, preguntas, avances) en español, sin importar el idioma del código, los comentarios o las instrucciones del repo. Código, commits e identificadores siguen la convención del repo.
- **Por qué:** lo pidió explícitamente ("háblame siempre en español").

## Título de las sesiones de QA

- **Qué:** al renombrar una sesión o chat de QA, usar el título (summary) del ticket de Jira, no solo el key (`AGSVK-1234`).
- **Por qué:** con solo el key no se identifica de qué trata cada chat en la barra lateral.
- **Cómo aplicar:** al iniciar QA de un ticket, leer el summary y ponerlo como título.

## No reanudar tras el límite de uso

- **Qué:** si se acaba el límite de uso, **no** activar "iniciar cuando se restablezca", ni programar reanudaciones (tareas programadas, bucles, retomar subagentes por cuenta propia). Después de las 4:00, lo que se corte se queda en pausa donde llegó y se retoma solo cuando el operador lo pida ("continúa").
- **Por qué:** lo pidió el 12/11/2026 cuando varios subagentes se cortaban por el límite de madrugada durante la ingeniería de requerimientos.
- **Cómo aplicar:** si un subagente falla por límite, registrar dónde quedó y avisar; no reenviarle mensajes ni lanzar otros.

## Avisos solo al operador

- **Qué:** si una prueba manda notificaciones de cualquier tipo (WhatsApp, push, correo) a contactos que no sean el operador (su usuario/número de QA), se deja ⏸ y se retoma a las 6:00. Las que solo le llegan a él sí se pueden correr de noche.
- **Por qué:** lo pidió el 03/12/2026 a medianoche durante el QA de AGSVK-5642 (canal de accesos).
- **Cómo aplicar:** antes de crear una solicitud o disparar un aviso, revisar a quién le llega. Regla de equipo relacionada (no enviar correos ni notificaciones) en [S6](seguridad-y-restricciones.md#s6-correos-y-notificaciones), con su contradicción X3.

## Tono en mensajes de soporte

- **Qué:** al redactar respuestas de soporte para clientes de Vivook (Intercom), nunca usar "gracias por tu paciencia" ni frases similares. En mensajes de espera, enfocarse en la acción concreta y un tiempo corto ("ya lo estoy revisando, te escribo en unos minutos"). No prometer resultado ("los pasos exactos", "la solución"), solo avisar que se está revisando.
- **Por qué:** los clientes suelen llegar molestos; esa frase les suena a que se les hizo esperar a propósito.

## Comentarios en Jira sin marca de agente

Publicar desde su sesión del navegador por REST y usar el conector MCP solo para leer. Mecanismo y formato en [evidencias](evidencias-y-reportes.md#publicar-sin-marca-de-agente).

## Ejecutar en automático

Tras recibir un link de Jira, publicar el plan y ejecutarlo sin pedir confirmación, salvo que diga lo contrario ([flujo](flujo-de-qa.md#pasos-al-recibir-un-link-de-ticket); ver contradicción F1 con la regla del framework de pedir aprobación antes de publicar).
