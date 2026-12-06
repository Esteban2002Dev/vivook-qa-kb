# Parte orquestador

Fuentes procesadas directamente por la sesión principal (skills, Auto-QA y diseño de integración).

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| skill-revisar-ticket/SKILL.md | skills/revisar-ticket/SKILL.md, 40-epicas/agsvk-5154-marketing-northstar.md | consolidada | Proceso genérico (modos, fases 1–5, auditoría A, definición D, homologación, riesgo, script, entrega) portado y generalizado a todo Vivook; lo específico de la épica 5154 lo migró la parte `proyectos` |
| skill-plan-de-pruebas-vivook/SKILL.md | skills/plan-de-pruebas/SKILL.md | consolidada | Pasos 1–5 portados; `referencia/` sustituida por capas de la base; ejecutores y Lee/Escribe del diseño de Auto-QA |
| qa-review-text/Claude/auto-qa-integracion-contexto-vivook.md | docs/auto-qa-integration.md | consolidada | Diseño v3 (29/10/2026) y hallazgos de AGSVK-5447 resumidos; detalle de implementación (ADF, tests) queda en la fuente, es específico del repo Auto-QA |
| qa-review-text/mejoras-auto-qa-AGSVK-5190.md | docs/auto-qa-integration.md, 00-reglas-qa/criterios-y-veredictos.md (C13, C14), 50-estrategias-prueba/code-review/README.md | consolidada | Lecciones 1–9 en la tabla "Lecciones previas"; reglas de alcance y nombres en C13/C14 |
| repo-auto-qa-docs/README.md | docs/auto-qa-integration.md | consolidada | Puertos, comandos, seguridad |
| repo-auto-qa-docs/docs/project-context.md | docs/auto-qa-integration.md | consolidada | Flujo funcional y arquitectura |
| repo-auto-qa-docs/docs/structured-audit-contract.md | docs/auto-qa-integration.md | consolidada | Contrato 1.0.0, veredicto determinista |
| repo-auto-qa-docs/docs/environment-configuration.md | docs/auto-qa-integration.md | consolidada | QA_JIRA_REQUIRE_APPROVAL (contradicción con nota v3 registrada) |
| repo-auto-qa-docs/docs/jira-webhooks.md | — | excluida | Documentación operativa propia de Auto-QA; vive en su repo y no describe Vivook |
| repo-auto-qa-docs/docs/pull-request-detection.md | — | excluida | Operativa de Auto-QA; la regla de buscar PR por llave y por rama está en 50-estrategias-prueba/code-review |
| repo-auto-qa-docs/docs/use-comand.md | — | excluida | Guía de comandos de Auto-QA; vive en su repo |
| repo-auto-qa-docs/.claude/agents/qa-auditor.md | — | excluida | Prompt del auditor de Auto-QA; se modificará cuando se integre (docs/auto-qa-integration.md) |

## Contradicciones

| Tema | Fuente A | Fuente B | Estado |
|---|---|---|---|
| `QA_JIRA_REQUIRE_APPROVAL` | qa-review-text/Claude/auto-qa-integracion-contexto-vivook.md (29/10): se lee pero ningún código lo usa | repo-auto-qa-docs/docs/environment-configuration.md: por defecto deja el job en PENDING_APPROVAL | pendiente: verificar en el código de Auto-QA (probablemente se implementó después de la nota) |

## Datos sensibles excluidos

Ninguno copiado. Las fuentes de Auto-QA nombran variables de credenciales (sin valores); en la base solo aparecen nombres de variables.

## Pendientes de validación

- Confirmar en el código actual de Auto-QA el estado de los puntos 0–5 del diseño v3.

## Fuentes fuera del inventario (no abiertas)

| Carpeta | Motivo |
|---|---|
| `vivook_work/Documentation/` | Documentos personales (contrato laboral); no relacionados con QA |
| `vivook_work/github-recovery-codes.txt` | Secreto personal; nunca se abre |
| `vivook_work/Seguimiento clientes/` | Seguimiento de incidentes de clientes con datos de clientes; posible conocimiento (p. ej. falla móvil de un cliente) pero requiere autorización: **pendiente** |
| `vivook_work/Development/DDBB/` (CRM VIVOOK, QUERIES) | Consultas SQL de BD; posible conocimiento de esquema: **pendiente** de revisión con cuidado de datos reales |
| `vivook_work/Development/postman_config - api publica/` | Colección Postman de la API pública; puede contener tokens: **pendiente** |
| Evidencia binaria de `QA REVIEW` (≈213 png, 166 jpg, 203 html, 76 json, 74 jsonl, 64 log, 61 js, 38 csv, …) | Evidencia cruda; se referencia por carpeta desde el registro de tickets; no es conocimiento ni se copia |
| `QA REVIEW/**/out/` | Salidas de scripts (evidencia cruda) |
| Repos de código de Vivook (`vivook-angular`, `vivook-nest-api`, `vivook2020-node`, `mobile-canvas`, `vivook-agents`, …) | Código, no documentación; no se alteran ni se leen en esta migración |
