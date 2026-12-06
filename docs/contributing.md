---
id: meta-contributing
title: Cómo contribuir a vivook-qa-kb
category: meta
projects: []
tags: [contribucion, secretos, validacion]
sources:
  - type: decision
    reference: prompt de construcción vivook-qa-kb (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Contribuir

## Agregar o corregir conocimiento

1. Escribe la nota en `inbox/pendientes-de-validacion/` (o usa la skill `consolidar-conocimiento`), con fuente, fecha y confianza.
2. Una persona revisa el diff propuesto y decide: integrar, fusionar con un documento existente, marcar conflicto o descartar.
3. Al integrar: un tema por documento, un documento por regla; enlaza en vez de copiar. Cumple `docs/conventions.md`.
4. Corre:
   ```bash
   python scripts/validate_kb.py
   python scripts/build_manifest.py
   ```
5. Borra del inbox (o marca como aplicada) la nota integrada.

## Nuevo documento

- Elige capa con la tabla de `docs/architecture.md`.
- `id` con el prefijo de la capa, único. `documented_at` = fecha de la fuente; `verified_at` solo si verificaste contra código o prueba.
- Para un proyecto nuevo, declara `repositories:` en su `README.md` para que `resolve_context.py` lo encuentre.
- Para que la descripción de un ticket seleccione un documento, usa `tags` y `keywords`.

## Revisión de secretos antes de cada commit (obligatoria)

1. `python scripts/scan_secrets.py` (o `--staged` para lo que vas a commitear). Debe dar 0 coincidencias; un falso positivo se permite con `<!-- scan-ok: motivo -->` en esa línea.
2. Revisa el diff a mano buscando: tokens, JWT, contraseñas, API keys, correos de personas, teléfonos, nombres de residentes o clientes, datos bancarios, montos de pagos reales, URLs internas no autorizadas.
3. Lo restringido va a `restricted/` (no versionado); los secretos, a ningún archivo de la base.
4. Opcional: instalar el hook local
   ```bash
   cp scripts/hooks/pre-commit .git/hooks/pre-commit
   ```
   que corre el escáner y el validador antes de cada commit.

Un repositorio privado **no** elimina estos riesgos: la regla aplica igual.

## Commits y publicación

- Los agentes no hacen commits automáticamente; una persona revisa y commitea.
- No publicar en GitHub, Notion u otro servicio hasta tener autorización para almacenar ahí información interna de Vivook.
