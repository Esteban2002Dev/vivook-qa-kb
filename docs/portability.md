---
id: meta-portability
title: Portabilidad e instalación en otra PC o en otra IA
category: meta
projects: []
tags: [portabilidad, instalacion, respaldo, skills]
sources:
  - type: decision
    reference: prompt de construcción vivook-qa-kb (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Portabilidad

## 1. Obtener la base

Desde un **origen autorizado** (hoy: copia local de esta PC; más adelante, un remoto privado aprobado por Vivook):

```powershell
git clone <origen-autorizado>/vivook-qa-kb.git C:\ruta\vivook-qa-kb
# o copiar la carpeta completa (sin restricted/ si el medio no está autorizado para datos restringidos)
```

## 2. Verificar el contenido

```powershell
cd C:\ruta\vivook-qa-kb
python -m pip install -r scripts/requirements.txt
python scripts/validate_kb.py
python scripts/build_manifest.py --check
python scripts/scan_secrets.py
git log -1 --format=%H   # versión de la base que estás usando
```

Si `build_manifest.py --check` falla, el manifiesto no corresponde a los documentos: regenera con `python scripts/build_manifest.py` y revisa el diff.

## 3. Configurar la ruta

Define la variable para que skills y herramientas encuentren la base:

```powershell
[Environment]::SetEnvironmentVariable("VIVOOK_QA_KB_PATH", "C:\ruta\vivook-qa-kb", "User")
```

`restricted/` (datos operativos restringidos) **no viene en el repo**: cópiala a mano por un medio autorizado si esa PC la necesita.

## 4. Claude Code

Tres opciones, de menos a más integrada. Ninguna reemplaza las skills instaladas hoy hasta que lo decidas.

- **Solo contexto:** abrir Claude Code dentro de la carpeta de la base (lee `CLAUDE.md` → `AGENTS.md`), o desde otro proyecto con `claude --add-dir C:\ruta\vivook-qa-kb`.
- **Plugin local** (recomendado): la base trae `.claude-plugin/plugin.json` y `marketplace.json`. En Claude Code:
  ```
  /plugin marketplace add C:\ruta\vivook-qa-kb
  /plugin install vivook-qa-kb@vivook-qa-local
  ```
  Las skills quedan como `vivook-qa-kb:revisar-ticket`, `vivook-qa-kb:plan-de-pruebas` y `vivook-qa-kb:consolidar-conocimiento`, sin chocar con las skills personales actuales.
- **Enlace de skills sueltas** (alternativa): enlazar cada carpeta de `skills/` dentro de `%USERPROFILE%\.claude\skills\` con un nombre distinto al de las actuales (p. ej. `kb-revisar-ticket`). Requiere `VIVOOK_QA_KB_PATH`, porque desde un enlace la skill no puede subir dos niveles hasta la base.

Retirar las skills viejas (`plan-de-pruebas-vivook`, `revisar-ticket`) es un paso aparte, después de comparar resultados en tickets reales.

## 5. Codex, Cursor y otros agentes con `AGENTS.md`

Abre el agente con la base como carpeta de trabajo o agrégala al workspace; leen `AGENTS.md` por convención. Si el agente trabaja en otro repo, indícale la ruta de la base en sus instrucciones ("Lee <ruta>/AGENTS.md antes de planear QA de Vivook").

## 6. ChatGPT, Gemini u otras IA sin acceso a archivos

No cargan documentos solos ni soportan skills. Sube como conocimiento del proyecto, en este orden: `AGENTS.md`, `00-reglas-qa/`, `10-plataforma/ambientes.md`, `10-plataforma/arquitectura-general.md` y solo las carpetas de proyecto/dominio del trabajo. Para obtener exactamente esa selección:

```powershell
python scripts/resolve_context.py --ticket AGSVK-XXXX --description "..." --repo <repo> --with-content > contexto.json
```

Las skills se usan como texto de instrucciones (pegar el `SKILL.md`). Nunca subas `restricted/` ni `.env`, y solo a servicios autorizados para información interna de Vivook.

## 7. Auto-QA

Ver `docs/auto-qa-integration.md`. En resumen: `QA_VIVOOK_KB_DIR` apunta a la base; Auto-QA resuelve el contexto con el manifiesto y guarda el SHA del commit usado.

## 8. Actualizar

```powershell
git pull            # desde el origen autorizado
python scripts/validate_kb.py
```

El conocimiento nuevo entra por `inbox/` y revisión humana (`docs/contributing.md`). La memoria automática de cada agente es bandeja de entrada: se consolida con la skill `consolidar-conocimiento`.

## 9. Restaurar desde el respaldo de la migración

Las fuentes originales de la migración del 2026-12-06 están respaldadas, sin modificar, en:

`C:\Users\luich\Documents\_Work\vivook_work\_respaldos\vivook-qa-kb-fuentes-20261206\`

- `files\<source_id>\<ruta relativa>`: copia de cada fuente.
- `source-manifest.json`: ruta original, tamaño, fecha de modificación y SHA-256 de cada archivo.

Para comprobar o restaurar un archivo:

```powershell
Get-FileHash -Algorithm SHA256 "<respaldo>\files\mem-qa-review\cfdi-test-sin-sandbox.md"
# comparar con el sha256 del manifiesto; para restaurar, copiar el archivo a su ruta original (root + relative_path)
```

El respaldo contiene memorias con datos restringidos: no lo copies a medios no autorizados. Para generar un respaldo nuevo: `python scripts/inventory_sources.py --config sources.local.json --backup-dir <carpeta fuera del repo>` (`sources.local.json` no se versiona; usa `sources.example.json` como plantilla).
