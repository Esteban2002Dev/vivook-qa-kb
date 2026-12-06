---
id: meta-architecture
title: Arquitectura de vivook-qa-kb
category: meta
projects: []
tags: [arquitectura, capas, diseno]
sources:
  - type: decision
    reference: prompt de construcción vivook-qa-kb (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Arquitectura

## Principio

El conocimiento es independiente de las herramientas que lo consumen. Claude Code, Auto-QA, Codex u otra IA leen esta base; ninguna es la fuente de verdad. Por eso todo es Markdown + YAML, sin servidor, sin base vectorial y con dos dependencias de Python solo para validar.

## Capas y por qué así

Las capas van de lo más estable a lo más volátil y de lo transversal a lo específico:

| Capa | Estabilidad | Regla de pertenencia |
|---|---|---|
| `00-reglas-qa` | Alta | Aplica a cualquier ticket, sin importar proyecto o dominio |
| `10-plataforma` | Media | Describe Vivook como sistema (ambientes, servicios, roles) |
| `20-proyectos` | Media-baja | Solo vale para una aplicación/repositorio (stack, rutas, cómo levantarla, trampas técnicas) |
| `30-dominios` | Media | Regla de negocio que cruza proyectos; **un solo lugar** por regla |
| `40-epicas` | Baja (histórica) | Contexto de una iniciativa; registro de tickets revisados |
| `50-estrategias-prueba` | Media | Cómo verificar, por ejecutor |
| `60-datos-qa` | Baja | Datos y entornos de prueba aprobados (sin secretos) |

Una afirmación que podría ir en dos capas va en la más general que la describa completa, y las demás enlazan. Ejemplo: "test.vivook.com llama a Node de producción" está en `10-plataforma/ambientes.md`; `20-proyectos/backend-node` y `00-reglas-qa/seguridad-y-restricciones.md` lo enlazan.

### Ajustes a la estructura propuesta (y por qué)

- `00-reglas-qa/preferencias-del-operador.md`: separa las preferencias personales del operador (idioma, horarios, a quién avisar) de las reglas de QA del equipo, para que otra persona pueda reutilizar la base sin heredarlas.
- `40-epicas/registro-de-tickets/`: los ~170 planes y resultados por ticket no se copian; se resumen en una bitácora (ticket, tema, fechas, veredicto, dominio, fuentes) que permite encontrar revisiones previas.
- `restricted/` (local, ignorado por git): separa datos operativos restringidos (personas reales, cuentas) del conocimiento versionable, como pide la sección de seguridad.
- `skills/*/SKILL.md` usan el formato estándar de skills (frontmatter `name`/`description`) en lugar del esquema de conocimiento, para poder instalarse tal cual.
- No se creó `inbox/` por proyecto ni subcarpetas vacías en `50-estrategias-prueba`: solo existen las carpetas con contenido.

## Metadatos y trazabilidad

Cada documento canónico lleva frontmatter validado con `schemas/knowledge-entry.schema.json` (ver `docs/conventions.md`): procedencia (`sources`), fecha de documentación distinta de la de verificación, nivel de confianza y estado. `scripts/build_manifest.py` genera `kb-manifest.json` desde ese frontmatter (no hay dos fuentes manuales).

## Ciclo de vida del conocimiento

```
memoria de un agente / resultado de QA / nota
        │  consolidar-conocimiento (extrae, compara, propone diff)
        ▼
inbox/pendientes-de-validacion/   ──revisión humana──▶  capas 00–60
                                                         │ validate_kb + build_manifest
                                                         ▼
                                     kb-manifest.json → resolve_context → agentes / Auto-QA
```

Lo observado con el tiempo baja de `verified-*` a `historical`; una contradicción deja `status: conflict` hasta que alguien la resuelve con evidencia.

## Fuera de alcance de esta fase

Sin RAG, sin base vectorial, sin servidor MCP, sin cambios en Auto-QA ni en los repos de Vivook.
