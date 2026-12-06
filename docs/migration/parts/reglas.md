# Parte reglas

Destino: `00-reglas-qa/` (7 documentos) + `restricted/reglas-datos.md` (local, no versionado). Fecha de migración: 2026-12-06. Solo lectura sobre el respaldo `vivook-qa-kb-fuentes-20261206`.

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| mem-qa-review/MEMORY.md | (índice) | consolidada | Índice de memorias; cada entrada asignada a esta parte se trazó abajo. Las entradas de dominio/proyecto (correo duplicado, CRM, Monato 5283, etc.) corresponden a otras partes |
| mem-qa-review/alcance-acordado-por-dev.md | criterios-y-veredictos.md C3; evidencias-y-reportes.md ("Alcance revisado") | migrada | AGSVK-5474 |
| mem-qa-review/alcance-qa-solo-lo-reportado.md | criterios-y-veredictos.md C1, C2; principios.md P4; evidencias-y-reportes.md | migrada | AGSVK-5443; escala de prioridad |
| mem-qa-review/angular-es-la-referencia-actual.md | regresion-y-legacy.md L3 | migrada | Decisión del 11/11/2026 |
| mem-qa-review/bug-backend-fuera-de-ticket-front.md | criterios-y-veredictos.md C7 | migrada | AGSVK-5492; enlace a 30-dominios/control-egresos |
| mem-qa-review/comentarios-jira-con-tablas.md | evidencias-y-reportes.md | migrada | AGSVK-5719 |
| mem-qa-review/comentarios-jira-sin-marca-claude.md | evidencias-y-reportes.md; preferencias-del-operador.md | migrada | AGSVK-5858; mecanismo REST |
| mem-qa-review/correo-formato-mejorable-rechaza.md | criterios-y-veredictos.md C8a | migrada | AGSVK-5843 y matiz AGSVK-5860 |
| mem-qa-review/correos-celular-tabla-sin-scroll.md | criterios-y-veredictos.md C8b | migrada | AGSVK-5542/5737; nombre del diseñador → rol |
| mem-qa-review/error-solo-si-esta-en-produccion.md | criterios-y-veredictos.md C11; regresion-y-legacy.md L6 | migrada | AGSVK-5877 |
| mem-qa-review/excel-csv-validar-formato.md | principios.md P10; evidencias-y-reportes.md | migrada | AGSVK-5877/5876/5850 |
| mem-qa-review/falta-test-automatizado-no-bloquea.md | criterios-y-veredictos.md C6 | migrada | AGSVK-5836 |
| mem-qa-review/flujo-link-ticket-jira.md | flujo-de-qa.md; preferencias-del-operador.md | migrada | Ver contradicción F1/X1 |
| mem-qa-review/migracion-paridad-legacy.md | regresion-y-legacy.md L2 | migrada | AGSVK-5482 |
| mem-qa-review/migraciones-replican-legacy.md | regresion-y-legacy.md L2 | consolidada | Se fusionó con migracion-paridad-legacy (misma regla); AGSVK-5483 |
| mem-qa-review/monato-sin-acciones-destructivas.md | seguridad-y-restricciones.md S7 | migrada | Aparecía dos veces en la asignación; procesada una vez. Detalle de Monato en 20-proyectos/monato |
| mem-qa-review/no-reanudar-automatico-tras-limite.md | preferencias-del-operador.md | migrada | — |
| mem-qa-review/pendiente-de-confirmar-no-es-acuerdo.md | criterios-y-veredictos.md C3, C4 | migrada | AGSVK-5615 y 5586; nombre del autor del ticket → rol |
| mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md | flujo-de-qa.md ("Dónde se prueba"); seguridad-y-restricciones.md S4 | migrada | AGSVK-5571 |
| mem-qa-review/qa-avisos-solo-a-esteban.md | preferencias-del-operador.md; seguridad-y-restricciones.md S6 | migrada | AGSVK-5642; contradicción X3 |
| mem-qa-review/qa-sin-correos-ni-notificaciones.md | seguridad-y-restricciones.md S6; criterios-y-veredictos.md (⏸) | migrada | AGSVK-5564 |
| mem-qa-review/replicar-bug-natural-no-forzado.md | principios.md P11; evidencias-y-reportes.md | migrada | AGSVK-5293; sin `modified` propio, fecha del manifiesto 2026-11-09 |
| mem-qa-review/revision-humana-si-hay-front.md | principios.md P9; flujo-de-qa.md paso 0; criterios-y-veredictos.md C9 | migrada | AGSVK-5486/5500/5851 |
| mem-qa-review/rotacion-secretos-pendiente-no-rechaza.md | criterios-y-veredictos.md C10; seguridad-y-restricciones.md S9 | migrada | AGSVK-5620; nombre del dev → rol |
| mem-qa-review/soporte-no-gracias-por-paciencia.md | preferencias-del-operador.md | migrada | — |
| mem-qa-review/ticket-sin-descripcion-menos-estricto.md | criterios-y-veredictos.md C5 | migrada | AGSVK-5791 |
| mem-qa-review/titulo-chat-qa-con-titulo-ticket.md | preferencias-del-operador.md; flujo-de-qa.md | migrada | — |
| mem-qa-review/flujo-test-antes-de-master.md | flujo-de-qa.md; criterios-y-veredictos.md C12 | migrada | AGSVK-5080 |
| mem-qa-review/cfdi-test-sin-sandbox.md | seguridad-y-restricciones.md S2 | migrada | Solo la regla de seguridad; detalle de dominio va en 30-dominios/facturacion-cfdi. RFC del emisor → restricted |
| mem-qa-review/panel-staff-canal-whatsapp.md | seguridad-y-restricciones.md S8 | migrada | AGSVK-5849; ubicación del token descrita sin valor; nombre de quien pidió cuidado → rol |
| mem-qa-review/no-usar-daniel-maximiliano-ramirez.md | seguridad-y-restricciones.md S10 (genérico); restricted/reglas-datos.md | migrada | Identificadores solo en restricted |
| mem-qa-review/adjuntar-evidencia-jira-chrome.md | evidencias-y-reportes.md; criterios-y-veredictos.md C9 | migrada | AGSVK-5824 |
| mem-nest-api/MEMORY.md | (índice) | consolidada | Una sola entrada |
| mem-nest-api/feedback_language_spanish.md | preferencias-del-operador.md | migrada | Correo del operador excluido |
| mem-qa-review-claude/MEMORY.md | (índice) | consolidada | Idéntico a mem-vivook-qa/MEMORY.md. La entrada vivook-work-context no es de esta parte |
| mem-qa-review-claude/qa-workspace-folder.md | flujo-de-qa.md ("Dónde vive el trabajo"); evidencias-y-reportes.md; principios.md P16 | migrada | Idéntico (mismo SHA-256 58ed93d1835e…) a mem-vivook-qa |
| mem-vivook-qa/MEMORY.md | (índice) | consolidada | Duplicado de mem-qa-review-claude/MEMORY.md |
| mem-vivook-qa/qa-workspace-folder.md | flujo-de-qa.md | consolidada | Duplicado exacto |
| skill-plan-de-pruebas-vivook/referencia/reglas-qa.md | principios.md (reglas 2–10); regresion-y-legacy.md L1/L2; flujo-de-qa.md (ramas, estados); seguridad-y-restricciones.md S1–S5, S9; evidencias-y-reportes.md | migrada | Todas las reglas trazadas; datos de condos de QA → referencia a 60-datos-qa |
| skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md | flujo-de-qa.md ("Estructura del plan"); criterios-y-veredictos.md (criterio de salida) | migrada | Resumida en tabla, no copiada |
| skill-test-plan/SKILL.md | flujo-de-qa.md ("Plan pre-PR del desarrollador"); regresion-y-legacy.md L4; principios.md P5/P12 | migrada (parcial) | Solo reglas; flujo git/detección de repo → 50-estrategias-prueba/api |
| skill-test-plan/README.md | flujo-de-qa.md; evidencias-y-reportes.md | migrada (parcial) | Instalación/uso no es regla |
| skill-test-plan/template.md | evidencias-y-reportes.md; principios.md P12 | migrada (parcial) | Bloque Transversal y sección Evidencia |
| repo-vivook-qa-docs/PLAYBOOK.md | seguridad-y-restricciones.md S4 | migrada (parcial) | Solo la advertencia de correos reales; comandos y protocolos → 50-estrategias-prueba/playwright-web |
| repo-vivook-qa-docs/docs/protocolos.md | principios.md P13, P14; seguridad-y-restricciones.md S4 | migrada (parcial) | Descripción de protocolos y Supabase → 50-estrategias |
| repo-vivook-qa-docs/docs/practicas-de-trabajo.md | principios.md P15, P16; seguridad-y-restricciones.md S9, S11, X1, X4; evidencias-y-reportes.md | migrada | "Usa siempre Playwright para la app" → 50-estrategias (ver pendientes) |
| repo-vivook-qa-docs/docs/por-que-existe.md | principios.md P12; regresion-y-legacy.md L5 | migrada (parcial) | Argumento de adopción y CI no es regla; hallazgos de roles → 10-plataforma/roles-y-permisos |
| repo-vivook-qa-docs/CLAUDE.md | principios.md P1–P6, P13; regresion-y-legacy.md L1; seguridad-y-restricciones.md S1, S9 | migrada (parcial) | Solo método de decisión de bugs y reglas; mapa de plataforma → 10-plataforma, gotchas → 50-estrategias/playwright-web |

## Contradicciones

| # | Tema | Versión A (fuente, fecha) | Versión B (fuente, fecha) | Registrada en | Estado |
|---|---|---|---|---|---|
| F1 / X1 | Publicar en Jira sin aprobación | Nunca comentar sin aprobación humana (`repo-vivook-qa-docs/docs/practicas-de-trabajo.md`, 2026-10-22) | Publicar el plan y ejecutar sin confirmar (`mem-qa-review/flujo-link-ticket-jira.md`, 2026-11-09) | flujo-de-qa.md, seguridad-y-restricciones.md | pendiente |
| X2 | Prefijo de datos de prueba | `[PRUEBA QA]` (`repo-vivook-qa-docs/CLAUDE.md`, 2026-10-22) | `QA AGSVK-XXXX …` (`skill-plan-de-pruebas-vivook/referencia/reglas-qa.md`, 2026-12-01) | seguridad-y-restricciones.md | pendiente |
| X3 | Notificaciones en QA | Ninguna, ni a alias de QA (`qa-sin-correos-ni-notificaciones.md`, 2026-11-13) | Las que solo llegan al operador sí (`qa-avisos-solo-a-esteban.md`, 2026-12-03) | seguridad-y-restricciones.md | pendiente (probable evolución) |
| X4 | Listas de acciones prohibidas | No construir guardarraíles de acción (`practicas-de-trabajo.md`, 2026-10-22) | Prohibiciones explícitas para el agente (memorias nov–dic 2026) | seguridad-y-restricciones.md | pendiente (contextos distintos) |
| E1 | Columnas de la tabla de observaciones | `Prioridad · Observación · Detalle` (`alcance-qa-solo-lo-reportado.md`, 2026-10-30) | `Dónde · Qué pasa · Impacto` (`comentarios-jira-con-tablas.md`, 2026-11-23) | evidencias-y-reportes.md | pendiente |
| — | Nombre de lo igual-al-legacy | "Fuera de alcance" (`reglas-qa.md`) | "Observación comportamiento legacy" (memorias de migración) | regresion-y-legacy.md (nota) | no es contradicción de fondo; solo terminología |

## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)

| Tipo de dato | Fuente | Tratamiento |
|---|---|---|
| Nombre completo de residente real, su vivienda, CondoId y AptId | mem-qa-review/no-usar-daniel-maximiliano-ramirez.md | Genérico en S10; detalle en restricted/reglas-datos.md |
| Correo real de residente | ídem | restricted/reglas-datos.md |
| Clave de rastreo de un pago STP real ligado a la persona | ídem | restricted/reglas-datos.md |
| RFC del emisor CFDI de un condo | mem-qa-review/cfdi-test-sin-sandbox.md | restricted/reglas-datos.md |
| Correo personal del operador | mem-nest-api/feedback_language_spanish.md | Excluido (no se transcribe) |
| Ubicación del token del panel del canal (clave de `localStorage`) | mem-qa-review/panel-staff-canal-whatsapp.md | Se documenta el nombre de la clave (`vw_token`), nunca el valor |
| Nombres de colegas (diseñador, devs, autor de ticket, mantenedor del framework, responsable de mobile, quien pidió cuidado en el panel) | varias memorias y reglas-qa.md | Sustituidos por rol |
| Rutas de carpetas personales y archivo de códigos de recuperación | mem-qa-review-claude/vivook-work-context.md (no asignada) | No se usaron |

## Pendientes de validación

| # | Pendiente | Fuente |
|---|---|---|
| 1 | Si el criterio de correos en celular (sin scroll horizontal, manda el diseño) aplica también al estado de cuenta (AGSVK-5543); la fuente dice "probablemente" | correos-celular-tabla-sin-scroll.md |
| 2 | Resolver F1/X1: ¿la regla del framework de pedir aprobación para publicar sigue vigente para otros operadores o agentes? | practicas-de-trabajo.md vs flujo-link-ticket-jira.md |
| 3 | Unificar prefijo de datos de prueba (X2) y columnas de observaciones (E1) | ver Contradicciones |
| 4 | Si X3 permite correos a alias de QA del operador o solo WhatsApp/push a su número | qa-avisos-solo-a-esteban.md |
| 5 | "Para la aplicación Vivook usa siempre Playwright" frente al uso de navegador en vivo con la sesión del operador en las memorias; lo resuelve la parte `estrategias` | practicas-de-trabajo.md |
| 6 | Los enlaces a 10-, 20-, 30-, 50- y 60- apuntan a archivos que escriben otras partes; validar que existan al cerrar la migración | — |

## Documentos creados (id → archivo)

| id | Archivo |
|---|---|
| qa-principios | 00-reglas-qa/principios.md |
| qa-flujo-de-qa | 00-reglas-qa/flujo-de-qa.md |
| qa-criterios-y-veredictos | 00-reglas-qa/criterios-y-veredictos.md |
| qa-seguridad-y-restricciones | 00-reglas-qa/seguridad-y-restricciones.md |
| qa-regresion-y-legacy | 00-reglas-qa/regresion-y-legacy.md |
| qa-evidencias-y-reportes | 00-reglas-qa/evidencias-y-reportes.md |
| qa-preferencias-del-operador | 00-reglas-qa/preferencias-del-operador.md |
| (sin id, restringido) | restricted/reglas-datos.md |
