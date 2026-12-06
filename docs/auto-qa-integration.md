---
id: meta-auto-qa-integration
title: Integración futura con Auto-QA (contrato KnowledgeProvider)
category: meta
projects: []
tags: [auto-qa, integracion, contrato, reproducibilidad]
sources:
  - type: repo-doc
    reference: repo-auto-qa-docs/docs/project-context.md
    note: puertos y adaptadores; Claude recibe ticket, comentarios y PR
  - type: repo-doc
    reference: repo-auto-qa-docs/docs/structured-audit-contract.md
    note: contrato JSON 1.0.0, veredicto determinista, recommendedExecutor
  - type: repo-doc
    reference: repo-auto-qa-docs/docs/environment-configuration.md
  - type: qa-review
    reference: qa-review-text/Claude/auto-qa-integracion-contexto-vivook.md
    note: diseño v3 (29/10/2026) para pasar la skill con --add-dir; lecciones de AGSVK-5447
  - type: qa-review
    reference: qa-review-text/mejoras-auto-qa-AGSVK-5190.md
    note: comparación plan Auto-QA vs plan manual de AGSVK-5190
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: requires-validation
sensitivity: internal
---

# Integración con Auto-QA

> Diseño, no implementación. Auto-QA **no se modificó** en esta entrega. Lo que se dice de Auto-QA viene de su documentación y de notas de octubre de 2026 (`historical`): confirma contra su código antes de implementar.

## Situación actual (según las fuentes)

- Auto-QA (`Development/Repositories/QA/auto-qa`) usa puertos y adaptadores: `IssueTrackerPort`, `SourceControlPort`, `AiAgentPort`, `TestExecutorPort`. La capa `application` no conoce Jira, GitHub ni Claude.
- El auditor (Claude Code con `.claude/agents/qa-auditor.md`) devuelve JSON validado (`AuditContractSchema`, versión `1.0.0`) y el veredicto lo calcula `QaVerdictEvaluator` de forma determinista. `READY` nunca es aprobación automática.
- Auto-QA **no lee los repos**: el código solo le llega por el diff del PR. El diseño v3 (29/10) proponía pasarle la skill `plan-de-pruebas-vivook` con `--add-dir` (`QA_VIVOOK_SKILL_DIR`), para que `referencia/dominio.md` sirviera de "memoria de código". Esta base sustituye a esa carpeta como fuente de contexto.

## Propuesta: proveedor Markdown

Nuevo puerto en `application` (sin dependencias de infraestructura):

```ts
interface KnowledgeProvider {
  resolveContext(request: {
    ticketKey: string;
    description: string;
    affectedRepositories: string[];
    epicKeys: string[];
    tags?: string[];
  }): Promise<KnowledgeContext>;
}

interface KnowledgeContext {
  kbVersion: string;            // SHA del commit de vivook-qa-kb (+ "cambios-locales" si el árbol no está limpio)
  formatVersion: string;        // kb-manifest.json format_version
  documents: Array<{
    id: string; path: string; title: string; category: string;
    confidence: 'verified-code' | 'verified-test' | 'documented' | 'historical' | 'inferred' | 'pending-validation';
    status: 'current' | 'historical' | 'requires-validation' | 'conflict' | 'deprecated';
    documentedAt: string | null; verifiedAt: string | null;
    sha256: string;             // hash del archivo usado
    reasons: string[];          // por qué se seleccionó
    sources: string[];          // procedencia declarada en el documento
    content?: string;           // cuerpo sin frontmatter
  }>;
  warnings: string[];           // conflictos, confianza baja, documentos viejos
  missing: string[];            // repos/épicas/dominios sin documento
  omitted: string[];            // documentos considerados y no incluidos
  inboxHints: string[];         // notas del inbox que mencionan el ticket (no canónicas: pending-validation)
}
```

Adaptador `MarkdownKnowledgeProvider` en `infrastructure`: lee `kb-manifest.json` de `QA_VIVOOK_KB_DIR`, aplica las reglas de selección de `AGENTS.md` y lee los `.md` elegidos. `scripts/resolve_context.py` es la **implementación de referencia** de esas reglas: el adaptador TypeScript debe dar el mismo resultado para la misma entrada (sirve como prueba de contrato).

Selección (resumen de `resolve_context.py`):

1. Siempre: toda la capa `00-reglas-qa`, `plat-ambientes`, `plat-arquitectura-general`, `data-entornos-autorizados`.
2. `affectedRepositories` → `indexes.by_repository` del manifiesto → documentos de `20-proyectos` y sus `projects`.
3. Tags y `keywords` de los documentos que aparecen en la descripción → dominios, plataforma, proyectos, datos.
4. `epicKeys` → `40-epicas/<épica>` y el dominio que declara.
5. `ticketKey` en `40-epicas/registro-de-tickets/` → revisiones previas.
6. Estrategias de `50-estrategias-prueba` según los proyectos.
7. `inboxHints`: notas de `inbox/` que mencionan la llave del ticket (pistas, no hechos).
8. Advertencias por `status` conflict/requires-validation/historical, confianza baja o `documented_at` > 60 días; `missing` si un repo, épica o dominio no tiene documento.

Cómo lo usa el auditor: el contexto entra al prompt marcado como **documentación confiable del proyecto** (a diferencia del ticket y del PR, que son datos no confiables), con la confianza de cada documento. Las afirmaciones `historical`/`inferred` que use el plan se registran en `limitations` como "según la base de conocimiento, no verificado en este PR".

Configuración propuesta:

```dotenv
QA_VIVOOK_KB_DIR=C:/ruta/vivook-qa-kb   # reemplaza a QA_VIVOOK_SKILL_DIR
QA_KB_MAX_CHARS=120000                  # tope de contexto; lo que no cabe va a omitted
```

Si la ruta no existe: no fallar; agregar a `limitations` "Contexto de Vivook no disponible: <ruta>".

## Reproducibilidad

Cada ejecución de Auto-QA guarda en su reporte JSON (campo nuevo, p. ej. `knowledgeContext`):

| Dato | Para qué |
|---|---|
| `kbVersion` (SHA del commit) | Volver a la misma versión de la base con `git checkout <sha>` |
| `documents[].id`, `path`, `sha256` | Saber exactamente qué documentos y qué contenido se usaron, aunque luego cambien |
| `documents[].reasons` | Auditar por qué se eligió cada uno |
| Versión de reglas: `sha256` de los documentos de `00-reglas-qa` | Saber con qué reglas se emitió el veredicto |
| `warnings`, `missing`, `omitted` | Reconstruir las limitaciones de contexto de esa auditoría |

Con eso, `resolve_context.py` sobre el mismo commit y la misma solicitud reproduce el contexto.

## Lecciones previas que el proveedor debe resolver

De la comparación de planes de Auto-QA contra planes manuales (fuentes arriba; confianza `historical`):

| Problema observado | Qué aporta la base |
|---|---|
| AGSVK-5447: plan genérico; 4 de 9 casos timbraban CFDI reales en test (no hay sandbox) | `30-dominios/facturacion-cfdi/` y `00-reglas-qa/seguridad-y-restricciones.md`: máximo un timbrado real; negativos con el condo sin timbres de `60-datos-qa` |
| AGSVK-5447: el plan manual encontró en código vecino que `getInvoiceForTimbrado` no filtra por condo, que la webapp timbra con legacy (`environment.apiURL`) y que `timbrarmarcadas` no excluye facturas ya timbradas (a diferencia de `timbrarall`) | El dominio guarda lo verificado en código para lo que el diff no muestra |
| AGSVK-5190: "no se entregó PR" cuando había cinco (rama con el nombre del ticket) | `50-estrategias-prueba/code-review/`: buscar por llave **y** por `head`, y por identificadores de los comentarios; decir qué búsquedas se hicieron |
| AGSVK-5190: un PR posterior reescribió el flujo y el plan siguió el comentario viejo del dev | Revisar commits posteriores al merge del archivo; el comentario del dev es pista, no especificación |
| AGSVK-5190: asumió ambiente de test inexistente; vivook-web publica `main` directo en producción | `10-plataforma/ambientes.md` (qué no tiene test y a qué host pega cada petición) |
| AGSVK-5190: 7–9 citas reales en el calendario de Ventas | Simular respuestas en el navegador (parche de `fetch`, bloqueo de URL) antes de escribir; tope de escrituras reales por plan |
| Casos de otros tickets numerados como casos propios | `00-reglas-qa/criterios-y-veredictos.md`: "¿un fallo aquí cambia el veredicto de **este** ticket?"; si no, regresión u observación |
| Nombres de tablas/pantallas inventados a partir de comentarios con errores | No inventar; `<pendiente: …>` o verificar contra código/revisiones previas |
| Formato largo en Jira, REQ sin definir, mezcla de idiomas | `00-reglas-qa/evidencias-y-reportes.md`: tablas, CA del ticket, español |
| Ejecutor `CODE_REVIEW` inexistente: lectura de diff mezclada con `MANUAL` | Las estrategias ya distinguen `CODE_REVIEW`; el diseño v3 proponía agregarlo al enum `recommendedExecutor` |

Pendientes del diseño v3 que siguen abiertos según la fuente (verificar en el código de Auto-QA): texto doblemente codificado "InformaciÃ³n pendiente" en `qa-auditor.md`; `QA_JIRA_REQUIRE_APPROVAL` leído pero sin uso en una versión anterior (la documentación actual dice que sí se respeta: **contradicción a verificar**); búsqueda de PR por rama; archivo completo además del diff.

## Pasos para implementarlo (cuando se autorice tocar Auto-QA)

1. Puerto `KnowledgeProvider` + adaptador Markdown + variable `QA_VIVOOK_KB_DIR`.
2. Prueba de contrato: misma solicitud → mismos ids que `scripts/resolve_context.py` (AGSVK-5447, AGSVK-5360, AGSVK-5190).
3. Prompt: sección "Vivook context" con los documentos y su confianza; quitar `--add-dir` de la skill vieja.
4. Reporte: campo `knowledgeContext` con los datos de reproducibilidad.
5. Comparar planes con y sin la base en tickets ya revisados antes de activarlo en el webhook.
