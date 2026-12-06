---
id: strat-api-comparar-endpoints
title: Comparar endpoints de migración Node → Nest desde un PR (modo contrato y respuestas reales)
category: test-strategy
projects: [backend-nest, backend-node]
tags: [migracion, paridad, contrato, gh, curl, nest, node, migration-tracker]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/SKILL.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/reference.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/SKILL.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/reference.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: caso 201 en Control de Ingresos con severidad baja
documented_at: 2026-10-22
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [strat-api, strat-code-review]
---

# Comparar endpoints de migración Node → Nest

Procedimiento de la skill `comparar-endpoints-migracion` del repo Vivook-QA (dos versiones; la "mejorada" agrega el paso 0.5 y la lista de diferencias esperadas). Repos: Nest `AGS-Vivook/vivook-nest-api` (base típica `develop`), legacy `AGS-Vivook/vivook2020-node` (base típica `master`). La regla de veredicto (paridad, legacy igual = observación) vive en [regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md); aquí solo el cómo.

Ejecutor: **API** (modo respuestas reales) o **CODE_REVIEW** (modo contrato).

## Modos

- **Contrato (por defecto):** lee el código en GitHub sin clonar y compara cómo *deberían* responder. No requiere servidores. Dejar claro que las respuestas son inferidas del código.
- **Respuestas reales (opcional):** con dos URLs alcanzables (Nest del PR desplegado y legacy), ejecuta el mismo request en ambos y compara cuerpo y status. GitHub no ejecuta código: sin URLs, se generan los curl para quien tenga servidores.

## Entradas

PR de Nest (URL o número) y lista de endpoints (método + ruta). Si no hay lista, generarla desde `migration_tracker` (paso 0.5). Opcional: URLs reales, cabeceras/auth, payloads.

## Pasos

1. `gh auth status` (cuenta con acceso a los repos privados de la organización).
2. (0.5) Lista desde `migration_tracker` (tabla Supabase del framework: tracker Node→Nest de 689 filas con módulo, sección, método, endpoint, descripción, repos consumidores, `migrado`, notas). Consulta REST filtrando `modulo=eq.<Modulo>` (y `migrado=eq.false` para los más riesgosos) con la clave de servicio tomada de variable de entorno, nunca escrita. Gotcha (PR#263, Contabilidad): `modulo` no siempre coincide con el nombre visible (era "Financ Varios"); reintentar con `seccion=ilike.*<palabra>*`.
3. Metadata y diff del PR: `gh pr view <PR> --repo <nestRepo> --json number,title,url,headRefName,headRefOid,baseRefName,files` y `gh pr diff`. Guardar `headRefOid` y leer todo en ese SHA.
4. Localizar implementaciones sin clonar: árbol `gh api "repos/<repo>/git/trees/<sha>?recursive=1" -q '.tree[].path'`; contenido `gh api "repos/<repo>/contents/<ruta>?ref=<sha>" -q '.content' | base64 -d`; búsqueda `gh api -X GET search/code -f q='@Get repo:<repo> path:src'` (solo indexa la rama por defecto; para el head del PR usar árbol + SHA). `--paginate` para respuestas grandes.
   - Nest: `@Controller` + método (`@Get`, `@Post`…), DTO con `class-validator`, tipo de respuesta, service.
   - Node: `router.get('/...')` / `app.post(...)`, middleware de validación, `res.json(...)`.
5. Extraer el contrato de cada lado: método y ruta con prefijos (`app.setGlobalPrefix`, versionado), path/query params, body y validaciones, forma de la respuesta (envoltura `{data}` vs plano), status de éxito y error, auth/headers.
6. Clasificar cada diferencia: 🔴 rompe contrato (ruta/método, campo renombrado o eliminado, tipo, status, validación más estricta que rechaza payloads antes válidos, envoltura); 🟡 riesgo (campo nuevo opcional, mensaje de error, orden, defaults); 🟢 equivalente.
7. (Real) `curl … | jq -S . > legacy.json`, ídem Nest, `diff`; status con `curl -s -o /dev/null -w "%{http_code}"`. Tokens: [API](README.md#tokens).
8. Salida: tabla `Endpoint | Aspecto | Legacy (Node) | Nest (PR) | Estado | Hallazgos` (Hallazgos obligatoria y concreta: `id: number → string`, `falta phone en Nest`, `envuelve en data`), curl por endpoint para ambos lados y resumen de riesgos 🔴/🟡 accionable para el dev. Si un endpoint de la lista no aparece en el PR, avisar (renombrado o no migrado).

## Diferencias esperadas al migrar a Nest

Contexto, **no** supresión automática:

- **`200` → `201` en POST de lectura/consulta**: confirmado en `control-ingresos`, `control-ingresos-general` y `bancos-cajas/:CondoId` (default de NestJS sin `@HttpCode(200)`). El autor original de la skill (AGSVK-4224) confirmó un caso en Mithril donde el consumidor valida `=== 200` y sí rompió. Marcar mínimo 🟡 con la nota "confirmar si algún consumidor valida el código exacto"; 🔴 si cambia de familia (2xx→4xx/5xx) o el body pierde datos. La decisión de aceptarlo es del equipo dev.
- **"No migrado" en el tracker**: cruzar con `reports/migration-tracker-cross-reference.json` del repo QA; el tracker se desactualiza en ambos sentidos. Una discrepancia es hallazgo aparte ("tracker desactualizado"), no ruptura del PR.

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Severidad del 200→201 | Hallazgo "🟢 Bajo" en Control de Ingresos: datos idénticos (26/26 campos), la UI Mithril lo tolera (`docs/hallazgos-abiertos.md`) | "Nunca bajarlo a 🟢; mínimo 🟡" (`comparar-endpoints-migracion-mejorada/reference.md`) | pendiente; mismo repo y fecha de archivo. Escalas distintas (prioridad de hallazgo vs severidad de diferencia). |
| Acceso a localhost | "QA no tiene acceso a los localhost" | QA local de node/nest ([QA local](qa-local-node-nest-sin-escribir.md)) | pendiente |
