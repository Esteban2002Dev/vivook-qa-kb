---
name: revisar-ticket
description: >-
  Revisión QA de un ticket de Jira de Vivook (AGSVK-*) de punta a punta usando la base
  vivook-qa-kb: interpreta descripción y criterios, decide el modo (revisión, auditoría de
  cierre, backlog, definición), ubica proyectos y dominios afectados, separa lo verificado de
  lo inferido, detecta riesgos y escrituras en producción, arma la matriz de casos y entrega
  veredicto por CA y borrador de comentario. Úsala cuando pidan revisar, probar, re-probar o
  auditar un ticket de Vivook.
argument-hint: <AGSVK-XXXX> [más llaves]
---

# Revisar un ticket de Vivook

Versión portable 1.0 (2026-12-06). Deriva de la skill `revisar-ticket` v7.3 (épica AGSVK-5154), generalizada a todo Vivook. Lo propio de la épica 5154 vive en `40-epicas/agsvk-5154-marketing-northstar.md`.

## 0 · Ubicar la base

`KB` = la carpeta que contiene `AGENTS.md` de vivook-qa-kb. Resuélvela así: variable `VIVOOK_QA_KB_PATH`; si no existe, dos niveles arriba de este archivo si ahí hay `AGENTS.md`; si no, pregunta la ruta. Lee `KB/AGENTS.md` (reglas de selección de capas y de confianza) antes de seguir.

Carga siempre: `KB/00-reglas-qa/` completo, `KB/10-plataforma/ambientes.md`, `KB/10-plataforma/arquitectura-general.md`, `KB/60-datos-qa/entornos-autorizados.md`. El resto, solo lo que el ticket toque (paso 2). Para seleccionar puedes usar `python KB/scripts/resolve_context.py --ticket <KEY> --description "<resumen>" --repo <repo> --epic <épica>`.

El valor no está en correr lo que el dev ya escribió: está en **lo que nadie pidió probar** y en **descartar lo que no es bug** (lo que ya hacía legacy). Toda revisión termina con casos faltantes, aunque todo pase.

## 1 · Modo (lo decide el estado real en Jira, no quien pide)

| Modo | Cuándo | Pasos |
|---|---|---|
| Revisión | *Por revisar*, o hay PR sin cerrar | 1 → 7 |
| Auditoría de cierre | *Finalizada* / *Por liberar* | 1, 2, 3, A, 7 (nada que escriba) |
| Backlog | *Backlog* / *En curso* sin PR | 1, 2, 3 → casos propuestos; busca si el código vecino ya lo hace o lo contradice |
| Definición / config | sin código propio (diseño, inventario, configuración de plataformas, ticket de QA) | 1, D, 7 |

Desempate: si el tipo es definición/config gana el tipo; si Jira dice Backlog pero ya hay PR abierto, es Revisión. Si quien pide y Jira no coinciden, dilo.

## 2 · Contexto (solo lectura)

1. **Ticket:** campos, descripción, CA literales (numéralos CA1..CAn), "cómo probarlo", fuera de alcance, dependencias, **todos** los comentarios y adjuntos (ábrelos si puedes; si no, di cuáles no revisaste). Si hubo rechazo, lo que se re-revisa es lo que respondió el dev **después**, y su respuesta no cierra nada sin verificarla contra código o prueba. Un acuerdo documentado recorta alcance; un "pendiente de confirmar" unilateral, no (ver `00-reglas-qa/criterios-y-veredictos.md`).
2. **Épica y hermanos:** busca la épica en `KB/40-epicas/` y el ticket en `KB/40-epicas/registro-de-tickets/` (revisiones previas, veredictos). Lee los hermanos que tocan el mismo dato o archivo.
3. **Proyectos y dominios:** con `KB/10-plataforma/arquitectura-general.md` ubica superficie (Angular, Mithril/PHP legacy, Node, Nest, app móvil, Aria/WhatsApp, Monato, CRM, sitio) y carga `KB/20-proyectos/<p>/README.md` y `KB/30-dominios/<d>/`. Si el dominio no existe en la base, dilo como información faltante.
4. **Código:** busca el PR en comentarios, luego por llave **y por nombre de rama** en cada repo candidato (la búsqueda de texto no mira ramas). Lee los archivos del PR, no solo su descripción: un archivo cambiado que la descripción no menciona es un cambio silencioso → caso de regresión. Anota queries, constantes, crons, endpoints. Procedimiento en `KB/50-estrategias-prueba/code-review/README.md`.
5. **¿Dónde está el cambio?** rama destino, merge, ¿llegó a la rama de producción del repo? (cada repo tiene la suya; `testing/*` no es producción). Merge ≠ desplegado. Si testing diverge de producción, la evidencia en test no vale para producción. Atribuye por commit, no por PR.
6. **Consumidores y backend real:** si es backend, qué pantalla lo usa y a qué backend apunta esa pantalla (ver `10-plataforma/ambientes.md`). Si la pantalla sigue llamando a legacy, el fix de Nest solo se verifica por API.
7. **Quién más escribe el dato** (otro sistema, cron, legacy) y qué significa cada valor de catálogo según quién inserta la fila.
8. **Accesos:** decide aquí qué no vas a poder ver (BD, CRM, analítica, dispositivo) y prepara la consulta de lectura para quien sí tenga acceso. Secretos en código: repórtalos aparte, nunca el valor.
9. **Fechas:** evidencia previa anterior al merge no prueba el código actual. Si la descripción o los CA cambiaron después de una revisión previa, sus casos se rehacen.

Documentos con `status: conflict`: plantea ambas versiones; no elijas una en silencio. El inbox (`KB/inbox/pendientes-de-validacion/historial-*.md`) guarda lo aprendido en tickets previos: búscalo con `grep` por llave, endpoint o módulo y cítalo como `pending-validation`. Sin acceso a Jira o GitHub, dilo al inicio y lista lo que no pudiste leer.

Cada afirmación que uses de la base lleva su confianza: `historical` y `inferred` son hipótesis hasta confirmarlas en código o prueba; dilo en la entrega.

## 3 · Matriz de casos

Tabla `# | Origen | Caso | Esperado | Ejecutor | Lee/Escribe | Cubierto por`.

- Origen: `CA<n>`, `TICKET` (pasos de un Error), `DEV` (casos del dev), `QA` (agregado).
- Ejecutor: `API`, `PLAYWRIGHT`, `MOBILE`, `CODE_REVIEW`, `MANUAL` (ver `KB/50-estrategias-prueba/`).
- Cubierto por: revisión previa con evidencia válida (posterior al merge, método que reproduce al usuario real, muestra representativa). No repitas lo cubierto.
- Agrega siempre que aplique: lectura del código vs CA; consistencia entre hermanos; todos los caminos de entrada y salida; negativos y bordes; matriz de datos (montos, fechas/zona horaria, textos, vacío, duplicado, doble submit); permisos por rol y por nivel de grupo, y aislamiento entre condominios; paridad con legacy antes de llamar regresión; runtime que el código no muestra (eventos, SPA, payload a terceros); flujo real del usuario aunque el CA no lo pida. Las listas por tipo de cambio están en `KB/50-estrategias-prueba/`; las de cada dominio, en `KB/30-dominios/<d>/`.
- Si el ticket produce algo que una persona ve (pantalla, PDF, exportable, correo, plantilla), la primera línea dice **⚠️ Requiere revisión humana** y qué mirar.

## A · Auditoría de cierre

¿El cambio está en producción o solo en testing? Changelog del ticket (quién cerró, si se saltó QA, cierre antes del merge a producción). Commits posteriores al cierre en los archivos del PR. Evidencia por CA posterior al merge. Decisiones pedidas después del cierre. Pendientes sin ticket propio. Hermanos posteriores o PR abiertos que lo contradicen. Veredicto: `✅ cerrado bien` / `🟡 cerrado con huecos` / `❌ debería reabrirse`.

## D · Definición / configuración

Compara la fuente única externa (fecha de edición) contra el código que la consume y contra decisiones posteriores; lo definido que no existe en ningún repo; accesos de terceros necesarios; un ticket de config/QA cerrado sin evidencia es ⚠️.

## 4 · Antes de cualquier ❌

Aplica `KB/00-reglas-qa/criterios-y-veredictos.md` y `KB/00-reglas-qa/regresion-y-legacy.md`: ¿lo hacía igual legacy?, ¿está fuera del alcance acordado?, ¿depende de una definición pendiente (⚠️ con pregunta, no ❌)?, ¿el bug es de un backend fuera del ticket (va en ticket aparte)?, ¿se reprodujo de forma natural y no forzada?, ¿la prueba usó el objeto y el ambiente correctos?

## 5 · Riesgo y permiso

Sigue `KB/00-reglas-qa/seguridad-y-restricciones.md`. Primero cierra por código, luego con datos reales que ya existen. Lo que solo lee se corre sin preguntar; lo que escribe se agrupa (qué se crea, dónde, quién lo ve: residentes reales, Ventas, SAT, terceros) y se pide **una** autorización para el bloque. Nunca crons/backfills no acotables, ni CFDI reales salvo el estrictamente necesario, ni acciones destructivas en Monato/CRM, ni correos o notificaciones a terceros. Revisa en `10-plataforma/ambientes.md` qué superficie no tiene ambiente de test.

## 6 · Ejecución

Según el ejecutor, sigue `KB/50-estrategias-prueba/<x>/README.md`. Escribe el esperado antes de correr. Si una corrida se corta, revisa si la escritura llegó antes de repetir. Guarda evidencia como indica `KB/00-reglas-qa/evidencias-y-reportes.md`. Nunca afirmes haber ejecutado algo que no ejecutaste.

## 7 · Entrega (en el chat; nada publicado sin OK)

1. ¿Requiere revisión humana? Sí/No y qué mirar.
2. Veredicto: `✅ Por liberar` / `❌ Regresa a dev` / `⏸ Bloqueado (falta X)` (o el de auditoría/backlog).
3. Tabla de CA ✅/❌/⚠️/⏸ con una línea de evidencia cada uno.
4. Hallazgos (❌ y ⚠️): pasos · esperado · actual · evidencia · prioridad · ¿regresión o preexistente? · ¿confirmado o hipótesis? · tipo (Error solo si ya está en producción).
5. Casos que el dev no cubrió y cuáles se corrieron.
6. Preguntas por destinatario (dev, producto, ventas, marketing) y accesos a pedir.
7. Borrador de comentario Jira en tablas (formato en `00-reglas-qa/evidencias-y-reportes.md`).
8. Conocimiento nuevo: propón una nota para `KB/inbox/pendientes-de-validacion/` (skill `consolidar-conocimiento`), no edites capas canónicas sin revisión.

No comentes, transiciones ni reasignes en Jira sin OK explícito para ese ticket.
