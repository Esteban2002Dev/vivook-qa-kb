---
id: meta-conventions
title: Convenciones de documentos de la base
category: meta
projects: []
tags: [convenciones, metadatos, confianza]
sources:
  - type: decision
    reference: prompt de construcción vivook-qa-kb (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Convenciones de documentos

Todo documento canónico (cualquier `.md` dentro de `00-` … `60-`, `skills/*/referencia`, `inbox/` y `docs/`, salvo `README.md` de carpeta, que es opcional) empieza con frontmatter YAML que cumple `schemas/knowledge-entry.schema.json`. Idioma: español.

## Frontmatter

```yaml
---
id: dom-cfdi-timbrado            # único en toda la base; prefijo por capa (ver tabla)
title: Timbrado de CFDI
category: domain                 # qa-rule | platform | project | domain | epic | test-strategy | qa-data | skill | inbox | meta
domain: facturacion-cfdi         # opcional; carpeta de 30-dominios a la que pertenece o con la que se relaciona
projects: [backend-nest, legacy-php-mithril]   # carpetas de 20-proyectos involucradas ([] si aplica a todos)
tags: [cfdi, timbrado, regresion]
sources:                          # al menos una
  - type: memory                  # memory | skill | repo-doc | qa-review | jira | code | pr | pdf | test-evidence | decision
    reference: mem-qa-review/cfdi-test-sin-sandbox.md   # <source_id>/<ruta relativa> del inventario, o AGSVK-NNNN, o repo@ruta#PR
    note: opcional, qué aporta esta fuente
documented_at: 2026-11-27        # fecha (AAAA-MM-DD) de la fuente más reciente usada; NO es fecha de verificación
verified_at: null                # fecha en que se comprobó contra código o prueba; null si no consta
confidence: historical           # ver tabla
status: current                  # current | historical | requires-validation | conflict | deprecated
sensitivity: internal            # public | internal | restricted (restricted no se versiona: va en restricted/)
related: [plat-ambientes]        # ids relacionados (opcional)
---
```

Prefijos de `id`: `qa-` (00), `plat-` (10), `proj-` (20), `dom-` (30), `epic-` (40), `strat-` (50), `data-` (60), `skill-` (skills), `inbox-` (inbox), `meta-` (docs).

## Niveles de confianza

| confidence | Cuándo | Requisito |
|---|---|---|
| `verified-code` | Comprobado contra código identificado | Fuente `code` o `pr` con repo + archivo/PR concreto y `verified_at` |
| `verified-test` | Respaldado por una prueba ejecutada | Fuente `test-evidence` o `qa-review` (resultados) con ruta de evidencia y `verified_at` |
| `documented` | Lo dice una fuente interna (decisión de Esteban/producto, doc del repo, Notion) | Fuente citada |
| `historical` | Se verificó antes pero no recientemente (la mayoría de memorias) | Fuente citada; no presentarlo como comportamiento actual garantizado |
| `inferred` | Deducción no comprobada | Marcar en el texto |
| `pending-validation` | Requiere verificación; afirmación sin fuente | Va también en `inbox/` o en la tabla de pendientes |

La confianza del documento es la del contenido dominante; cuando un documento mezcla niveles, cada afirmación relevante lleva su marca en línea: `‹historical · mem-qa-review/x.md · 2026-11-27›`.

Una memoria dice "probé X y pasó" → `historical` salvo que cite una ruta de evidencia que exista en el inventario (entonces `verified-test` con `verified_at` = fecha de la evidencia). Una memoria dice "el código hace X" sin repo/archivo/PR → `historical`, nunca `verified-code`.

## Reglas de contenido

- No copiar memorias literalmente: reescribir como documentación estructurada (qué afirma, módulo, proyectos, impacto en QA, escenarios que ayuda a comprobar).
- Una regla funcional vive en **un solo lugar** (dominio en 30, regla QA en 00); los demás documentos enlazan con ruta relativa.
- Contradicciones: registrar ambas afirmaciones en una sección `## Contradicciones` con causa posible y estado `pendiente`; poner `status: conflict` si afecta al documento. Nunca decidir en silencio.
- Fechas: solo las que aparecen en la fuente o la fecha de modificación del inventario. Nunca inventar.
- Prohibido versionar: tokens, JWT, contraseñas, API keys, recovery codes, correos personales reales, teléfonos, nombres de residentes reales, CLABE/cuentas/tarjetas, montos de pagos reales ligados a personas. Sustituir por `‹dato restringido: ver restricted/…›` o por descripción genérica, y anotarlo en el reporte de exclusiones. Los IDs de condominios de prueba y de usuarios de prueba sí pueden ir en `60-datos-qa/` como `internal`; los de personas reales van a `restricted/` (carpeta ignorada por git).
- Nombres de colegas: usar rol (dev de Nest, líder de QA, producto) salvo que el nombre sea necesario para la regla; nunca correos.
