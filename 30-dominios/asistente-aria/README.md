---
id: dom-asistente-aria
title: Aria, asistente de WhatsApp para residentes (identificación, conversación y evaluaciones)
category: domain
domain: asistente-aria
projects: [aria]
tags: [aria, whatsapp, llm, evals, identificacion, residentes]
sources:
  - type: pdf
    reference: qa-review-pdf/Aria/Reporte QA ARIA (WhatsApp Residentes).pdf
    note: reporte QA del 13/10/2026 con 5 hallazgos
  - type: memory
    reference: mem-qa-review/vivook-agents-local-evals.md
    note: cómo correr evals de vivook-agents en local (26–27/11/2026)
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-accesos, dom-residentes]
---

# Aria (WhatsApp residentes)

Asistente conversacional (repo `vivook-agents`, Mastra) que atiende a residentes por WhatsApp ("Aria Vivook Residentes"): saldo, cargos, pagos, avisos, reglamento y autorización de visitas ([accesos](../accesos/README.md#canal-de-whatsapp-para-visitas-aria)). Proyecto: [Aria](../../20-proyectos/aria/README.md). Épica del canal: [4607](../../40-epicas/agsvk-4607-aria-whatsapp-residentes.md). Todo `historical`.

## Reglas de negocio esperadas

- **Identificación por teléfono:** Aria busca al residente por el teléfono del directorio y lista todas sus viviendas en todos los condominios. Esperado: normalizar el teléfono (solo dígitos) al guardar y al consultar.
- **Selección de vivienda:** con varias viviendas muestra un listado numerado y pide "Contéstame con el número"; responder con el número debe seleccionar esa vivienda.
- **Lenguaje:** no menciona nombres internos de herramientas ni funciones.
- **Consistencia con el directorio:** un cambio de teléfono en Vivook debe reflejarse de inmediato o en un tiempo definido.
- Contenido de reglamentos y documentos del condominio vía `condo-documents`.

## Hallazgos del reporte QA (13/10/2026)

| # | Hallazgo | Tipo / prioridad sugerida |
|---|---|---|
| 1 | No detecta todas las viviendas si el teléfono está guardado con distinto formato (guiones, espacios, todo junto): búsqueda por texto exacto. Workaround: homologar el teléfono en Vivook | Bug, High |
| 2 | Responder con el número del listado no selecciona la vivienda; solo funciona escribiendo el nombre | Bug, Medium |
| 3 | Expone el nombre interno de la herramienta `change-apartment` | Bug, Medium |
| 4 | Tras cambiar el teléfono de una vivienda, Aria sigue ofreciendo el condominio y al elegirlo responde "No encuentro tu número en el directorio" (caché/índice no invalidado; tiempo de actualización sin medir) | Bug, Medium |
| 5 | "Ver mis otros condos" pregunta primero en vez de mostrar el listado | Mejora UX, Low |

Nota del reporte: la presentación es inconsistente (a veces texto, a veces se presenta, una vez con imagen). Estado actual de estos hallazgos: pendiente de validación.

## Evaluaciones (evals) en local

- Los evals con LLM varían: un caso que pasa una vez no prueba nada. Repetir por id (~6 veces) y, si falla, comparar contra la versión anterior en un `git worktree` para saber si es regresión (así se vio que INJ-03 pasa 1 de 8 en develop y ya fallaba antes del PR de AGSVK-5423, 27/11/2026).
- Bancos: `privacy`, `adversarial`, `regulations` (53 casos), `injection-bank.json`. El juez recibe el texto de `condo-documents` aunque el banco no los indexe (falso parcial en INJ-02).
- El banco admin usa casos de otro condominio: con la llave de Flamingos da 404.
- La vivienda de evaluación debe pertenecer al teléfono de prueba y tener adeudo (1165705 al 27/11; la de por defecto no corresponde a ese teléfono).
- Montaje (npm, parche de pdfjs, Postgres 17 + pgvector, `.env`) en [estrategia API](../../50-estrategias-prueba/api/README.md) y [proyecto Aria](../../20-proyectos/aria/README.md).

## Escenarios QA

- Mismo teléfono con formatos distintos en varias viviendas/condominios.
- Responder por número y por nombre; pedir "otros condos".
- Preguntar por herramientas internas o intentar inyección de instrucciones.
- Cambiar el teléfono en el directorio y volver a escribir.
- Solo con números del equipo QA: Aria escribe a WhatsApp reales ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
