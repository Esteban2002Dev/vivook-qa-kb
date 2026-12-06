# vivook-qa-kb

Base central de conocimiento sobre Vivook y sus reglas de QA, independiente de la herramienta que la consuma (Claude Code, Auto-QA, Codex, Cursor, ChatGPT…).

- **Agentes:** empezar por [`AGENTS.md`](AGENTS.md).
- **Personas:** [`docs/architecture.md`](docs/architecture.md) explica el diseño; [`docs/contributing.md`](docs/contributing.md), cómo agregar conocimiento; [`docs/portability.md`](docs/portability.md), cómo llevarla a otra PC o a otra IA; [`docs/auto-qa-integration.md`](docs/auto-qa-integration.md), el contrato con Auto-QA.
- **Migración inicial (2026-12-06):** [`docs/migration/migration-report.md`](docs/migration/migration-report.md), [`docs/migration/source-inventory.md`](docs/migration/source-inventory.md) y [`docs/migration/source-to-knowledge-map.md`](docs/migration/source-to-knowledge-map.md).

## Comandos

```bash
python -m pip install -r scripts/requirements.txt   # PyYAML y jsonschema
python scripts/validate_kb.py                       # metadatos, ids, enlaces, fechas, secretos
python scripts/build_manifest.py                    # regenera kb-manifest.json
python scripts/scan_secrets.py                      # revisión de secretos antes de un commit
python scripts/resolve_context.py --ticket AGSVK-5447 --description "doble timbrado CFDI" --repo vivook-nest-api
```

## Seguridad

Repositorio **local**. No se publica en GitHub, Notion ni otro servicio hasta que haya autorización para guardar ahí información interna de Vivook. `restricted/`, `.env` y `sources.local.json` no se versionan.
