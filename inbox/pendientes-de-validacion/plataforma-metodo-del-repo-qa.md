---
id: inbox-plataforma-metodo-del-repo-qa
title: Método para decidir si algo es bug (del repo Vivook-QA) — para contrastar con 00-reglas-qa
category: inbox
projects: []
tags: [metodo, criterios, paridad, reglas-qa]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: "sección Método, cómo se decide si algo es un bug"
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: requires-validation
sensitivity: internal
related: [plat-arquitectura-general]
---

# Método del repo `Vivook-QA` — material para la parte `reglas`

El `CLAUDE.md` del repo de QA trae seis reglas aprendidas de hallazgos mal reportados. Pertenecen a [../../00-reglas-qa/criterios-y-veredictos.md](../../00-reglas-qa/criterios-y-veredictos.md) y [../../00-reglas-qa/regresion-y-legacy.md](../../00-reglas-qa/regresion-y-legacy.md); se dejan aquí para que se contrasten con las memorias de reglas (que pueden ser más recientes) y no se pierdan.

| # | Regla | Posible tensión con otras fuentes |
|---|---|---|
| 1 | Contrastar contra el legacy antes de llamarlo regresión: el criterio de un PR de migración es paridad; un bug idéntico en Mithril/Node no bloquea el PR | Coincide con la memoria de paridad con legacy |
| 2 | No limitarse al AC literal: si el AC dice "abre con los datos correctos", igual pulsar Guardar. "No forma parte de esta migración" = no verificar que apunte a Nest, no = no verificar que funcione | Posible tensión con "alcance QA: solo lo reportado" (extras como observaciones con prioridad): resolver en 00 |
| 3 | Editable ≠ requerido: `aria-required` (¿bloquea el submit?) y `aria-disabled`/existencia en el DOM son preguntas separadas; un campo que en legacy ni se renderiza es fallo de paridad | — |
| 4 | Priorizar lo alcanzable por la UI; un estado roto que solo se logra forzando el API se reporta pero con menor prioridad | Coincide con "replicar bug natural, no forzado" |
| 5 | Probar matrices, no un caso (formas de pago, fechas, montos con y sin centavos, comas, límites) | — |
| 6 | Verificar los hallazgos "visuales": moneda, textos e idioma pueden ser configuración del condo; un dataset de una fila no prueba que un filtro esté roto | — |
