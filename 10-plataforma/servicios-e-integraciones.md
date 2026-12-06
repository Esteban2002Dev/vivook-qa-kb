---
id: plat-servicios-e-integraciones
title: Servicios, APIs e integraciones externas de Vivook
category: platform
projects: [web-angular, backend-node, backend-nest, legacy-php-mithril, mobile]
tags: [apis, endpoints, integraciones, cfdi, stripe, stp, syscom, posthog, notion, jira, s3, swagger]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-endpoints.md
    note: endpoints por flujo capturados por intercepción el 2026-05-09
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-login.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-comunicacion.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-tickets.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/KRONOS.md
    note: solo la parte de plataforma (Supabase como catálogo)
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: memory
    reference: mem-qa-review/syscom-chapultepec-edge.md
  - type: memory
    reference: mem-qa-review/cfdi-test-sin-sandbox.md
  - type: memory
    reference: mem-qa-review/condos-prueba-admins-externos.md
  - type: memory
    reference: mem-qa-review/correo-qa-alias-y-gmail.md
  - type: memory
    reference: mem-qa-review/paginas-facelift-en-notion.md
  - type: memory
    reference: mem-qa-review/ingenieria-requerimientos-vivook.md
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/brief-ingenieria-requerimientos.md
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md
documented_at: 2026-12-01
verified_at: null
confidence: historical
status: conflict
sensitivity: internal
related: [plat-arquitectura-general, plat-ambientes, plat-roles-y-permisos]
---

# Servicios, APIs e integraciones

Topología de hosts y ambientes: [ambientes.md](ambientes.md). Los endpoints de cada dominio funcional (egresos, ingresos, CFDI, accesos…) viven en su carpeta de [../30-dominios/](../30-dominios/); aquí van los transversales.

## APIs propias

| API | Base | Autenticación | Notas |
|---|---|---|---|
| Nest test | `https://api-test.vivook.com/api/...` | `Authorization: Bearer <JWT_TOKEN>` | Swagger JSON en `/api-json` (rutas, tags, códigos sin abrir la UI) |
| Nest producción | `https://api-nst.vivook.com/...` | Bearer | QA no lo usa para probar PRs |
| Node legacy | `https://api-vvk.vivook.com/api/...` | `Authorization: <vvk:token>` (sin `Bearer`) en rutas de usuario; algunas rutas usan `app-token` | Mismo host en test y prod |
| API pública | repo `vivook-api-publica` | — | Pantalla de configuración: `/condominio/panel-del-administrador/api-publica` |
| Archivos | `uploads.vivook.com` (S3) | URL firmada de corta duración | Para ver un PDF firmado desde el navegador: `fetch` → blob → iframe en la misma pestaña |

**Descubrir rutas en Nest:** un 404 cuyo body dice `"Cannot GET/POST"` = la ruta no está registrada; un 404 o 403 sin ese texto = el handler existe y responde. El texto va al final del JSON de error: no truncar el body.

## Endpoints transversales conocidos

Capturados el 2026-05-09 en producción ‹historical · repo-vivook-qa-docs/docs/vivook-endpoints.md›, más los que aparecen en memorias posteriores.

| Flujo | Método y ruta | Backend | Descripción |
|---|---|---|---|
| Login | `POST /api/v2/auth/login` | Nest | Email y password |
| Login | `POST /api/v1/auth/login-condo` | Nest | Selección de condominio tras el login |
| Sesión | `GET /comunicacion/hello` | Nest | Health check / validación de sesión |
| Tickets | `GET /--tareas/form-options` | Nest | Opciones del formulario (categorías, prioridades) |
| Tickets | `GET /api/--tareas/v3/users/tasks` | Nest | Listado (params status, priority…) |
| Tickets | `POST /api/--tareas/v2/users/new-task` | Nest (ver contradicción) | Crear ticket |
| Usuarios | `POST /api/--tareas/v2/users/all` (con `app-token`) | Nest test | Lista usuarios/admins del condo; útil para revisar destinatarios de correos de admin |
| Posts | `GET /api/--comunicacion/secciones/posts-summary` | Node | Resumen de posts por sección (startDate, endDate, page, pageSize) |
| Posts | `POST /comunicacion/secciones-disponibles` | Nest | Secciones disponibles al crear post |
| Posts | `GET /ai/status` | Nest | Estado del módulo de IA; se consulta al abrir el formulario de post |
| Posts | `POST /comunicacion/v2/users/new-post` | Nest | Crear post |
| Cuentas | `GET /api/v2/user/admin-condos` | Nest | Condos donde el usuario/correo es admin, con su UserId por condo |
| Directorio | `GET /api/--directorio-principal/get/residents` (como admin) | Nest | UserId, correo, vivienda, ApmtId, UserIsAdmin |
| Correo | `GET https://api-vvk.vivook.com/api/v1/check?CondoId=<id>&Email=<correo>` | Node | 500 "No existe el email en el condominio." = correo libre en ese condo |
| Syscom | `GET /api/syscom-access-control/v1/config` | Nest | `config.enabled && config.facility_id` indica Syscom activo |

Observaciones de la captura de mayo: los posts mezclan backends (listado en Node, creación en Nest); los tickets usaban Nest en su totalidad.

## Login web

‹historical · repo-vivook-qa-docs/docs/vivook-login.md›

- URL: `webapp.vivook.com/2025/sessions/signin`. Campos Email y Password; el botón "Log in" se deshabilita si falta un campo o el email es inválido (validación del cliente, sin `mat-error`).
- Con credenciales incorrectas la app regresa a `/signin` **sin mensaje de error** (hallazgo UX de prioridad alta registrado por la suite).
- **reCAPTCHA invisible** activo en producción: bloquea clics programáticos en "Log in"; enviar con Enter funciona. Inactivo en previews.
- Tras el login aparece un diálogo de selección de condominio (buscar, seleccionar, "Ingresar") y luego el dashboard del condo. Endpoints: `v2/auth/login` → `v1/auth/login-condo`.
- La sesión PHP **no** se establece con el login de Angular: los módulos PHP abiertos desde ese contexto redirigen a login. Para alcanzarlos hay que pasar por el login de `vvk-2020`.
- Reglas de qué condos aparecen según su estatus: [roles-y-permisos.md](roles-y-permisos.md#acceso-según-el-estatus-del-condominio).
- Selectores y patrones de automatización: [../50-estrategias-prueba/playwright-web/README.md](../50-estrategias-prueba/playwright-web/README.md) (material en `inbox/pendientes-de-validacion/plataforma-automatizacion-web.md`).

## Editores y componentes de UI con efecto en pruebas

| Componente | Dónde | Nota de plataforma |
|---|---|---|
| TinyMCE | Comunicación (posts) | En previews puede faltar el `license_key` y entra en "evaluation mode" (más lento, elementos condicionales no aparecen): revisar el warning en consola antes de declarar fallo de UI |
| Quill | Tickets | Editor distinto al de comunicación |
| ag-Grid | Grids Angular | Virtualiza columnas; persiste `scrollLeft` en localStorage |
| Angular Material | Toda la webapp | Overlays CDK pre-renderizados |

## Integraciones externas

| Integración | Para qué | Qué saber en QA | Dominio |
|---|---|---|---|
| PAC / SAT (CFDI) | Timbrado y cancelación de facturas | Sin sandbox: timbrar en test genera CFDI reales y gasta timbres; las compras de timbres (Stripe) las hace la persona ‹documented · 2026-10-27› | [facturacion-cfdi](../30-dominios/facturacion-cfdi/README.md) |
| Stripe | Suscripción a Vivook, pago de residentes, compra de timbres | Los webhooks de Stripe no se auditaron en la ingeniería de requerimientos; `/checkout-response` sin `sid` muestra éxito sin verificar el pago (pregunta abierta) | [pagos](../30-dominios/pagos/README.md) |
| STP | Cobro por SPEI con CLABE por vivienda; ingresos STP | Los webhooks de STP no muestran autenticación en código (posible riesgo, pregunta abierta 12/11/2026) | [pagos](../30-dominios/pagos/README.md) |
| PayPal, OXXO, PayU, Pinpeo | Pagos legacy (PHP/Mithril) | Marcados obsoletos por inferencia; reembolso Pinpeo y domiciliación solo en Mithril | [pagos](../30-dominios/pagos/README.md) |
| Syscom / GoCheck | Control de accesos vehicular con RFID | En test solo un condo lo tiene activo (ver [../60-datos-qa/entornos-autorizados.md](../60-datos-qa/entornos-autorizados.md)); se activa con un JSON en system settings. Asignar/editar RFID (`POST /syscom-access-control/v1/vehicle`) crea persona y tarjeta en GoCheck y deja `UserId` en el vehículo: **no se revierte desde Vivook** ‹historical · 2026-11-12›. Con Syscom, "Mi Acceso" muestra una tabla agrupada (Asignar) en lugar de los botones Residentes/Vehículos | [accesos](../30-dominios/accesos/README.md) |
| Hikvision | Accesos | Sin documentar en la ingeniería de requerimientos | [accesos](../30-dominios/accesos/README.md) |
| Firebase | Hosting de previews de `vivook-angular`; Firestore para "Dispositivos" (`/dispositivos`) | Pertenencia y permiso de Dispositivos: pregunta abierta | — |
| Google Sheets | Fórmulas (Mithril `#!/formulas/google/sheets`) | — | — |
| WhatsApp (ARIA) | Canal de residentes | Límite de 5 comunicados por hora vive en memoria de una instancia (se pierde al reiniciar/escalar) | [aria](../20-proyectos/aria/README.md) |
| PostHog | Analítica de producto | QA no tiene acceso al panel: los eventos se leen en el navegador interceptando `window.Blob` (posthog-js arma el payload con `new Blob([json])`) | [marketing-seo](../20-proyectos/marketing-seo/README.md) |
| Correo transaccional | Avisos, estados de cuenta, invitaciones, notificaciones de admin | Casi todos los correos de Node/Nest de tipo admin (Mi perfil, página pública, tickets, reservaciones) van a **todos** los admins activos del condo. Node tiene una lista de condos con el template nuevo (`NEW_TEMPLATE_CONDO_IDS`); el condo de QA principal no estaba en ella al 12/11/2026 ‹historical› | [../00-reglas-qa/seguridad-y-restricciones.md](../00-reglas-qa/seguridad-y-restricciones.md) |

## Herramientas internas de conocimiento y gestión

| Herramienta | Uso | Nota |
|---|---|---|
| Jira (`vivook.atlassian.net`) | Tickets AGSVK, comentarios de QA | **No hay Confluence** (da 404): cuando se pide una "página de Jira" se refiere a Notion ‹historical · 2026-11-04› |
| Notion (página "Vivook" de la organización) | Documentación del Producto, Documentación Técnica, páginas Facelift (p. ej. "Directorio de viviendas y residentes - Facelift") | **Solo lectura** para QA. En las páginas Facelift el líder de QA escribe su revisión UI/UX en una subpágina; la revisión técnica va en una subpágina hermana, sin editar la suya |
| GitHub `AGS-Vivook` | Código y PRs | Ver repos en [arquitectura-general.md](arquitectura-general.md#repos-org-de-github-ags-vivook) |
| Supabase (proyecto de `Vivook-QA`) | Catálogo de la suite: tablas `pages`, `scrape_results`, `endpoints`, `screenshots`, `business_rules`, `acceptance_criteria`, `scripts`, `protocol_runs` | Los protocolos que persisten estado dependen de Supabase; la suite `pr-smoke` no. Ver [../50-estrategias-prueba/playwright-web/README.md](../50-estrategias-prueba/playwright-web/README.md) |

### Ingeniería de requerimientos (Notion)

Catálogo de requerimientos de toda la plataforma, en el Notion **privado** del líder de QA (no en el de la organización) ‹documented · mem-qa-review/ingenieria-requerimientos-vivook.md · 2026-11-12›.

| Elemento | ID |
|---|---|
| Página raíz "Vivook - Requirement Engineering" | `41491de6-ec73-8098-b8ec-f84a8d2e920d` |
| Base Módulos | `collection://323fbbd6-2e69-4440-9ee5-e1340a13a68e` |
| Base Pantallas | `df5e964f-66ab-44f2-8feb-6bd13757c3f7` |
| Base Reglas de negocio | `27bf3b1e-e979-44a9-a7db-d7b094e249cc` |
| Base Requerimientos | `26d21eb4-503a-4d5f-85d1-77f5e8c2cd44` |
| Página "Preguntas abiertas para producto" | `41691de6ec7381e0a9ebf03ce1e2d16c` |
| Documentación del Producto (org, solo lectura) | `27691de6-ec73-8048-b809-f304450ff738` |
| Documentación Técnica (org, solo lectura) | `24591de6-ec73-819d-a385-df251169ae50` |

- Estado al 12/11/2026: 23/23 módulos completos; 385 pantallas, 613 reglas, 225 requerimientos; 43 reglas "Inferida · por validar".
- Raíz: visión, actores, superficies, convenciones, glosario y 15 RNF transversales (RNF-SEG-001..004, RNF-PAR-001/002, RNF-DAT-001..004, RNF-AUD-001, RNF-FIS-001, RNF-USA-001, RNF-REN-001, RNF-AMB-001).
- Códigos: `RN-<MOD>-NNN` (reglas), `RF-<MOD>-NNN` (funcionales), `RNF-<MOD>-NNN`. Confianza por regla: "Verificada en código" (cita `repo/ruta:línea`), "Verificada en prueba", "Inferida · por validar". Estados de pantalla: Vigente, En migración, Reemplazada, Obsoleta.
- Duplicados: se dejan marcados `[DUPLICADO]` + Obsoleta, no se borran (decisión del 12/11/2026): 4 pantallas EDC y la pantalla STP CLABE.
- Mantenimiento tras un QA: editar la pantalla y reglas afectadas y la fecha "Última verificación".
- Las preguntas abiertas para producto (por módulo) están en `QA REVIEW/Ingenieria de requerimientos/preguntas-abiertas.md` y se reparten en [../30-dominios/](../30-dominios/).
- Lección de ejecución: seis subagentes grandes en paralelo agotaron la cuota dos veces sin escribir; funcionó un subagente por módulo, máximo dos a la vez, sin sub-subagentes y escribiendo pantalla por pantalla (~10–15 min y ~250–350k tokens por módulo).

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| 1 | `repo-vivook-qa-docs/docs/vivook-endpoints.md` (captura 2026-05-09): los tickets usan Nest en su totalidad, incluido `new-task` | `preguntas-abiertas.md` (12/11/2026): Angular todavía crea tickets (`new-task`) y sube adjuntos por Node, con la ruta Nest comentada | Cambio de código entre fechas, o diferencia entre `master` y el clon revisado | pendiente |
| 2 | `docs/vivook-tickets.md`: la URL de tickets usa el condo `454910` "Las Nuevas Vegas - 04" | Memorias y skill: Las Nuevas Vegas = `229212` | Pueden ser condos distintos con nombre parecido (producción vs test) | pendiente de validación |
