# AGENTS.md · Vivook QA Knowledge Base

Punto de entrada para cualquier agente (Claude Code, Codex, Cursor, ChatGPT, Auto-QA u otro). Responde en español.

## Qué es

`vivook-qa-kb` es la **fuente de verdad documental** sobre Vivook (plataforma de administración de condominios) y sobre cómo se hace QA ahí. Ninguna herramienta (Claude Code, Auto-QA) es la fuente de verdad: todas leen de aquí. Es Markdown con frontmatter YAML: se lee sin herramientas especiales.

## Capas

| Carpeta | Contiene | Cuándo leerla |
|---|---|---|
| `00-reglas-qa/` | Reglas de QA transversales: alcance, bug vs esperado, legacy vs nuevo, veredictos, tipo Error/Tarea, seguridad y operaciones prohibidas, evidencias y formato de reportes; preferencias del operador | **Siempre**, completa |
| `10-plataforma/` | Arquitectura general, **ambientes** (qué apunta a producción), servicios e integraciones, roles y permisos, glosario | Siempre `ambientes.md` y `arquitectura-general.md`; el resto según el ticket |
| `20-proyectos/<p>/` | Conocimiento técnico por aplicación: `web-angular`, `legacy-php-mithril`, `backend-node`, `backend-nest`, `mobile`, `aria`, `monato`, `crm`, `marketing-seo` | Solo los proyectos que el ticket toca |
| `30-dominios/<d>/` | Reglas de negocio transversales (CFDI, egresos, ingresos, cuentas por pagar, accesos, pagos, residentes, …). La lógica de negocio vive **solo aquí** | Solo los dominios del ticket |
| `40-epicas/` | Contexto histórico de iniciativas y `registro-de-tickets/` (tickets ya revisados y su veredicto) | Si el ticket pertenece a una épica o ya se revisó |
| `50-estrategias-prueba/<x>/` | Procedimientos por ejecutor: `api`, `playwright-web`, `mobile`, `code-review`, `manual` | Según cómo se va a verificar |
| `60-datos-qa/` | Entornos y datos de prueba autorizados (condominios, cuentas por rol, sin secretos) | Antes de planear o ejecutar |
| `skills/` | Skills portables: `revisar-ticket`, `plan-de-pruebas`, `consolidar-conocimiento` | Si tu herramienta soporta skills; si no, léelas como procedimientos |
| `inbox/pendientes-de-validacion/` | Conocimiento extraído que **aún no** está validado ni integrado | Solo como pista; nunca como hecho |
| `docs/` | Arquitectura de la base, convenciones, contribución, portabilidad, integración con Auto-QA, migración | Para mantener la base |
| `restricted/` | Datos operativos restringidos, **solo local** (no versionado) | Solo si existe en esta PC y el caso lo necesita |

`kb-manifest.json` es el índice generado (ids, tags, proyectos, dominios, repos, relaciones, hash). No lo edites a mano.

## Cómo seleccionar contexto para un ticket

No cargues toda la base. Selecciona por sistemas afectados:

1. Siempre: `00-reglas-qa/`, `10-plataforma/ambientes.md`, `10-plataforma/arquitectura-general.md`, `60-datos-qa/entornos-autorizados.md`.
2. Por cada repo o superficie afectada: `20-proyectos/<p>/`.
3. Por la funcionalidad: `30-dominios/<d>/` (solo secciones relevantes).
4. Si hay épica: `40-epicas/<agsvk-NNNN-…>.md`; busca la llave del ticket en `40-epicas/registro-de-tickets/`.
5. Por ejecutor: `50-estrategias-prueba/<x>/`.

Ejemplos: ticket de NestJS → `00`, `10`, `20-proyectos/backend-nest/`, `30-dominios/<d>/`, `40-epicas/<épica>`, `50-estrategias-prueba/api/` y `code-review/`. Ticket móvil → `00`, `10`, `20-proyectos/mobile/`, `30-dominios/<d>/`, `50-estrategias-prueba/mobile/`.

Ayuda automática (solo lectura, sin red): `python scripts/resolve_context.py --ticket AGSVK-XXXX --description "…" --repo <repo> --epic AGSVK-YYYY` devuelve los documentos, el motivo de cada uno, su confianza, advertencias y lo que falta.

## Cómo interpretar fuentes y confianza

Cada documento declara en su frontmatter `sources`, `documented_at`, `verified_at`, `confidence` y `status` (detalle en `docs/conventions.md`).

| confidence | Trátalo como |
|---|---|
| `verified-code` | Comprobado en el código citado en `verified_at`; el código pudo cambiar después |
| `verified-test` | Probado con evidencia en esa fecha |
| `documented` | Decisión o documento interno; vigente salvo que algo posterior lo contradiga |
| `historical` | Fue cierto cuando se observó; **no** lo presentes como comportamiento actual garantizado |
| `inferred` / `pending-validation` | Hipótesis; dilo así en tu salida |

`status: conflict` → hay afirmaciones contradictorias registradas: no elijas una en silencio, reporta ambas. Afirmaciones en línea pueden llevar su propia marca `‹confianza · fuente · fecha›`.

## Cómo evitar información desactualizada

- Compara `documented_at` / `verified_at` con la fecha del ticket y del PR. Con más de ~60 días, o si el PR toca ese código, verifica antes de afirmar.
- Las migraciones (legacy PHP/Mithril → Angular, Node → Nest), cambios de endpoints, roles/permisos, procesos financieros e integraciones envejecen rápido: confirma contra el PR o el código.
- Si lo que observas contradice la base, la observación con evidencia gana para tu entrega, y propones la corrección (ver abajo).

## Restricciones de QA (resumen; manda `00-reglas-qa/seguridad-y-restricciones.md`)

- Varias superficies **no tienen ambiente de test** y escriben en producción (ver `10-plataforma/ambientes.md`). Antes de cualquier escritura, revisa a qué backend pega.
- No timbrar CFDI reales salvo el estrictamente necesario; no acciones destructivas en Monato ni en el CRM; no correr crons/backfills no acotables; no enviar correos ni notificaciones a terceros; no pagos reales.
- Lo que solo lee se puede ejecutar; lo que escribe se agrupa y se pide autorización humana una vez.
- Nada se publica en Jira, GitHub u otro servicio sin OK explícito. La aprobación final de un ticket con salida visual requiere revisión humana.
- Nunca afirmes haber ejecutado una prueba que no ejecutaste. Nunca escribas secretos ni datos personales en reportes.

## Cómo reportar información faltante o nueva

- Información que la base no tiene: dilo explícitamente en tu salida ("la base no documenta X") y usa `<pendiente: …>`; no la inventes.
- Conocimiento nuevo o correcciones: no edites las capas `00`–`60` directamente. Escribe una nota en `inbox/pendientes-de-validacion/` (o usa la skill `consolidar-conocimiento`) con fuente, fecha y confianza; una persona la aprueba.
- Antes de proponer cambios: `python scripts/validate_kb.py` y `python scripts/scan_secrets.py`.
