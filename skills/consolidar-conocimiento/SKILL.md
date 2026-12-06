---
name: consolidar-conocimiento
description: >-
  Incorpora conocimiento nuevo de Vivook a vivook-qa-kb con revisión humana: lee notas,
  memorias de un agente, resultados de QA o la carpeta inbox, extrae afirmaciones, las compara
  con la base, detecta duplicados y contradicciones y propone archivos nuevos o cambios como
  un diff para aprobar. Nunca borra memorias ni sobrescribe conocimiento aprobado. Úsala cuando
  pidan consolidar, pasar memorias a la base, revisar el inbox o "guardar lo aprendido".
argument-hint: <ruta de notas | memorias | inbox> [--aplicar-aprobado]
---

# Consolidar conocimiento en vivook-qa-kb

Versión 1.0 (2026-12-06).

`KB` = carpeta con `AGENTS.md` (variable `VIVOOK_QA_KB_PATH`; si no, dos niveles arriba de este archivo; si no, pregunta). Lee `KB/AGENTS.md` y `KB/docs/conventions.md`.

## Reglas

- **Solo propone.** El resultado es un diff o un conjunto de archivos en `KB/inbox/pendientes-de-validacion/` y un resumen. Aplicar cambios a las capas canónicas (`00`–`60`) requiere OK explícito de una persona sobre ese diff.
- **Nunca borra** memorias, notas ni skills de origen, y nunca reescribe una afirmación aprobada sin dejar registro de la versión anterior (sección `## Historial` del documento).
- **No convierte inferencias en hechos:** cada afirmación conserva su fuente y confianza (`docs/conventions.md`).
- **Sin datos sensibles:** tokens, contraseñas, correos reales, datos de residentes o bancarios no entran; los datos operativos restringidos van a `KB/restricted/` (local, no versionado) solo si son necesarios.

## Pasos

1. **Inventario de entrada:** lista las fuentes a procesar (archivos, memorias, notas del inbox) con fecha de modificación. Para memorias de un agente, toma también su índice.
2. **Extraer afirmaciones:** por cada fuente, una lista de afirmaciones atómicas con: qué afirma, módulo, proyectos, impacto en QA, escenarios que ayuda a comprobar, fuente (`<source_id>/<ruta>` o ticket), fecha, confianza propuesta.
3. **Comparar con la base:** busca por tags, palabras clave e ids (`KB/kb-manifest.json`, `grep`). Clasifica cada afirmación:
   - `nueva` → documento destino propuesto (capa y archivo según `AGENTS.md`).
   - `duplicada` → documento existente; agrega la fuente si aporta evidencia distinta.
   - `actualiza` → mismo tema con información más reciente; propone el cambio y mueve lo anterior a `## Historial` o a `status: historical`.
   - `contradice` → registra ambas versiones, causa posible y deja `status: conflict` + pregunta; no decidas cuál es verdadera.
   - `descartada` → motivo (sensible, efímera, fuera de Vivook).
4. **Proponer:** escribe en `KB/inbox/pendientes-de-validacion/consolidacion-<AAAAMMDD>.md` (frontmatter `category: inbox`) la tabla de afirmaciones y, para cada cambio a una capa canónica, el diff exacto (bloque ```diff```). Si se pide, genera también los archivos propuestos con sufijo `.propuesto.md` dentro del inbox.
5. **Validar:** `python KB/scripts/validate_kb.py` y `python KB/scripts/scan_secrets.py` sobre lo propuesto.
6. **Entregar:** resumen con conteo por clasificación, contradicciones y preguntas. Espera aprobación.
7. **Con aprobación (`--aplicar-aprobado`):** aplica solo lo aprobado, actualiza `documented_at` (fecha de la fuente, no la de hoy, salvo que sea una decisión de hoy) y `verified_at` solo si hubo verificación real, corre `python KB/scripts/build_manifest.py` y el validador, y marca en el archivo del inbox qué se aplicó. No hagas commit salvo que se pida.
