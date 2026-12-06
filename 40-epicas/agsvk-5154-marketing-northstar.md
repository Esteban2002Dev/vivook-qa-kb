---
id: epic-agsvk-5154-marketing-northstar
title: AGSVK-5154 Marketing Northstar (atribución, lead, Pixel, demo, eventos, cliente)
category: epic
projects: [marketing-seo, crm, backend-node, backend-nest, web-angular]
tags: [agsvk-5154, atribucion, utm, pixel, ga4, demo, customer-type, subscribe-date, crm]
sources:
  - type: skill
    reference: skill-qa-epica-atribucion-marketing/SKILL.md
    note: contexto, términos, checklist por bloque, formato del comentario
  - type: skill
    reference: skill-revisar-ticket/SKILL.md
    note: método v7.3 (22/10/2026), riesgos de escritura, interceptación, casos mínimos
  - type: skill
    reference: skill-revisar-ticket/referencia/estado-por-ticket.md
    note: hechos T1–T9 y estado por ticket con corte 22/10/2026
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
    note: inventario de datos de QA a excluir; CLI-2 y teléfonos existentes
  - type: memory
    reference: mem-qa-review/crm-sin-ambiente-test.md
    note: crm3 = producción; oportunidades de QA
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: requires-validation
sensitivity: internal
related: [proj-marketing-seo, proj-crm]
---

# AGSVK-5154 · Marketing Northstar

> Estado de los tickets con **corte 22/10/2026**. Antes de usar cualquier fila, re-verificar el estado en Jira y los PR (por llave **y** por nombre de rama): cambian el mismo día.

## Objetivo

Seguir a cada persona desde el anuncio hasta el pago: **Anuncio → Lead → Demo → Cuenta → Cliente → Ingreso**. Northstar es quien define la medición y la tabla `utm_medium` → clasificación ‹inferred: las fuentes lo nombran como dueño de esas definiciones y del documento de SEO, sin decir qué es›.

## Términos

| Término | Significado |
|---|---|
| Lead | Admin que se registra y queda como oportunidad en el CRM (`admin_vivook_crm.opportunity`). |
| CondoId / condo_id | Llave que une BD, GA4, Google Ads y Meta. |
| Cookie `vvk_attr` | Guarda el origen ~90 días (dominio `.vivook.com`). |
| `clas_origen` | pagado, email, referido_ia, organico, referido, directo (por `utm_medium`: cpc/paid_social → pagado; email; organic; IA → referido_ia; sin datos → directo). |
| First / last touch | Primera fuente / última fuente identificable antes del registro. El directo no pisa al last touch. |
| UTM, gclid, fbclid | utm_source/medium/campaign/term/content; IDs de clic de Google Ads / Meta. |
| Tipos de oportunidad | `DM` = demo; `VW` = Vivook Web (registro). |
| Estados de oportunidad | `P` (inicial de VW), `S`, `A`, `R`, `N` (`OpptyStatus`). |
| Subscribe Date | Fecha del primer pago en el condominio interno "Vivook Suscritos" (7798; CondoId ↔ aptoId). `fechaSuscrito` **no sirve** (vale `0000-00-00` y el cron no la toca). |
| Customer Type | Nuevo / Existente (cliente, multicondominio) / Recuperado (manual por agente, CLI-4). "Reactivado" = "Recuperado" (decisión de producto, 5185). Se evalúa sobre el administrador, no sobre cualquier usuario con el mismo correo. |
| Pixel de Meta | ID 2268386293237836 (pendiente confirmar que es de Vivook). | <!-- scan-ok: ID público de Meta Pixel -->

‹documented · skill-qa-epica-atribucion-marketing/SKILL.md›

## Bloques y prefijos

ATR (atribución), PIX (Pixel/lead), GA4 (eventos web), DEM (agenda una demo), CLI (conexión con cliente), EVT (eventos del funnel de demo). Tickets relacionados de tracking: AGSVK-4982, AGSVK-5122.

## Fuera de alcance (no es bug)

Conversions API de Meta; automatizaciones de Intercom para la demo; cambios al flujo de prueba gratis; medición de producto con PostHog (AGSVK-5122).

## Bloqueos externos conocidos

Tabla `utm_medium` → clasificación (Northstar); Pixel; acceso a Google Workspace; reglas de agenda (Ventas); definición de lead de demo vs. lead de prueba. Un CA que depende de uno de estos es **⏸ Bloqueado (falta X)**, no ❌.

## Proyectos y ambientes que toca

- [marketing-seo](../20-proyectos/marketing-seo/README.md) (`vivook-web`, sin preview: todo cae en producción).
- [crm](../20-proyectos/crm/README.md) (`crm-nest`/`crm-angular`, `main` = producción).
- [backend-node](../20-proyectos/backend-node/README.md) (`register-lead`, `createLead`), [backend-nest](../20-proyectos/backend-nest/README.md) (`src/vivook-suscritos`, evento `subscribe`, recuperación de contraseña), [web-angular](../20-proyectos/web-angular/README.md) (signup, `isNewPerson`).
- La BD del preview y de testing es la de producción.

## Hechos transversales (corte 22/10/2026)

| # | Hecho | Qué cambia en la revisión |
|---|---|---|
| T1 | Las preguntas de backend de CLI y DEM van al dev de backend del CRM, autor de crm-nest #33/#37/#38, node #1951/#1957/#1958/#1960 y nest #503/#507 (la simulación v3 lo identificaba con otro nombre). vivook-web #113–#118 son del dev web. | A quién preguntar. |
| T2 | 5184 usa `Naturaleza='I'` + `Saldado='Y'` (crm-nest #38); 5186 usa el primer `'I'` con `Importe>0` **sin** Saldado. | La comparación 5184↔5186 es "con/sin Saldado". |
| T3 | node #1960 (rama `AGSVK-5325`, 21/10) hace que `createLead` deje las DM nuevas en `S`; las VW siguen en `P`. | 5171 CA1 deja de ser ❌; faltaba cubrir los 3 caminos. |
| T4 | Regla de dominio de producto (5185): dominio de empresa → se clasifica por dominio; **todo `@vivook.com` = Existente**; genéricos por correo. Sin PR al corte. | Cuando salga, los alias `qa+…@vivook.com` ya no sirven para el camino "Nuevo": hace falta un dominio genérico o un dominio de prueba sembrado por el dev. |
| T5 | Google Ads manda `pagead/conversion`, `ccm/conversion` y `/ccm/form-data` + `/pagead/form-data` con `em` desde el paso 1 de la demo. | Interceptar también `**/pagead/**`, `**/ccm/**`, `googleads.g.doubleclick.net`; si no, cada registro es conversión real. |
| T6 | Ningún PR abierto a `master` de vivook-angular llevaba `isNewPerson`. | Los casos de lead en la app se corren en `webapp.vivook.com` (prod), no en test. |
| T7 | reCAPTCHA activo solo en producción (sin verificar). | Pasada de selectores en prod primero; si bloquea, el caso pasa a manual. |
| T8 | vivook-web #118 (abierto): calendario propio apagado salvo `?calendario=propio` (en `sessionStorage` `vvk_calendario`); sube `script.js?v=260` en ~24 HTML y `AGENDAR_DEMO_VERSION` 2→3. | Al mergear: humo de PIX-2 (PageView), GA4-4 (`form_start`), GA4-5 (`whatsapp_click`), `cta_click` y flujo de demo sin bandera. |
| T9 | La entrega 2 de la demo dejó de ser agenda de Google + Apps Script: es **calendario propio en www** con servidor de Vivook (descripción de 5174 reescrita 21/10). Ningún backend de DEM-3/DEM-4 tenía PR. | Los casos de la simulación v3 para 5173–5177 basados en la agenda de Google quedan obsoletos. |

‹historical · skill-revisar-ticket/referencia/estado-por-ticket.md›

## Estado por ticket (corte 22/10/2026)

Solo lo que cambia qué se prueba, con qué dato u oráculo, o el veredicto. "Prod" = rama de producción del repo.

### ATR · PIX · GA4

| Ticket | Estado y código | Qué cambia |
|---|---|---|
| 5159 ATR-5 | Finalizada. vivook-angular #1322 (AGSVK-5366) movió la recuperación de contraseña de Node a Nest `/api/v1/auth/password-recovery/{request,validate,reset}`. | La evidencia previa (recuperación con "+") es del código legacy: repetir en webapp prod con alias con "+", y con mayúsculas/espacio final (trim). Escribe: correo y cambio de contraseña de una cuenta QA. |

Tras el merge de #118 aplica T8 a 5163/5181/5182/5180.

### DEM entrega 1 y CRM

| Ticket | Estado y código | Qué cambia |
|---|---|---|
| 5167 DEM-1 | Finalizada (diseño). CA4 sin aprobación; TyC ausente en el asistente (confirmado en prod). | Oráculo de "sin horarios / error al agendar": la réplica DEM-13 (`/prototipos/demo-calendario-propio`), no el iframe de Google. Figma no accesible. |
| 5168 DEM-5 | Finalizada sin QA. web #107/#113/#114 en prod. | 4 fallas en prod sin PR: sin TyC; teléfono "abc" avanza, avisa a Ventas y **no crea DM**; "Volver" en móvil; sin cookie no van `clas_origen`/`pag_primera`. Re-correr al haber PR. |
| 5169 DEM-7 | Finalizada → auditoría. node #1958 + #1960 en prod. | DM nueva por los 3 caminos (pestaña "Prueba gratis", X en Home, cita hasta "¡Listo!") → `OpptyStatus='S'` en los 3. Aviso Web3Forms antes de la DM; caminos sin DM (Volver móvil, "← Atrás"+X, cerrar pestaña, tel "abc"). |
| 5170 DEM-8 | Finalizada → auditoría. node #1951/#1957 en prod. | CA4 cerrado por decisión de producto (fecha = creación del sitio). Conteo con `GET /opportunities/condos?registroFrom=` × `GET /opportunities?Tipo=DM` usando fecha de alta del condo. Una DM ligada conserva S/A/R/N (no P): el filtro "Prueba" de crm3 no muestra cuentas que vinieron de demo (definición, no ❌). Demo→cuenta no crea VW. |
| 5171 DEM-9 | Finalizada. crm-nest #35, crm-angular #41, node #1960 en prod. | CA1 ✅ por #1960. CA2 (historial) se movió a 5386: no reportarlo como ❌ de 5171. Quedó una cita real "[PRUEBA QA] no asistir" (28/10) pendiente de cancelar. |
| 5172 DEM-10 | En curso; QA publicada. | Esperar PR de las 4 fallas de 5168. Faltaban: Atrás del navegador y girar a >900 px desde "Horario"; cerrar pestaña en "Horario" (pagehide). |
| 5324 DEM-12 | Backlog, sin PR. | Propuesta del dev: sin campo nuevo; CA1 = `Tipo='DM'`, CA2 = `Tipo='VW'`, CA4 = `CustomerType` N/E; "Registro demos" como estado de la DM choca con S/A/R/N y con el historial de 5386. CA5 (backfill) sin respuesta. |
| 5386 (historial CRM) | Backlog. Absorbe 5171 CA2; no cubre el historial de `CustomerType`. | S→A→R sobre una DM `[PRUEBA QA]` (p. ej. 1140834) → 2 filas con antes/después/fecha/usuario (solo BD); cambiar solo `CustomerType` → ¿fila?; guardar sin cambios → 0 filas. |

### DEM entrega 2 (calendario propio) y registro orgánico

| Ticket | Estado y código | Qué cambia |
|---|---|---|
| 5173 DEM-2 | En curso, sin PR. | Las invitaciones salían a nombre de una persona del equipo web: el remitente debe ser la cuenta de 5388. Ningún JSON de credenciales versionado (`private_key`, `client_email`). |
| 5174 DEM-3 | En curso, backend sin PR. Contrato en #118: `GET <url>/horarios?desde&hasta` → `{horarios:[ISO UTC]}`. | Zonas con `timezoneId` (Bogotá, Santiago con DST, Madrid 25/10, Los Ángeles 1/11, una de media hora); zonas fuera del mapa `CIUDADES` muestran el id crudo; el inicio de semana usa la fecha local del navegador; GET público con rango enorme o ráfaga → 400 o acotado. |
| 5175 DEM-4 | Backlog. Contrato `POST <url>/citas`. | Por código de #118 la cita se crea **antes** que la DM y el POST no lleva IdOppty, reCAPTCHA ni atribución. Casos: orden register-lead vs `/citas`; POST sin reCAPTCHA → rechazo (preferir código); carrera con 2 contextos → 1 cita + 409. |
| 5176 DEM-6 | Backlog; #118 abierto, solo local. | Los dos estados de la bandera y su persistencia; `calendario-demo.js` no se descarga sin bandera; con bandera la DM se crea en el paso 3: re-correr todas las salidas. Con `?calendario=propio` en prod el paso 1 escribe de verdad. |
| 5177 DEM-11 | Backlog sin asignar. Depende de 5173/5174/5175/5176/5190/5388. | CA8: ya no aparecen "Ya agendé mi demo" ni el iframe de Google. CA7: Google falla → error, sin cita, DM en S, 0 eventos. |
| 5388 (cuenta Google) | Backlog. | Evidencia obligatoria: nombre de la cuenta + confirmación del admin de Workspace. |
| 5389 DEM-13 | Por liberar. #115–#117 en prod (réplica pública, noindex). | CA6 (aprobación de producto) sin evidencia; 7 sugerencias de QA sin ticket. |
| 5405 DEM-14 | En curso, sin PR. | No se sabe cuál es la "página de registro orgánico" (probablemente `webapp…/sessions/signup`): confirmarla antes de probar. |
| 5406 DEM-15 | Backlog. Depende de 5405, 5155, 5324. | Si la página es Angular, CA4/CA5 (`lead` solo si `isNewPerson`) fallan en prod aunque pasen en test (T6). Sin cookie, web no clasifica y Angular sí. La cookie `.vivook.com` viaja de webapp a www, las UTM de la URL no. |

### EVT

| Ticket | Estado y código | Qué cambia |
|---|---|---|
| 5188 EVT-2 | Finalizada sin QA. web #114 en prod. | CA2 "demo realizada" sin código (❌ se mantiene). CA3 sin PII: Ads `form-data` manda `em` desde el paso 1, antes de enviar (⚠️, choca con TyC ausente). Con #118 en modo ejemplo no debe salir `demo_booked`. |
| 5190 EVT-4 | Backlog, prioridad Alta. | #118 agrega un 2.º origen de `demo_booked` (solo GA4, sin Meta) antes de `registrarLead` → sin `oppty_id`. En modo EJEMPLO (`?calendario=propio` sin servidor) muestra un asesor ficticio y **sale `demo_booked`** → esperado 0. Nuevo evento `demo_calendar_view` no inventariado. |

### CLI

| Ticket | Estado y código | Qué cambia |
|---|---|---|
| 5184 CLI-1 | Finalizada (22/10). crm-nest #38 (`Naturaleza='I' AND Saldado='Y'`). | El ❌ de v3 (cargo 'A') ya no aplica. Muestra de 5 condos activos (`CondoStatus='S'`, alta 2026) contra el estado de cuenta del 7798; ingreso parcialmente aplicado como primer pago; clientes sin oportunidad quedan fuera (`JOIN`). CA3: 98/8712 negativos (pago antes del alta) sin respuesta de producto. |
| 5185 CLI-2 | En curso tras 2.º rechazo. node #1951 en prod; sin PR de la regla de dominio. | Solo Nuevo/Existente/Recuperado → CA1 deja de ser ❌. Existente = ya hay condominio registrado con ese correo o dominio (no depende de pago ni de oportunidad). Al haber PR: correo nuevo `@vivook.com` → E, sin lead ni conversión en web, app y demo; frontera de genéricos (live.com, yahoo.com.mx, prodigy.net.mx, mayúsculas, subdominio). CA3 sigue ❌ en app prod (T6). |
| 5186 CLI-3 | Por revisar. Solo #507 → `testing/backend`; `develop` sin `src/vivook-suscritos`. | El cron corre solo con NODE_ENV de prod; lo probado en testing no es lo que irá a prod (diff contra #507 cuando exista el PR final); el código no manda `debug_mode` (sin DebugView); **no correr** el POST manual (no acotable). |
| 5325 CLI-4 | Por revisar (decisión de producto). crm-nest #37 + crm-angular #43 en prod. | Se guarda quién/cuándo solo de la última modificación; 5386 no cubre `CustomerType` → CA3 ⚠️ definición pendiente. Marcar `R` en una oportunidad `[PRUEBA QA]` (p. ej. 1140822) y cambiar solo el estatus → ¿se conserva quién marcó R? |

Sin cambios respecto a la simulación v3 al 22/10: 5155, 5156, 5157, 5158, 5160, 5161, 5162, 5163, 5164, 5165, 5166, 5178, 5179, 5180, 5181, 5182, 5183, 5187, 5189, 5191.

## Cómo se revisa un ticket de la épica

El método vive en las skills de origen (`skill-revisar-ticket` v7.3 y `qa-epica-atribucion-marketing`); lo general está en [flujo de QA](../00-reglas-qa/flujo-de-qa.md), [criterios y veredictos](../00-reglas-qa/criterios-y-veredictos.md) y [evidencias y reportes](../00-reglas-qa/evidencias-y-reportes.md). Lo propio de esta épica:

- **Modos por estado real en Jira:** Revisión (Por revisar o PR abierto), Auditoría de cierre (Finalizada/Por liberar, sin escribir nada), Backlog (casos propuestos), Definición/config (sin código: diseño, inventario, GA4/Ads/Meta/Workspace).
- **Homologación antes de cualquier ❌:** si el CA depende de una definición compartida (primer pago, estado inicial, quién es lead, nombre de evento, Customer Type) y ticket, código y otro ticket no coinciden, el veredicto es **⚠️ definición pendiente** con la pregunta para producto/marketing.
- **Escrituras:** cerrar primero por código y con datos que ya existen; lo que escribe (registrar condo, crear oportunidad, avisar a Ventas, citas) se pide en un solo bloque de permiso. Datos con `[PRUEBA QA]` y alias `qa+<ticket>-<caso>` del dominio de Vivook (ojo con T4), registrados en el inventario de datos de QA a excluir. **Nunca** correr crons, backfills o endpoints manuales no acotables.
- **Terceros:** interceptar GA4, PostHog, Pixel y Google Ads (lista en [marketing-seo](../20-proyectos/marketing-seo/README.md#tracking)).
- **Casos mínimos por bloque:**
  - ATR: cookie con UTMs/gclid/fbclid/referrer y expiración; `clas_origen`; first/last touch; Safari/ITP, incógnito, correos con "+", UTMs con mayúsculas/espacios/encoding, referrer vacío, cliente existente que registra otro condo, zona horaria.
  - PIX: un disparo por registro (también al recargar y con Atrás), `ev=Lead` y GA4 con condo_id, no dispara si falla o si no es nuevo, Aviso de Privacidad.
  - GA4: nombre exacto, parámetros, un disparo, no dispara en errores; DebugView solo con acceso.
  - DEM: validaciones, filtro por cargo, doble submit, DM con atribución, liga demo↔cuenta, estados y conteo; entrega 2: horarios, zona horaria, choques.
  - CLI: Subscribe Date contra al menos 5 clientes a mano; primer pago devuelto; Customer Type; Recuperado persiste; evento `subscribe` uno por condo.
  - EVT: cada evento en su paso, con parámetros y sin duplicados.
  - Siempre: navegación SPA sin recargar y payload completo de terceros; todas las entradas y salidas del flujo (cada camino se corre).
- **Citas en Google Calendar** (entrega 1): la agenda pide un código al correo de la reserva; usar un alias del correo de la persona, leer el código en Gmail (solo lectura), tomar el horario más lejano y nombrar "[PRUEBA QA] no asistir"; la cita queda en la agenda de Ventas hasta cancelarla.
- **Comentario en Jira:** "Revisión QA · AGSVK-XXXX", Estatus, Entorno, Cómo se probó, tabla de CA (✅/❌/⛔ Bloqueado con evidencia) y motivo; bugs en formato corto (pasos, esperado, actual, evidencia, prioridad). No comentar ni transicionar sin OK.

## Relación con otras épicas

- AGSVK-5531 (verificación por WhatsApp, OTP-*): toca los mismos formularios; desde el 25/11/2026 en producción, toda QA crea leads reales ([marketing-seo](../20-proyectos/marketing-seo/README.md#verificación-del-teléfono-por-whatsapp-otp)).
- AGSVK-5922 "Marketing - Northstar" (SEO-1..8): ver [marketing-seo](../20-proyectos/marketing-seo/README.md#seo).

## Pendientes de validación

- Todo el estado por ticket es del 22/10/2026: re-verificar en Jira/GitHub.
- Pixel ID sin confirmar como de Vivook.
- Cita real de QA del 28/10/2026 en la agenda de Ventas: confirmar que se canceló.
