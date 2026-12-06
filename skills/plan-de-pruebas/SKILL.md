---
name: plan-de-pruebas
description: >-
  Genera el plan de pruebas QA de un ticket de Jira de Vivook (AGSVK-*) usando la base
  vivook-qa-kb: selecciona solo las capas que el ticket toca, arma escenarios funcionales y de
  regresión con ejecutor (API, PLAYWRIGHT, MOBILE, CODE_REVIEW, MANUAL), precondiciones, datos
  de prueba autorizados y marca Lee/Escribe, sin ejecutar nada. Úsala cuando pidan "plan de
  pruebas de AGSVK-XXXX", "qué pruebo de este ticket" o cuando una automatización avise que un
  ticket pasó a Por revisar.
argument-hint: <AGSVK-XXXX> [salida: archivo | comentario-jira]
---

# Plan de pruebas QA · Vivook

Versión portable 1.0 (2026-12-06). Deriva de la skill `plan-de-pruebas-vivook`; el contexto que antes vivía en `referencia/` ahora está en las capas de vivook-qa-kb.

El plan **no ejecuta nada**: solo lee (ticket, PR, código, base) y escribe el plan. Nunca afirmes que un caso se ejecutó.

## 0 · Ubicar la base y cargar contexto

`KB` = carpeta con `AGENTS.md` de vivook-qa-kb (variable `VIVOOK_QA_KB_PATH`; si no, dos niveles arriba de este archivo; si no, pregunta). Lee `KB/AGENTS.md`.

Siempre: `KB/00-reglas-qa/` (en especial `criterios-y-veredictos.md`, `regresion-y-legacy.md`, `seguridad-y-restricciones.md`), `KB/10-plataforma/ambientes.md`, `KB/10-plataforma/arquitectura-general.md`, `KB/60-datos-qa/entornos-autorizados.md` y `KB/60-datos-qa/fixtures-publicables.md`.

Según el ticket (paso 2): `KB/20-proyectos/<p>/`, `KB/30-dominios/<d>/` (solo las secciones del módulo), `KB/40-epicas/<épica>.md`, el ticket en `KB/40-epicas/registro-de-tickets/`, y `KB/50-estrategias-prueba/<ejecutor>/`. Ayuda: `python KB/scripts/resolve_context.py --ticket <KEY> --description "<resumen>" --repo <repo> --epic <épica>` devuelve la lista, advertencias de vigencia e información faltante.

Documentos con `status: conflict`: usa ambas versiones como pregunta abierta o caso que distinga entre ellas; nunca elijas una en silencio. `KB/inbox/pendientes-de-validacion/` (sobre todo `historial-*.md`, con lo aprendido en tickets previos) se puede consultar con `grep` por la llave, el endpoint o el módulo: cítalo como `pending-validation`.

Sin acceso a Jira o GitHub: dilo en la primera línea, arma el plan con lo que haya (descripción dada, base, clones locales si los hay) y lista en *Datos necesarios* lo que falta leer.

No cargues la base completa. Toda afirmación de la base con confianza `historical`, `inferred` o `pending-validation` se usa como hipótesis: si el plan depende de ella, el caso lo dice ("según la base, no verificado en este PR").

## 1 · Leer el ticket (solo lectura)

- Estado: si no está en *Por revisar*, dilo en la primera línea y arma el plan como re-prueba o referencia.
- Numera CA1..CAn, pasos de "cómo probarlo", fuera de alcance, dependencias. Si el ticket agrupa varios bugs, cada bug es un CA.
- Todos los comentarios: APK/build/preview del dev, PR mencionados, revisiones QA previas y respuestas posteriores. "Así funcionaba en legacy" confirmado → fuera de alcance, no caso.
- Adjuntos: ábrelos si puedes; si no, di cuáles no revisaste.
- Error reportado por QA: sus pasos y "actual" son los casos base de re-prueba.
- Ticket sin descripción: plan por el objetivo, menos estricto (ver `00-reglas-qa/criterios-y-veredictos.md`).

## 2 · Ubicar el cambio

1. Módulo y superficie → proyectos y dominios de la base.
2. PR: comentarios; búsqueda por llave **y por rama** en cada repo candidato; lee los archivos, no la descripción. Sin PR: dilo y arma desde ticket y dominio. Si ya hay un plan automático (Auto-QA), di en qué cambia el tuyo.
3. Dónde se prueba (rama testing desplegada, preview, APK, CRM) según `10-plataforma/ambientes.md`, y qué superficie **no** tiene test (escribe en producción).
4. Consumidores: qué pantalla usa el backend cambiado y a qué backend apunta. Si sigue en legacy, el fix de Nest se verifica por API.
5. Migración legacy → Nest/Angular: casos de **paridad** (mismo input → misma salida).
6. ¿Produce algo que una persona ve? Entonces **requiere revisión humana** aunque diga "solo backend".

## 3 · Armar los escenarios

Por cada CA al menos un escenario; luego agrega casos QA (piso, no techo): flujo real del usuario; cada rol del flujo y cada dispositivo; notificaciones (primer plano, segundo plano, app cerrada, sin duplicados); listas paginadas (offsets, pull-to-refresh, ítem nuevo, vacía); matriz de datos (montos, fechas/zona horaria, textos largos/acentos/emoji, vacío, duplicado, doble submit); red y app en móvil (sin red, lenta, segundo plano, cold start, Android/iOS); permisos por rol y por nivel de grupo, URL directa sin permiso, aislamiento entre condominios; paridad con legacy; regresión de lo vecino que tocó el PR. Los casos propios de cada dominio están en `KB/30-dominios/<d>/`.

Cada escenario:

| Campo | Regla |
|---|---|
| Ejecutor | `API` (endpoints; host de test, nunca el de producción), `PLAYWRIGHT` (web), `MOBILE` (app), `CODE_REVIEW` (diff y tests del PR; no cuenta como validación funcional), `MANUAL` (dispositivo, revisión visual humana, datos reales) |
| Precondiciones | exactamente una que empieza con `Lee` o `Escribe: <qué se crea, dónde, quién lo ve>`; datos que falten como `<pendiente: …>` con la misma redacción en todos los casos |
| Datos | solo los de `60-datos-qa/`; nunca inventar IDs; datos restringidos como `‹ver restricted/…›` |
| Operaciones peligrosas | CFDI reales (máximo uno y solo si había que timbrarlo), CRM/Monato en producción, correos o notificaciones a terceros, crons/backfills, pagos: márcalas y propone alternativa (simular la respuesta en el navegador, tests unitarios del PR, lectura) según `00-reglas-qa/seguridad-y-restricciones.md` |
| Esperado | verificable (acción → resultado); visual con `⚠️ Revisión humana` |

Lo que no se puede ver desde la UI (cron, webhook, push): dilo y propone cómo verlo (logcat, red del navegador, `SELECT` para quien tenga acceso).

## 4 · Escribir el plan

Plantilla: `KB/50-estrategias-prueba/manual/plan-de-pruebas-ticket.md` (sección *Plantilla*), con la columna `Ejecutor` agregada a la tabla de casos; formato de comentario y evidencias en `KB/00-reglas-qa/evidencias-y-reportes.md`. Reglas:

- Primera línea: **¿Requiere revisión humana? Sí/No** y qué mirar.
- Tabla `# | Origen | Caso | Pasos | Esperado | Ejecutor | Lee/Escribe`; `Origen` = `CA<n>`, `TICKET`, `DEV` o `QA`.
- Secciones: Contexto de prueba (ambiente, condo, cuentas, build), Fuera de alcance (con el porqué y la fuente), Preguntas abiertas (no las conviertas en ❌), Datos necesarios (`<pendiente>` sin duplicar), Contexto usado de la base (ids de documentos y su confianza), Criterio de salida.
- Español, directo; nada de "validar que funcione". Fecha real del sistema.

Salida por defecto: `plan-pruebas-<KEY>-<YYYYMMDD-HHMM>.md` en la carpeta de trabajo del ticket y un resumen corto. Con `comentario-jira`: solo con OK explícito, sin mencionar a nadie y sin transicionar.

## 5 · Aprendizaje

Si QA corrige el plan (un caso que no era bug, un dato nuevo, una regla del dominio), no edites la capa canónica: propone la nota con la skill `consolidar-conocimiento`.
