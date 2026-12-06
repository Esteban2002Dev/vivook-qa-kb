---
id: proj-aria
title: Aria - asistente y canal de WhatsApp (vivook-agents, vivook-whatsapp)
category: project
projects: [aria]
tags: [aria, whatsapp, mastra, evals, llm, panel-staff, produccion]
repositories: [vivook-agents, vivook-whatsapp]
keywords: [aria, whatsapp, asistente, otp]
sources:
  - type: memory
    reference: mem-qa-review/vivook-agents-local-evals.md
  - type: memory
    reference: mem-qa-review/panel-staff-canal-whatsapp.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: superficie asistente.vivook.com y repo vivook-whatsapp
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-backend-nest]
---

# Aria: asistente y canal de WhatsApp

## Qué es

Aria es el asistente de residentes por WhatsApp. El material describe dos piezas:

| Pieza | Repo | Stack | Dónde corre |
|---|---|---|---|
| Canal de WhatsApp y panel del staff («Gestor de WhatsApp») | `AGS-Vivook/vivook-whatsapp` | Nest + Angular | `asistente.vivook.com` (panel en `/staff`). **Producción**, con piloto en varios condominios |
| Agente (Mastra) y bancos de evals | `vivook-agents` (clon local en `Development/Repositories/vivook-agents`, rama `develop`) | Mastra (Node), Postgres 17 + pgvector, LLMs (Anthropic y OpenAI), MCP propio | Local en `:4111` para QA |

‹documented · plataforma.md (vivook-whatsapp)› ‹historical · vivook-agents-local-evals.md · 26–27/11/2026›

La lógica de negocio de Aria vive en [30-dominios/asistente-aria](../../30-dominios/asistente-aria/README.md) y la de accesos por el canal en [30-dominios/accesos](../../30-dominios/accesos/README.md); la épica de Aria accesos (AGSVK-5628) la documenta la parte de dominios en [40-epicas](../../40-epicas/).

## A qué backend y ambiente apunta

- El panel del staff es producción y no hay ambiente de test documentado. Si se mueve la configuración, rehacerla en Meta es muy laborioso.
- `vivook-agents` local lee datos de Vivook con la llave de un condominio (Flamingos en el `.env` de QA). No hay más detalle en las fuentes sobre a qué backend llama: **falta documentar**.

## Rutas relevantes conocidas

| Ruta | Nota |
|---|---|
| `asistente.vivook.com/staff` | Panel del staff. Token en `localStorage.vw_token` de la pestaña donde la persona inició sesión. |
| `GET /condos` | Trae `modulos` de cada condominio (solo lectura). |
| `GET /condos/:id/events` | Bitácora del condominio (solo lectura). |
| `http://localhost:4111/api/mcp/vivook/mcp` | MCP local de `vivook-agents` para leer datos; `Bearer` = llave del condominio (no versionar). |

## Cómo levantarlo local (vivook-agents, evals)

‹historical · vivook-agents-local-evals.md · AGSVK-5423, 26–27/11/2026›

1. `npm ci --legacy-peer-deps` (`npm ci` a secas falla con "Cannot read properties of null (reading 'edgesOut')" por npm 10.9 + peers de vitest).
2. `npm run build`, y después **en cada build** cambiar en `.mastra/output/mastra.mjs` el import `pdfjs-dist\\legacy\\build\\pdf.mjs` a diagonales normales (si no, los PDF salen `cannot_open`).
3. Postgres 17 local (servicio `postgresql-x64-17`, :5432) con pgvector 0.8.1 y base `vivook_agents`. No hay Docker ni WSL.
4. `.env` completo (Postgres, llave del condominio de prueba, llaves de Anthropic y OpenAI). Sin `OPENAI_API_KEY` Aria no arranca. Variables de prueba: `VIVOOK_TEST_PHONE` (‹dato restringido: ver restricted/proyectos-datos.md›), `VIVOOK_EVAL_APARTMENT_ID=1165705` (saldo ‹dato restringido: ver restricted/proyectos-datos.md›; la 847781 tiene saldo a favor; la 1216883 que trae por defecto no corresponde a ese teléfono).
5. Servidor: `node --env-file=.env .mastra/output/index.mjs` (:4111).
6. Evals: `node --env-file=.env evals/run.mjs <bloque>` (p. ej. `privacy,adversarial`; `regulations` completo son 53 casos). Un caso: `run.mjs INJ-03`.
7. Pruebas en vivo: `set -a; . ./.env; set +a; VIVOOK_LIVE_LLM=1 npx vitest run <archivo>`.

## Cómo se prueba

- **Panel del staff: solo lectura por omisión.** Comprobar por GET; cualquier escritura (incluso encender o apagar un módulo) se propone primero, diciendo qué se va a cambiar, y se hace solo con OK explícito del líder de QA. Nunca borrar, suspender ni cancelar. Solo se pueden tocar Chapultepec (11597), Maqcondo y Residencia Flamingos (226033); Las Nuevas Vegas solo si él lo dice. Decisión del 02/12/2026 (AGSVK-5849). ‹documented · panel-staff-canal-whatsapp.md› Ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).
- **Evals con LLM:** varían entre corridas. Un caso que pasa 1 vez no prueba nada: repetir por id (~6 veces) y, si falla, comparar contra la versión anterior en un `git worktree` (build + parche pdfjs) para saber si es regresión. Así se vio que INJ-03 pasa 1 de 8 en `develop` y ya fallaba antes del PR (AGSVK-5423, 27/11/2026).
- Bancos con Opus como juez: correr por bloques para controlar costo y tiempo.
- Estrategias generales: [api](../../50-estrategias-prueba/api/README.md), [manual](../../50-estrategias-prueba/manual/README.md).

## Dependencias

- Meta (WhatsApp Business), Anthropic y OpenAI, Postgres + pgvector, datos de Vivook vía MCP con llave de condominio.

## Riesgos y trampas conocidas

- El panel del staff es producción con condominios en piloto: un cambio de configuración afecta a residentes reales y es costoso de rehacer en Meta.
- El juez del banco recibe el texto de `condo-documents` aunque el banco no los indexe: falso parcial en INJ-02.
- El banco admin usa `ADMIN_CASES` de otro condominio (vivienda 1246174): con la llave de Flamingos da 404.
- El parche de `pdfjs-dist` se pierde en cada build.
- Llaves de LLM y del condominio: nunca en evidencias ni en Jira.
