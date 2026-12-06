---
id: meta-source-inventory
title: Inventario de fuentes de la migración (2026-12-06)
category: meta
projects: []
tags: [migracion]
sources:
  - type: decision
    reference: generado por scripts/build_migration_reports.py
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Inventario de fuentes

Generado por `scripts/build_migration_reports.py` desde el manifiesto del respaldo (SHA-256 de cada archivo en `source-manifest.json` del respaldo) y las tablas de `docs/migration/parts/`. La columna *Sensibilidad* sale de un escaneo automático de patrones sobre la fuente original: indica que la fuente contiene ese tipo de dato, no que se haya copiado a la base.

Total: **406 archivos**. Estado: excluida: 46, migrada: 360.

## Raíces de origen

| source_id | Ruta de origen | Archivos |
|---|---|---|
| `mem-nest-api` | `%USERPROFILE%/.claude/projects/c--Users-luich-Documents--Work-vivook-vivook-nest-api/memory` | 2 |
| `mem-qa-review` | `%USERPROFILE%/.claude/projects/C--Users-luich-Documents--Work-vivook-work-QA-REVIEW/memory` | 74 |
| `mem-qa-review-claude` | `%USERPROFILE%/.claude/projects/C--Users-luich-Documents--Work-vivook-work-QA-REVIEW-Claude/memory` | 3 |
| `mem-vivook-qa` | `%USERPROFILE%/.claude/projects/C--Users-luich-Documents--Work-vivook-work-Development-Repositories-Vivook-QA/memory` | 3 |
| `qa-review-pdf` | `%USERPROFILE%/Documents/_Work/vivook_work/QA REVIEW` | 4 |
| `qa-review-text` | `%USERPROFILE%/Documents/_Work/vivook_work/QA REVIEW` | 277 |
| `repo-auto-qa-docs` | `%USERPROFILE%/Documents/_Work/vivook_work/Development/Repositories/QA/auto-qa` | 8 |
| `repo-vivook-qa-docs` | `%USERPROFILE%/Documents/_Work/vivook_work/Development/Repositories/Vivook-QA` | 22 |
| `skill-plan-de-pruebas-vivook` | `%USERPROFILE%/.claude/skills/plan-de-pruebas-vivook` | 7 |
| `skill-qa-epica-atribucion-marketing` | `%USERPROFILE%/.claude/skills/synced/7df9ea7a-c635-4ad0-b8ce-edf4b0a852a7_b79903e9-8709-48ed-bdc9-6fd4c2d03089/qa-epica-atribucion-marketing` | 1 |
| `skill-revisar-ticket` | `%USERPROFILE%/.claude/skills/revisar-ticket` | 2 |
| `skill-test-plan` | `%USERPROFILE%/.claude/skills/test-plan` | 3 |

## Fuentes

| Fuente | Tipo | Tema principal | Categoría (destino) | Sensibilidad | Modificado | Duplicados | Estado |
|---|---|---|---|---|---|---|---|
| `mem-nest-api/MEMORY.md` | memoria de agente |  | — | interna | 2026-07-16 |  | migrada |
| `mem-nest-api/feedback_language_spanish.md` | memoria de agente | User wants all communication in Spanish, not English | — | interna (correos) | 2026-07-16 |  | migrada |
| `mem-qa-review-claude/MEMORY.md` | memoria de agente |  | — | interna | 2026-10-22 | igual a mem-vivook-qa/MEMORY.md | migrada |
| `mem-qa-review-claude/qa-workspace-folder.md` | memoria de agente | Where QA work goes — Playwright code in the Vivook-QA repo (branch + PR), ticket reviews in QA REVIEW\\AGSVK-<n>; the QA REVIEW\\Claude fold | — | interna | 2026-10-22 | igual a mem-vivook-qa/qa-workspace-folder.md | migrada |
| `mem-qa-review-claude/vivook-work-context.md` | memoria de agente | Map of the user's Vivook work folders (vivook_work) — existing Vivook-QA Playwright framework, repos, per-ticket QA folders | — | interna (correos) | 2026-10-22 | igual a mem-vivook-qa/vivook-work-context.md | migrada |
| `mem-qa-review/MEMORY.md` | memoria de agente |  | — | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/adjuntar-evidencia-jira-chrome.md` | memoria de agente | Cómo subir capturas/archivos de evidencia como adjuntos de un ticket Jira (el MCP de Atlassian no adjunta) | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/alcance-acordado-por-dev.md` | memoria de agente | Si el dev documenta en Jira que una junta recortó el alcance, evaluar contra ese alcance; lo excluido va como observación | — | interna | 2026-11-03 |  | migrada |
| `mem-qa-review/alcance-qa-solo-lo-reportado.md` | memoria de agente | El veredicto QA cubre solo el problema que reporta el ticket; lo demás va como observaciones con prioridad, sin bloquear | — | interna | 2026-10-30 |  | migrada |
| `mem-qa-review/angular-es-la-referencia-actual.md` | memoria de agente | Lo que hace Angular en webapp.vivook.com es el comportamiento actual y la referencia; PHP/Mithril son legacy | — | interna | 2026-11-12 |  | migrada |
| `mem-qa-review/angular-local-contra-backends-test.md` | memoria de agente | Probar un PR de Angular que aún no está en testing - ng serve local con proxy a api-vvk/api-test (node rechaza localhost por CORS) | 20-p | interna | 2026-11-25 |  | migrada |
| `mem-qa-review/app-beta-play-emulador.md` | memoria de agente | Revisión previa a liberación de la app desde Play (Internal Beta) en el emulador QA_LowRAM_Play34 | — | interna (correos) | 2026-11-27 |  | migrada |
| `mem-qa-review/app-release-apunta-a-nest-prod.md` | memoria de agente | APKs release de mobile-canvas llaman a api-nst.vivook.com (Nest prod); cambios de Nest solo en testing/backend no se ven en la app | — | interna | 2026-11-26 |  | migrada |
| `mem-qa-review/aria-accesos-5628-qa.md` | memoria de agente | Épica AGSVK-5628 «¿La dejas pasar?» (B1 5631, B2a 5633, B3 5634): orden, ramas, cómo se probó y estado al 30/11/2026 | 30-dominios, 40-epicas | interna (correos) | 2026-12-04 |  | migrada |
| `mem-qa-review/aviso-cobro-volumen-5872.md` | memoria de agente | AGSVK-5872 avisos de cobro PDF por volumen: 1 aviso por vivienda, Stampa 231515 solo lectura, la pantalla escribe la selección | 30-dominios | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/bug-backend-fuera-de-ticket-front.md` | memoria de agente | En QA de un ticket de front, un bug del backend que el front sí filtra no rechaza el ticket; va como bug aparte | — | interna | 2026-11-17 |  | migrada |
| `mem-qa-review/captura-pagos-4494-qa.md` | memoria de agente | Épica AGSVK-4494 captura de pagos terceros/anticipados (Nest/Angular) — endpoints, datos de Oaxaca, cómo aplicar/desaplicar y fecha de cierr | 30-dominios, 40-epicas | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/cfdi-sin-xml-no-reproducible.md` | memoria de agente | Un CFDI sin XML no se puede generar desde la app (ni facturando y cancelando); casos \"factura sin XML\" se validan por código | 30-dominios | interna | 2026-11-09 |  | migrada |
| `mem-qa-review/cfdi-test-sin-sandbox.md` | memoria de agente | test.vivook.com no tiene sandbox de timbrado CFDI; timbrar genera CFDI reales | 30-dominios | interna | 2026-10-27 |  | migrada |
| `mem-qa-review/comentarios-jira-con-tablas.md` | memoria de agente | Los comentarios de QA en Jira (plan y resultados) van con tablas, no listas | — | interna | 2026-11-23 |  | migrada |
| `mem-qa-review/comentarios-jira-sin-marca-claude.md` | memoria de agente | Publicar comentarios de QA en Jira desde Chrome (sesión de Esteban, REST) y no con el MCP, para que no salgan marcados como hechos por Claud | — | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/condo-oaxaca-city-test.md` | memoria de agente | Condominio de pruebas \"Oaxaca city test\" en test.vivook.com (CondoId 234363) y su límite de plan | — | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/condo-status-letras.md` | memoria de agente | Significado de condo.CondoStatus (S, P, X, C, D=Lost, PD/PT) y dónde se cambia | 30-dominios | interna | 2026-11-26 |  | migrada |
| `mem-qa-review/condos-prueba-admins-externos.md` | memoria de agente | Las Nuevas Vegas (229212) y Condo Barbosa (1138) tienen muchos admins con correos externos; correos 'a todos los admins' les llegan | — | interna | 2026-11-12 |  | migrada |
| `mem-qa-review/configuracion-visitas-sin-datos.md` | memoria de agente | visita_configuracion está vacía en los condos de prueba y nada la escribe; Node legacy de config de visitas sigue sin validar condo (AGSVK-5 | 30-dominios | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/configurar-reportes-5830.md` | memoria de agente | AGSVK-5830 configurar-reportes Nest ✅ 03/12/2026; la pantalla Angular llama a Node (api-vvk), que sigue sin validar CondoId | 30-dominios | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/control-egresos-nest-qa.md` | memoria de agente | Épica AGSVK-4458 Control de Egresos Nest — endpoints, reglas/códigos, cómo sacar JWT y correr tests; guía completa en QA REVIEW/conocimiento | 30-dominios, 40-epicas | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/correo-duplicado-permitido.md` | memoria de agente | En Vivook se puede crear más de un usuario con el mismo correo; un criterio de \"error de duplicado\" no aplica | 30-dominios | restringida (phone-mx) | 2026-11-04 |  | migrada |
| `mem-qa-review/correo-formato-mejorable-rechaza.md` | memoria de agente | Correo nuevo/cambiado por el ticket que se lee mal (párrafo denso, centrado) y se puede arreglar en código = ❌ por UI/UX, con prototipo | — | restringida (phone-mx) | 2026-12-04 |  | migrada |
| `mem-qa-review/correo-qa-alias-y-gmail.md` | memoria de agente | Correo de QA: alias +qa de ‹correo› y Gmail en Chrome (u/4); es admin de Las Nuevas Vegas 229212 | — | interna (correos) | 2026-12-01 |  | migrada |
| `mem-qa-review/correos-celular-tabla-sin-scroll.md` | memoria de agente | Rediseño de correos (aviso de cobro, AGSVK-5542/5737): en celular basta sin scroll horizontal y ajustado; los diseños de Charlie son solo ta | — | interna | 2026-11-28 |  | migrada |
| `mem-qa-review/crm-legacy-php-ftp-sin-pr.md` | memoria de agente | El CRM legacy (crm.vivook.com, PHP) se cambia por FTP directo; no hay PR y no es observación | — | interna | 2026-11-03 |  | migrada |
| `mem-qa-review/crm-sin-ambiente-test.md` | memoria de agente | El CRM (crm-nest / crm-angular) no tiene ambiente de test; main se despliega directo a crm3 (producción) | 40-epicas | interna | 2026-10-28 |  | migrada |
| `mem-qa-review/directorio-angular-ruta-y-7798.md` | memoria de agente | Ruta del directorio Angular en test (con /condominio) y condo 7798 de Vivook solo lectura; el admin QA no tiene acceso | 30-dominios | interna | 2026-11-25 |  | migrada |
| `mem-qa-review/error-solo-si-esta-en-produccion.md` | memoria de agente | Tipo de ticket: Error solo si el problema ya está en webapp.vivook.com (producción); si la pantalla solo existe en test, es Tarea | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/excel-csv-validar-formato.md` | memoria de agente | Todo CSV/Excel que se valide: abrirlo en Excel real en punto y coma decimal y revisar columnas, celdas cortadas, acentos, ceros, ida y vuelt | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/falta-test-automatizado-no-bloquea.md` | memoria de agente | Si un CA solo pide una prueba automatizada (e2e/jest) y el comportamiento sí funciona en vivo, que falte no rechaza el ticket; va como obser | — | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/firebase-analytics-app-logcat.md` | memoria de agente | QA de eventos Firebase Analytics en la app sin consola - setprop debug + logcat FA-SVC; trucos para forzar fallos de login (5791) | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/flujo-link-ticket-jira.md` | memoria de agente | Al recibir un link de ticket Jira - leer ticket+épica, armar plan de pruebas, publicarlo en Jira y ejecutarlo en automático | — | interna | 2026-11-30 |  | migrada |
| `mem-qa-review/flujo-test-antes-de-master.md` | memoria de agente | En Vivook los cambios se aprueban primero en test (ramas testing/*); el PR a master va después de QA | — | interna | 2026-10-26 |  | migrada |
| `mem-qa-review/ingenieria-requerimientos-vivook.md` | memoria de agente | Ingeniería de requerimientos de Vivook en el Notion privado de Esteban: completa el 12/11/2026 (23 módulos); IDs, convenciones y pendientes | — | interna | 2026-11-12 |  | migrada |
| `mem-qa-review/migracion-paridad-legacy.md` | memoria de agente | En migraciones (PHP/Node → Nest/Angular), lo que el legacy ya hacía igual no es falla: va como observación; antes de rechazar, reproducirlo  | — | interna | 2026-11-10 |  | migrada |
| `mem-qa-review/migraciones-replican-legacy.md` | memoria de agente | En migraciones PHP→Nest/Angular se replica el comportamiento legacy; solo cambian seguridad y bugs. Diferencias con legacy = observación o b | — | interna | 2026-11-10 |  | migrada |
| `mem-qa-review/mobile-canvas-rama-con-metro.md` | memoria de agente | Cómo probar una rama de mobile-canvas sin APK del dev - worktree en ruta corta, build debug x86_64, Metro, Nest a api-test, restaurar sesión | — | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/monato-epica-5283-qa.md` | memoria de agente | Épica AGSVK-5283 Monato (MON-*): cómo probar por API en api-test, token de servicio del CRM, datos en condo 1138, repos y PRs | 30-dominios, 40-epicas | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/monato-sin-acciones-destructivas.md` | memoria de agente | En QA de Monato no dar de baja, cancelar ni borrar nada; si algo es delicado, avisar a Esteban antes | — | interna | 2026-12-02 |  | migrada |
| `mem-qa-review/nexpass-epica-5657-qa.md` | memoria de agente | Épica AGSVK-5657 Nexpass (subsecciones, grupos de puertas, permisos): tickets NXP-1..8, PRs, endpoints, brechas ticket vs código | 30-dominios, 40-epicas | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/no-reanudar-automatico-tras-limite.md` | memoria de agente | Si se acaba el límite de uso, no programar reanudación automática; después de las 4am dejar todo en pausa donde quedó | — | interna | 2026-11-12 |  | migrada |
| `mem-qa-review/no-usar-daniel-maximiliano-ramirez.md` | memoria de agente | No hacer nada (pruebas, datos, consultas) donde esté involucrado Daniel Maximiliano Ramírez Elías | — | interna (correos) | 2026-11-12 |  | migrada |
| `mem-qa-review/node-sin-ambiente-test.md` | memoria de agente | vivook2020-node no tiene ambiente de test; test.vivook.com llama a api-vvk (Node producción). Mithril tampoco tiene test. | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/otp-whatsapp-verificacion-qa.md` | memoria de agente | Verificación por WhatsApp (OTP, épica 5531): prendida en prod desde 25/11/2026; cómo probarla, límites y QA hechos (5609, 5802, 5611, 5612) | 30-dominios, 40-epicas | restringida (phone-mx) | 2026-12-02 |  | migrada |
| `mem-qa-review/paginas-facelift-en-notion.md` | memoria de agente | Las \"páginas\" de revisión QA que pide el usuario (aunque diga \"página de jira\") viven en Notion bajo Vivook; Confluence no existe en viv | — | restringida (phone-mx) | 2026-11-04 |  | migrada |
| `mem-qa-review/pagos-masivos-4491-qa.md` | memoria de agente | Épica AGSVK-4491 pagos masivos (plantillas ingresosdif) — endpoints Nest, datos de Oaxaca y tips de QA | 30-dominios, 40-epicas | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/panel-de-control-5619.md` | memoria de agente | AGSVK-5619 panelDeControl - ✅ tras re-test de node #1986 en local (sin fusionar); cómo levantar node sin escribir y correr e2e de nest sin M | 30-dominios | restringida (phone-mx) | 2026-11-27 |  | migrada |
| `mem-qa-review/panel-staff-canal-whatsapp.md` | memoria de agente | Panel del staff del canal (asistente.vivook.com/staff) es producción con piloto; solo lectura salvo OK explícito, y solo en Chapultepec/Maqc | — | interna | 2026-12-02 |  | migrada |
| `mem-qa-review/pendiente-de-confirmar-no-es-acuerdo.md` | memoria de agente | Si el dev deja fuera algo de un CA como 'pendiente de confirmar' (sin acuerdo), es ❌ y se rechaza | — | interna | 2026-11-19 |  | migrada |
| `mem-qa-review/personal-tareas-5833.md` | memoria de agente | AGSVK-5833 ✅ (listados de personal de --tareas en Nest); quién consume get/employed/admins/onlyEmployed y que Node sigue abierto | 30-dominios | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/pestanas-comparten-sesion-test.md` | memoria de agente | Las pestañas de test.vivook.com comparten JWT en localStorage; cambiar de condo en una mezcla datos en las otras hasta recargar | — | interna | 2026-11-23 |  | migrada |
| `mem-qa-review/php-legacy-sin-ambiente-test.md` | memoria de agente | No hay PHP de test; las pantallas PHP se prueban en webapp.vivook.com con la misma base que test.vivook.com | — | interna | 2026-11-18 |  | migrada |
| `mem-qa-review/posthog-captura-en-navegador.md` | memoria de agente | Cómo ver eventos PostHog de vivook-angular sin acceso a PostHog (hook a Blob en el navegador) | — | interna | 2026-10-27 |  | migrada |
| `mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md` | memoria de agente | QA - lo que se pueda probar en el ambiente desplegado (api-test / prod) sin esperar más de 15 min por crons, se prueba ahí y no en local | — | interna | 2026-11-11 |  | migrada |
| `mem-qa-review/qa-avisos-solo-a-esteban.md` | memoria de agente | Notificaciones de QA (WhatsApp, push) solo a Esteban QA; las que lleguen a otras personas se dejan pendientes para las 6am | — | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/qa-local-node-nest-sin-escribir.md` | memoria de agente | Cómo probar node/nest/Angular/Mithril/app en local contra la base de producción sin mandar correos reales ni escribir datos (precargas de co | — | interna | 2026-11-30 |  | migrada |
| `mem-qa-review/qa-sin-correos-ni-notificaciones.md` | memoria de agente | En QA no mandar correos ni notificaciones; los casos que envían quedan pendientes | — | interna | 2026-11-13 |  | migrada |
| `mem-qa-review/recorridos-supervisor-qa.md` | memoria de agente | Cómo probar Recorridos del Supervisor (AGSVK-5854): crear en Oaxaca por Nest, app en emulator-5562, fallas conocidas | 30-dominios | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/replicar-bug-natural-no-forzado.md` | memoria de agente | Replicar un bug intermitente" = que ocurra solo, en condiciones reales; forzarlo (am kill) no cuenta como replicado | — | interna | 2026-11-09 |  | migrada |
| `mem-qa-review/residencial-toluca-condo-en-prueba.md` | memoria de agente | Residencial Toluca 226425 es el condo en prueba (P) vigente para QA; qué cuentas lo tienen y cómo probar cambio P↔S | — | interna | 2026-11-24 |  | migrada |
| `mem-qa-review/responsive-con-iframe-mismo-origen.md` | memoria de agente | QA responsive/zoom en test.vivook.com con Chrome maximizado - iframe del mismo origen con ancho fijo | — | interna | 2026-12-03 |  | migrada |
| `mem-qa-review/revision-humana-si-hay-front.md` | memoria de agente | Ticket que produce algo visible (pantalla, PDF, exportable, correo) requiere revisión humana aunque diga \"solo back\"; avisar al recibirlo | — | interna | 2026-11-30 |  | migrada |
| `mem-qa-review/rotacion-secretos-pendiente-no-rechaza.md` | memoria de agente | En tickets de secretos en el código, si el código ya los sacó y solo falta rotar en servidores/otros sistemas, es ✅ código + ⏸ rotación, no  | — | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/seo-northstar-qa-herramientas.md` | memoria de agente | Tickets SEO de la épica 5922 (Northstar): cómo probarlos sin Search Console y estado de SEO-1 | 40-epicas | interna | 2026-12-04 |  | migrada |
| `mem-qa-review/soporte-no-gracias-por-paciencia.md` | memoria de agente | En mensajes de soporte a clientes de Vivook nunca usar \"gracias por tu paciencia\" | — | interna | 2026-10-27 |  | migrada |
| `mem-qa-review/syscom-chapultepec-edge.md` | memoria de agente | Condo con Syscom en test = CHAPULTEPEC 11597 (probar en Edge); asignar vehículo escribe en GoCheck y no se revierte | 30-dominios | interna | 2026-11-12 |  | migrada |
| `mem-qa-review/ticket-sin-descripcion-menos-estricto.md` | memoria de agente | Si el ticket no trae descripción ni CA, aprobar por el objetivo evidente; casos rebuscados = observación, no ❌ | — | interna | 2026-12-01 |  | migrada |
| `mem-qa-review/tickets-nest-seguridad-5262.md` | memoria de agente | QA de tickets Nest (--tareas) por rol: tokens de residente/admin, tickets de prueba, mutaciones jest; 5262 ✅ 27/11/2026 | 30-dominios | interna (correos) | 2026-11-27 |  | migrada |
| `mem-qa-review/titulo-chat-qa-con-titulo-ticket.md` | memoria de agente | Al renombrar sesiones/chats de QA, usar el título (summary) del ticket de Jira, no solo el key | — | interna | 2026-11-03 |  | migrada |
| `mem-qa-review/tokens-nest-firmados-api-test.md` | memoria de agente | Esteban autoriza firmar tokens de nest para cualquier usuario de prueba en api-test (o reusar viejos); cómo sacar UserIds sin la base | — | interna | 2026-12-02 |  | migrada |
| `mem-qa-review/vivook-agents-local-evals.md` | memoria de agente | Cómo levantar Aria (vivook-agents, Mastra) en la PC para correr bancos de evals; trampas de Windows | 20-p, 30-dominios, 40-epicas | interna | 2026-11-27 |  | migrada |
| `mem-qa-review/vivook-landing-se-da-de-baja.md` | memoria de agente | www.vivook.com/landing se va a dar de baja; ignorarla en QA de formularios del sitio | — | interna | 2026-11-09 |  | migrada |
| `mem-vivook-qa/MEMORY.md` | memoria de agente |  | — | interna | 2026-10-22 | igual a mem-qa-review-claude/MEMORY.md | migrada |
| `mem-vivook-qa/qa-workspace-folder.md` | memoria de agente | Where QA work goes — Playwright code in the Vivook-QA repo (branch + PR), ticket reviews in QA REVIEW\\AGSVK-<n>; the QA REVIEW\\Claude fold | — | interna | 2026-10-22 | igual a mem-qa-review-claude/qa-workspace-folder.md | migrada |
| `mem-vivook-qa/vivook-work-context.md` | memoria de agente | Map of the user's Vivook work folders (vivook_work) — existing Vivook-QA Playwright framework, repos, per-ticket QA folders | — | interna (correos) | 2026-10-22 | igual a mem-qa-review-claude/vivook-work-context.md | migrada |
| `qa-review-pdf/Aria/Reporte QA ARIA (WhatsApp Residentes).pdf` | PDF de QA REVIEW |  | 40-epicas | interna | 2026-10-13 |  | migrada |
| `qa-review-pdf/Control de ingresos - Feedback detallado.pdf` | PDF de QA REVIEW |  | — | interna | 2026-10-05 |  | migrada |
| `qa-review-pdf/Tickets al admin Feedback.pdf` | PDF de QA REVIEW |  | — | interna | 2026-10-06 |  | migrada |
| `qa-review-pdf/poliza-cxp/poliza-nest.pdf` | PDF de QA REVIEW |  | — | interna | 2026-11-30 |  | migrada |
| `qa-review-text/AGSVK-3328_v3/comentario_parte2.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-3328_v3/comentario_parte2_v2.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-3328_v3/comentario_rechazo_v3.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-23 |  | migrada |
| `qa-review-text/AGSVK-3328_v3/comentario_refresh_token.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5080 PostHog onboarding trial/README.md` | nota / documento de QA | AGSVK-5080 · Instrumentar con PostHog el funnel de activación del trial (pantalla de bienvenida) | 40-epicas | interna | 2026-11-05 |  | migrada |
| `qa-review-text/AGSVK-5080 PostHog onboarding trial/comentario-QA-2026-10-26.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5080 PostHog onboarding trial/comentario-QA-2026-11-05.md` | nota / documento de QA |  | 40-epicas | interna | 2026-11-05 |  | migrada |
| `qa-review-text/AGSVK-5082 Bienvenida trial/comentario-QA-2026-11-05.md` | nota / documento de QA |  | 40-epicas | interna | 2026-11-05 |  | migrada |
| `qa-review-text/AGSVK-5082 Bienvenida trial/comentario-tecnico-QA-2026-11-13.md` | nota / documento de QA |  | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5184 CLI-1 Subscribe Date/README.md` | nota / documento de QA | AGSVK-5184 · CLI-1 · Subscribe Date: fecha del primer pago del cliente | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5184 CLI-1 Subscribe Date/comentario-QA-2026-10-21.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/README.md` | nota / documento de QA | AGSVK-5185 · CLI-2 · Customer Type: cliente nuevo, reactivado o existente | 40-epicas | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/comentario-QA-2026-10-21.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/comentario-QA-2026-10-26.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/comentario-QA-2026-10-27.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/plan-pruebas-r4-2026-10-26.md` | plan de pruebas | Plan de pruebas · AGSVK-5185 · 4.ª revisión (PR vivook2020-node#1965) | 40-epicas | interna (correos) | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/plan-pruebas-r5-2026-10-27.md` | plan de pruebas | Plan de pruebas · AGSVK-5185 · 5.ª revisión (punta a punta) | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5185 CLI-2 Customer Type/revision-2-2026-10-21.md` | nota / documento de QA | AGSVK-5185 · Segunda revisión QA (skill revisar-ticket v7) | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/README.md` | nota / documento de QA | AGSVK-5186 · CLI-3 · Evento subscribe al primer pago | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/comentario-QA-2026-10-21.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/comentario-QA-2026-10-27.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/evidencias/evidencia-aprobacion-2026-10-27.md` | evidencia (texto) |  | 40-epicas | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/evidencias/select-cron-primer-pago-2026-10-27.txt` | evidencia (texto) | CondoId, FechaPrimerPago | 40-epicas | interna | 2026-10-27 |  | excluida |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/evidencias/tests-vivook-suscritos-c82f7e87-2026-10-27.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-10-27 |  | excluida |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5186 CLI-3 Evento subscribe/plan-pruebas-2026-10-27.md` | plan de pruebas | Plan de pruebas · AGSVK-5186 · CLI-3 · Evento subscribe al primer pago | 40-epicas | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/README.md` | nota / documento de QA | AGSVK-5324 · DEM-12 · Campo "por dónde entró" en las oportunidades | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-26-v1-bd.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-26-v1.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-26.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-26 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-27-aprobado.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-27-e2e-corregido.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-27-e2e.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-27-unificado.md` | nota / documento de QA |  | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/comentario-QA-2026-10-27.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5324 DEM-12 Por donde entro/plan-pruebas-r2-2026-10-27.md` | plan de pruebas | Plan de pruebas · AGSVK-5324 · 2.ª revisión (punta a punta) | 40-epicas | interna (correos) | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5325 CLI-4 Recuperado/README.md` | nota / documento de QA | AGSVK-5325 · CLI-4 · Agregar 'Recuperado' a Customer Type, con opción manual | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5325 CLI-4 Recuperado/comentario-QA-2026-10-21.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5386 Historial de etapas/README.md` | nota / documento de QA | AGSVK-5386 · CRM · Historial de cambios de etapa en las oportunidades | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5386 Historial de etapas/comentario-QA-2026-10-28-plan.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5386 Historial de etapas/plan-pruebas-2026-10-28.md` | plan de pruebas | Plan de pruebas · AGSVK-5386 · Historial de cambios de etapa en las oportunidades | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5386 Historial de etapas/preguntas-carlos-2026-10-28.md` | nota / documento de QA |  | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5386 Historial de etapas/resultados-2026-10-28.md` | resultados de QA | Resultados · AGSVK-5386 · 28/10/2026 (15:38–15:45, crm3) | 40-epicas | interna | 2026-10-28 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5474 VTA-1 Motivos de perdida/comentario-jira.md` | nota / documento de QA |  | 40-epicas | interna | 2026-11-03 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5475 VTA-2 Etapas de venta/comentario-QA-2026-11-03.md` | nota / documento de QA |  | 40-epicas | interna | 2026-11-04 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5475 VTA-2 Etapas de venta/plan-pruebas-AGSVK-5475-20261103-1418.md` | plan de pruebas | Plan de pruebas · AGSVK-5475 · VTA-2 Nuevo camino de ventas: 12 etapas con historial | 40-epicas | interna | 2026-11-03 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5475 VTA-2 Etapas de venta/resultados-2026-11-03.md` | resultados de QA | Resultados · AGSVK-5475 · 03/11/2026 (14:37–14:39, CRM legacy en producción) | 40-epicas | interna | 2026-11-04 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5540 VTA-3 Cargos formularios/plan-pruebas-AGSVK-5540-20261109-1502.md` | plan de pruebas | Plan de pruebas · AGSVK-5540 · VTA-3 Lista única de cargos en demo y registro | 40-epicas | restringida (phone-mx) | 2026-11-09 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/AGSVK-5540 VTA-3 Cargos formularios/resultados-AGSVK-5540-20261109.md` | resultados de QA | Resultados parciales · AGSVK-5540 · 2026-11-09 | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/README.md` | nota / documento de QA | AGSVK-5154 · Marketing (Northstar) — atribución, lead, Pixel, demo | 40-epicas | interna | 2026-10-21 |  | migrada |
| `qa-review-text/AGSVK-5154 Marketing Northstar/_comun/datos-qa-a-excluir.md` | nota / documento de QA | Datos de prueba QA · test.vivook.com | 40-epicas | restringida (phone-mx) | 2026-12-02 |  | migrada |
| `qa-review-text/AGSVK-5234-comentario-tickets.md` | nota / documento de QA |  | — | interna | 2026-10-27 |  | migrada |
| `qa-review-text/AGSVK-5303/plan-pruebas-AGSVK-5303-20261106-0903.md` | plan de pruebas | Plan de pruebas · AGSVK-5303 · «Aplicar Descuento» abre la captura de descuento en Angular | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/AGSVK-5303/resultados-AGSVK-5303-20261106.md` | resultados de QA | Resultados QA · AGSVK-5303 (2026-11-06) | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/AGSVK-5306/plan-pruebas-AGSVK-5306-20261106-0904.md` | plan de pruebas | Plan de pruebas · AGSVK-5306 · «Capturar Pagos»: el pago individual se captura en Angular | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/AGSVK-5306/resultados-AGSVK-5306-20261106.md` | resultados de QA | Resultados QA · AGSVK-5306 · «Capturar Pagos»: el pago individual se captura en Angular | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/AGSVK-5447 Doble timbrado/plan-pruebas-AGSVK-5447-20261029-1633.md` | plan de pruebas | Plan de pruebas · AGSVK-5447 · No timbrar dos veces la misma factura (nest-api) | 40-epicas | interna | 2026-10-29 |  | migrada |
| `qa-review-text/AGSVK-5447 Doble timbrado/plan-pruebas-AGSVK-5447-20261029-1708.md` | plan de pruebas | Plan de pruebas · AGSVK-5447 · No timbrar dos veces la misma factura (nest-api) | 40-epicas | interna | 2026-10-29 |  | migrada |
| `qa-review-text/AGSVK-5447 Doble timbrado/resultados-AGSVK-5447-20261029-1757.md` | resultados de QA | Resultados QA · AGSVK-5447 · No timbrar dos veces la misma factura | 40-epicas | interna | 2026-10-30 |  | migrada |
| `qa-review-text/AGSVK-5565-salida-local.txt` | nota / documento de QA |  | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/Claude/auto-qa-integracion-contexto-vivook.md` | nota / documento de QA | Auto-QA: integrar el contexto de Vivook en la auditoría de Claude | docs | interna | 2026-10-29 |  | migrada |
| `qa-review-text/Ingenieria de requerimientos/brief-ingenieria-requerimientos.md` | nota / documento de QA | Brief: ingeniería de requerimientos de Vivook (para subagentes) | — | interna | 2026-11-12 |  | migrada |
| `qa-review-text/Ingenieria de requerimientos/php-tree.txt` | nota / documento de QA |  | — | interna | 2026-11-10 |  | migrada |
| `qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md` | nota / documento de QA | Preguntas abiertas para producto · Ingeniería de requerimientos de Vivook | — | interna | 2026-11-12 |  | migrada |
| `qa-review-text/K3-AGSVK-5638-borrador.md` | nota / documento de QA | QA · K3 (AGSVK-5638) · Escenario 5 con dos números | 40-epicas | interna | 2026-12-04 |  | migrada |
| `qa-review-text/borrador-ticket-permisos-edicion-masiva-excel.md` | nota / documento de QA | Borrador de ticket (sin publicar) | 40-epicas | interna | 2026-11-04 |  | migrada |
| `qa-review-text/conocimiento-control-egresos-nest.md` | nota / documento de QA | Control de Egresos · Nest — conocimiento para QA | 40-epicas | interna | 2026-11-28 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5459/booking-id.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/conv147.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/facility-id.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/hello-apitest.txt` | evidencia (texto) |  | 40-epicas | restringida (aws-key) | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/lote-id.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/posts.txt` | evidencia (texto) |  | 40-epicas | restringida (aws-key) | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5459/resultados-AGSVK-5459-20261130.md` | resultados de QA |  | 40-epicas | interna | 2026-11-30 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5459/tarea-id.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5492/no-csv.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-17 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5502/salida-arnes.txt` | evidencia (texto) |  | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5586/resultado-qa-AGSVK-5586.md` | resultados de QA |  | 40-epicas | interna (correos) | 2026-11-19 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5586/retest-736-AGSVK-5586.md` | evidencia (texto) |  | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5604/out-errores.txt` | evidencia (texto) |  | — | interna (correos) | 2026-11-17 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5604/out-principal.txt` | evidencia (texto) |  | — | interna (correos) | 2026-11-17 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5616/resultado-qa-20261118.md` | resultados de QA | Resultado QA · AGSVK-5616 · 2026-11-18 | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5631/04-config_nest-logcat.txt` | evidencia (texto) |  | — | interna | 2026-11-26 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5739/resultados-AGSVK-5739-20261124.md` | resultados de QA | AGSVK-5739 · PDF imprimible del Aviso de cobro (PR nest #755) — QA 24/11/2026 | — | restringida (clabe) | 2026-11-25 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5740/resultados-AGSVK-5740-20261124.md` | resultados de QA | AGSVK-5740 · PDF imprimible del Estado de cuenta (nest #770 v0.224.0, angular #1469 v16.78.x) — QA 24/11/2026 | — | interna | 2026-11-24 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5824/respuesta-node-local-v2.txt` | evidencia (texto) |  | — | interna | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5824/respuesta-node-local.txt` | evidencia (texto) |  | — | interna | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5824/resultado-simulacion-v2.txt` | resultados de QA |  | — | interna | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5824/resultado-simulacion.txt` | resultados de QA |  | — | interna | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5833/resultados.md` | resultados de QA | AGSVK-5833 — Resultados QA (borrador local) | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5843/retest-20261201b/salida-local.txt` | evidencia (texto) |  | — | restringida (clabe) | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5843/salida-local.txt` | evidencia (texto) |  | — | restringida (clabe, phone-mx) | 2026-11-30 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5844/README.md` | evidencia (texto) | Evidencia QA · AGSVK-5844 (MON-13c) · 27/11/2026 | — | interna (correos) | 2026-11-28 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5854/act-932882.txt` | evidencia (texto) |  | — | restringida (aws-key) | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/act-932882b.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/act-932883-antes.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/act-932883.txt` | evidencia (texto) |  | — | restringida (aws-key) | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/create.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/err.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/nest-932883.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5854/tours.txt` | evidencia (texto) |  | — | interna | 2026-12-03 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5856/salida5856.txt` | evidencia (texto) |  | — | restringida (clabe) | 2026-12-01 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/jest-alta-cobro.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-BASE-alta.txt` | evidencia (texto) |  | — | restringida (clabe) | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-BASE.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-PR-alta.txt` | evidencia (texto) |  | — | restringida (clabe) | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-PR.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-crm-MAIN.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5859/salida-crm-PR.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5860/jest5860.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5860/mig-corrida1.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5860/mig-corrida2.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5860/propuesta/observacion-jira.md` | evidencia (texto) | Observación QA · Mejora de UI para el texto de las alertas de Monato (no bloquea) | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/evidencia-AGSVK-5860/salida5860.txt` | evidencia (texto) |  | — | restringida (clabe) | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5861/barrido5861.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5861/jest-894.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5861/jest-testing.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/evidencia-AGSVK-5861/salida5861.txt` | evidencia (texto) |  | — | interna | 2026-12-04 |  | excluida |
| `qa-review-text/mejoras-auto-qa-AGSVK-5190.md` | nota / documento de QA | Mejoras para auto-qa · aprendidas de AGSVK-5190 | 50-est, docs | interna | 2026-10-31 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5044-20261106-1128.md` | plan de pruebas | Plan de pruebas · AGSVK-5044 · Permisos de `payment-methods` (formas de pago por vivienda) | 40-epicas | interna (correos) | 2026-11-06 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5044-20261110.md` | plan de pruebas | Plan de pruebas · AGSVK-5044 · Permisos de `payment-methods` (formas de pago por vivienda) | 40-epicas | interna (correos) | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5081-20261106-0959.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5081 · Avance del onboarding «X de 5» en Nest | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5190-20261031-1306.md` | plan de pruebas | Plan de pruebas · AGSVK-5190 · EVT-4 evento "cita agendada" (demo_scheduled) | 40-epicas | interna (correos) | 2026-10-31 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5293-20261109-1344.md` | plan de pruebas | Plan de pruebas · AGSVK-5293 · La app se reinicia al agregar la foto del visitante (Pase Temporal) | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5352-20261106-1257.md` | plan de pruebas | Plan de pruebas · AGSVK-5352 · Alta desde autorregistro (fillId) y utilidades del condominio 7798 | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5423-20261126-1835.md` | plan de pruebas |  | 40-epicas | interna | 2026-11-27 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5437-20261109-0839.md` | plan de pruebas | Plan de pruebas · AGSVK-5437 · Tickets: ajustes de CodeRabbit al PDF y a la subida de adjuntos | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5442-20261103-1537.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5442 · Vivienda apuntando a una sección borrada | 40-epicas | interna | 2026-11-03 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5443-20261029-1813.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5443 · Timbrar CFDI de otro condominio | 40-epicas | interna | 2026-10-30 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5443-20261029-1937.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5443 (segunda vuelta, desde cero) | 40-epicas | interna | 2026-10-30 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5444-20261105-1814.md` | plan de pruebas | Plan de pruebas · AGSVK-5444 · Autorregistro: proteger el enlace "Rechazar" | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5450-20261109-0858.md` | plan de pruebas | Plan de pruebas · AGSVK-5450 · Limpieza de TimbradoClient | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5451-20261030-1235.md` | plan de pruebas | Plan de pruebas · AGSVK-5451 · BD caída → 503 en vez de "sin datos" | 40-epicas | interna | 2026-10-30 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5459-20261130.md` | plan de pruebas |  | 40-epicas | interna | 2026-11-30 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5470-20261102-1603.md` | plan de pruebas | Plan de pruebas · AGSVK-5470 · Vivienda y usuarios de vivienda: BD caída → 503 | 40-epicas | interna (correos) | 2026-11-02 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5481-20261109-1122.md` | plan de pruebas | Plan de pruebas · AGSVK-5481 · Control de Egresos en Nest: listado, filtros, totales y catálogos | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5482-20261109-1426.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5482 · Control de Egresos Nest: alta y edición | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5483-20261109-2010.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5483 · Control de Egresos Nest: marcar, confirmar/desconfirmar y borrar | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5484-20261110.md` | plan de pruebas | Plan de pruebas · AGSVK-5484 · Control de Egresos · Nest: adjuntos (imágenes y archivos) en S3, genéricos para egresos y CxP | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5485-20261112.md` | plan de pruebas | Plan de pruebas · AGSVK-5485 · Control de Egresos · Nest: exportar listado a Excel con los mismos filtros | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5486-20261112.md` | plan de pruebas | Plan de pruebas · AGSVK-5486 · Control de Egresos · Nest: PDF de póliza de marcados y cheques individual/masivo (egresos y CxP) | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5486-retest-20261113.md` | plan de pruebas |  | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5488-5491-20261112.md` | plan de pruebas | Plan de pruebas · Control de Egresos · Angular (AGSVK-5488, 5489, 5490, 5491) | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5492-20261117.md` | plan de pruebas | Plan de pruebas técnico · AGSVK-5492 Importar egresos (Angular + Nest) | 40-epicas | interna | 2026-11-17 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5494-20261110-0911.md` | plan de pruebas | Plan de pruebas · AGSVK-5494 · Control de CxP · Nest: listado con filtros, saldo, vencimiento, totales consistentes y paginación | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5495-20261110.md` | plan de pruebas | Plan de pruebas · AGSVK-5495 · Control de CxP · Nest: alta, edición y borrado de CxP con proveedor al vuelo, recurrencia e historial | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5496-20261111.md` | plan de pruebas | Plan de pruebas · AGSVK-5496 · Control de CxP · Nest: aprobar/desaprobar individual y masivo (sobre el filtro) y marcado XP | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5497-20261111.md` | plan de pruebas | Plan de pruebas · AGSVK-5497 · Control de CxP · Nest: registrar pago total o parcial (genera egreso) y "Agregar y crear egreso" | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5499-20261119.md` | plan de pruebas | Plan de pruebas · AGSVK-5499 · Control de CxP · Nest: exportar listado a Excel | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5500-20261119.md` | plan de pruebas | Plan de pruebas · AGSVK-5500 · Control de CxP · Nest: póliza de marcados y cheques (individual y masivo) para CxP | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5501-20261124.md` | plan de pruebas | Plan de pruebas · AGSVK-5501 Importación masiva de CxP (Nest) | 40-epicas | interna | 2026-11-25 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5502-20261113.md` | plan de pruebas | Plan de pruebas · AGSVK-5502 · Cron de CxP recurrentes en Nest | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5503-20261126.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5503 (parte técnica) | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5516-20261123.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5516 · Importación CSV: vivienda apuntando a sección borrada | 40-epicas | interna | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5518-20261105-1817.md` | plan de pruebas | Plan de pruebas · AGSVK-5518 · Directorio: get/all y get/residents por rol del token | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5532-20261109-1039.md` | plan de pruebas | Plan de pruebas · AGSVK-5532 · Botón de chat flotante en /demo | 40-epicas | interna (correos) | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5538-20261109-1048.md` | plan de pruebas | Plan de pruebas · AGSVK-5538 · Links directos a "Prueba gratis" y "Agendar demo" en /demo | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5561-20261110.md` | plan de pruebas | Plan de pruebas · AGSVK-5561 · MON-6a · Enrutamiento por proveedor y una sola CLABE | 40-epicas | restringida (clabe) | 2026-11-10 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5563-20261111-1249.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5563 · MON-7 · Saldo de Monato y alertas | 40-epicas | interna (correos) | 2026-11-11 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5564-20261113.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5564 · MON-9 · Money In: registrar el pago del residente en su vivienda | 40-epicas | interna (correos) | 2026-11-13 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5566-20261119-1513.md` | plan de pruebas | Plan de pruebas · AGSVK-5566 · MON-11 · CRM y Angular: activar Monato en un condominio y ver sus CLABEs | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5569-20261109-1658.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5569 · MON-2 Cliente base de Fincore | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5571-20261111-1342.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5571 · MON-4 | 40-epicas | restringida (clabe) | 2026-11-11 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5584-20261112-1150.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5584 · Columna NFC/RFID vacía y fila de RFID cortada en Syscom | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5586-20261118-2047.md` | plan de pruebas | Plan de pruebas · AGSVK-5586 · Login: mensaje cuando usuario, vivienda o condominio no están activos | 40-epicas | interna (correos) | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5586-retest-20261120.md` | plan de pruebas |  | 40-epicas | interna | 2026-11-20 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5586-retest-20261126.md` | plan de pruebas |  | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5593-20261111-1933.md` | plan de pruebas | Plan de pruebas · AGSVK-5593 · Nuevo template de correos a Node | 40-epicas | interna (correos) | 2026-11-13 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5604-20261117.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5604 · MON-6c | — | interna (correos) | 2026-11-17 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5609-20261123.md` | plan de pruebas | Plan de pruebas · AGSVK-5609 · OTP-2 · Envío y validación del código por WhatsApp | — | restringida (phone-mx) | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5612-20261202.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5612 · OTP-5 · QA de punta a punta de la verificación por WhatsApp | — | interna | 2026-12-02 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5615-20261118-1105.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5615 · Identificador del movimiento en la Bitácora | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5616-20261118-1313.md` | plan de pruebas | Plan de pruebas · AGSVK-5616 · Cambiar depto: Borrar con error falso, borra igual y sin bitácora | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5623-20261113-1250.md` | plan de pruebas | Plan de pruebas · AGSVK-5623 · Leyendas de correos solo a residentes (Nest) | — | interna | 2026-11-13 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5655-20261126.md` | plan de pruebas |  | — | interna | 2026-11-26 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5674-20261118.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5674 · Control de Egresos · Nest: proveedores para autocomplete y formas de pago del país | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5688-20261119.md` | plan de pruebas | Plan de pruebas · AGSVK-5688 · MON-11b · Activar, suspender y dar de baja un condominio de Monato desde el CRM | — | interna | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5690-20261119-1727.md` | plan de pruebas | Plan de pruebas · AGSVK-5690 · Directorio de Residentes Angular: hallazgos de CodeRabbit (#1439) | — | interna | 2026-11-19 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5698-20261123.md` | plan de pruebas | Plan de pruebas · AGSVK-5698 · Pagos anticipados o sin identificar · Nest: alta, edición y borrado | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5702-20261201-1449.md` | plan de pruebas | Plan de pruebas · AGSVK-5702 · Importar pagos · Nest | — | interna | 2026-12-01 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5716-20261125.md` | plan de pruebas |  | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5718-20261120-1132.md` | plan de pruebas | Plan de pruebas QA (borrador automático) · AGSVK-5718 · Botón del CEP en traspasos entre cuentas | — | interna | 2026-11-20 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5722-20261123-1546.md` | plan de pruebas | Plan de pruebas · AGSVK-5722 · NXP-1 [Back] Subsección en las viviendas | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5723-20261123.md` | plan de pruebas | Plan de pruebas · AGSVK-5723 · NXP-2 [Front] Selector de subsección en Directorios y catálogo de subsecciones | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5724-20261123.md` | plan de pruebas | Plan de pruebas · AGSVK-5724 · NXP-3 [Back] Grupos de puertas y listado de puertas | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5727-20261127.md` | plan de pruebas | Plan de pruebas QA · AGSVK-5727 · NXP-6 [Back] Pases Hikvision según la vivienda del residente | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5766-20261120-1035.md` | plan de pruebas | Plan de pruebas · AGSVK-5766 · Cheques de marcados desmarca los egresos impresos | — | interna | 2026-11-20 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5793-20261124.md` | plan de pruebas | Plan de pruebas · AGSVK-5793 · La pantalla de primeros pasos solo debe aparecer a los sitios en prueba | — | interna | 2026-11-24 |  | migrada |
| `qa-review-text/plan-pruebas-AGSVK-5860-20261204-1226.md` | plan de pruebas | Plan de pruebas · AGSVK-5860 · Monato · Correos internos con plantilla propia y quitar la columna enviar_recibo_admins | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/qa-AGSVK-5341-ids.md` | nota / documento de QA | AGSVK-5341 · registros de prueba para borrar desde BD | — | interna (correos) | 2026-10-31 |  | migrada |
| `qa-review-text/resultado-QA-AGSVK-5081-20261106.md` | resultados de QA |  | 40-epicas | interna | 2026-11-06 |  | migrada |
| `qa-review-text/resultados-AGSVK-5044-20261110.md` | resultados de QA | Resultados QA · AGSVK-5044 · Permisos de `GET /api/--financiero/payment-methods/:AptId` | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5190-20261031.md` | resultados de QA | Resultados QA · AGSVK-5190 · EVT-4 `demo_scheduled` | 40-epicas | restringida (card) | 2026-10-31 |  | migrada |
| `qa-review-text/resultados-AGSVK-5352-20261106.md` | resultados de QA | Resultados QA · AGSVK-5352 | 40-epicas | interna (correos) | 2026-11-06 |  | migrada |
| `qa-review-text/resultados-AGSVK-5442-20261103.md` | resultados de QA | Resultados QA · AGSVK-5442 · 2026-11-03 | 40-epicas | interna | 2026-11-03 |  | migrada |
| `qa-review-text/resultados-AGSVK-5444-20261105.md` | resultados de QA | Resultados QA · AGSVK-5444 | 40-epicas | interna (correos) | 2026-11-06 |  | migrada |
| `qa-review-text/resultados-AGSVK-5450-20261109.md` | resultados de QA | Resultados QA · AGSVK-5450 | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/resultados-AGSVK-5451-20261030.md` | resultados de QA | Resultados QA · AGSVK-5451 · BD caída → 503 | 40-epicas | interna (correos) | 2026-10-31 |  | migrada |
| `qa-review-text/resultados-AGSVK-5470-20261104.md` | resultados de QA | Resultados · AGSVK-5470 · Vivienda y usuarios de vivienda: BD caída → 503 | 40-epicas | interna | 2026-11-05 |  | migrada |
| `qa-review-text/resultados-AGSVK-5482-20261109.md` | resultados de QA | Resultados QA · AGSVK-5482 | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5483-20261109.md` | resultados de QA | Resultados QA · AGSVK-5483 · Control de Egresos Nest: marcar, confirmar y borrar | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5484-20261110.md` | resultados de QA | Resultados QA · AGSVK-5484 · Control de Egresos · Nest: adjuntos (imágenes y archivos) en S3, genéricos para egresos y CxP | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5485-20261112.md` | resultados de QA | Resultados QA · AGSVK-5485 · Control de Egresos · Nest: exportar listado a Excel | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/resultados-AGSVK-5486-20261112.md` | resultados de QA | Resultados QA · AGSVK-5486 · PDF de póliza de marcados y cheques individual/masivo (egresos y CxP) | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/resultados-AGSVK-5486-retest-20261113.md` | resultados de QA | Resultados QA · AGSVK-5486 · Re-test | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/resultados-AGSVK-5488-5491-20261112.md` | resultados de QA | Resultados QA · Control de Egresos · Angular (AGSVK-5488, 5489, 5490, 5491) | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/resultados-AGSVK-5492-20261117.md` | resultados de QA | Resultados QA técnico · AGSVK-5492 Importar egresos (17/11/2026) | 40-epicas | interna | 2026-11-17 |  | migrada |
| `qa-review-text/resultados-AGSVK-5494-20261110.md` | resultados de QA | Resultados QA · AGSVK-5494 · Control de CxP · Nest: listado con filtros, saldo, vencimiento, totales consistentes y paginación | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5495-20261110.md` | resultados de QA | Resultados QA · AGSVK-5495 · Control de CxP · Nest: alta, edición y borrado de CxP con proveedor al vuelo, recurrencia e historial | 40-epicas | interna | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5496-20261111.md` | resultados de QA | Resultados QA · AGSVK-5496 · Control de CxP · Nest: aprobar/desaprobar individual y masivo (sobre el filtro) y marcado XP | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/resultados-AGSVK-5497-20261111.md` | resultados de QA | Resultados QA · AGSVK-5497 · Control de CxP · Nest: registrar pago total o parcial (genera egreso) y "Agregar y crear egreso" | 40-epicas | interna | 2026-11-12 |  | migrada |
| `qa-review-text/resultados-AGSVK-5499-20261119.md` | resultados de QA | Resultados QA · AGSVK-5499 · Control de CxP · Nest: Excel del listado | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/resultados-AGSVK-5500-20261119.md` | resultados de QA | Resultados QA · AGSVK-5500 · Control de CxP · Nest: póliza de marcados y cheques (individual y masivo) para CxP | 40-epicas | interna | 2026-11-19 |  | migrada |
| `qa-review-text/resultados-AGSVK-5501-20261124.md` | resultados de QA | Resultados QA · AGSVK-5501 Importación masiva de CxP (Nest) · 24/11/2026 | 40-epicas | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5501-20261126.md` | resultados de QA | Re-test QA · AGSVK-5501 Importación masiva de CxP (Nest) · 26/11/2026 | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5503-20261126.md` | resultados de QA | Resultados QA · AGSVK-5503 (parte técnica) — 26/11/2026 | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5516-20261123.md` | resultados de QA | Resultados QA · AGSVK-5516 · 2026-11-23 | 40-epicas | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5532-20261109-1039.md` | resultados de QA | Resultados QA · AGSVK-5532 · Botón de chat flotante en /demo | 40-epicas | interna (correos) | 2026-11-09 |  | migrada |
| `qa-review-text/resultados-AGSVK-5538-20261109-1048.md` | resultados de QA | Resultados QA · AGSVK-5538 · Links directos a "Prueba gratis" y "Agendar demo" en /demo | 40-epicas | interna (correos) | 2026-11-09 |  | migrada |
| `qa-review-text/resultados-AGSVK-5560-20261110.md` | resultados de QA | Resultados QA · AGSVK-5560 · MON-5 · Recibir los avisos de Monato en el proceso nest-monato | 40-epicas | interna | 2026-11-11 |  | migrada |
| `qa-review-text/resultados-AGSVK-5561-20261110.md` | resultados de QA | Resultados QA · AGSVK-5561 · MON-6a · Enrutamiento por proveedor y una sola CLABE | 40-epicas | restringida (clabe) | 2026-11-10 |  | migrada |
| `qa-review-text/resultados-AGSVK-5563-20261111.md` | resultados de QA | Resultados QA · AGSVK-5563 · MON-7 · Saldo de Monato y alertas | 40-epicas | interna | 2026-11-11 |  | migrada |
| `qa-review-text/resultados-AGSVK-5564-20261113.md` | resultados de QA |  | 40-epicas | interna | 2026-11-13 |  | migrada |
| `qa-review-text/resultados-AGSVK-5565-20261124.md` | resultados de QA | Resultados QA · AGSVK-5565 · MON-10b · Estados de la retransferencia y recuperación | 40-epicas | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5566-20261119.md` | resultados de QA |  | 40-epicas | restringida (clabe) | 2026-11-19 |  | migrada |
| `qa-review-text/resultados-AGSVK-5569-20261109.md` | resultados de QA | Resultados QA · AGSVK-5569 · MON-2 Cliente base de Fincore | 40-epicas | interna | 2026-11-09 |  | migrada |
| `qa-review-text/resultados-AGSVK-5571-20261111.md` | resultados de QA | Resultados QA · AGSVK-5571 · MON-4 · Cuenta destino del condominio | 40-epicas | restringida (clabe) | 2026-11-11 |  | migrada |
| `qa-review-text/resultados-AGSVK-5573-20261125.md` | resultados de QA | Resultados QA · AGSVK-5573 · MON-10 · Enviar la retransferencia al banco del condominio sin pagar dos veces | 40-epicas | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5586-retest-20261126.md` | resultados de QA |  | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5586-retest2-20261126.md` | resultados de QA |  | 40-epicas | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5604-20261117.md` | resultados de QA | Resultados QA · AGSVK-5604 · MON-6c — ✅ Aprobado con observaciones | — | interna (correos) | 2026-11-17 |  | migrada |
| `qa-review-text/resultados-AGSVK-5609-20261123.md` | resultados de QA | Resultados QA · AGSVK-5609 · OTP-2 · Envío y validación del código por WhatsApp | — | restringida (phone-mx) | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5611-20261124.md` | resultados de QA | Resultados QA · AGSVK-5611 · OTP-4 · Registro y conversiones solo después de verificar | — | restringida (card) | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5612-20261202.md` | resultados de QA | Resultados QA · AGSVK-5612 · OTP-5 · punta a punta (en curso) | — | restringida (phone-mx) | 2026-12-02 |  | migrada |
| `qa-review-text/resultados-AGSVK-5615-20261118.md` | resultados de QA |  | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/resultados-AGSVK-5619-20261127.md` | resultados de QA |  | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/resultados-AGSVK-5627-20261127.md` | resultados de QA | Resultados QA · AGSVK-5627 · 27/11/2026 | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/resultados-AGSVK-5631-20261125.md` | resultados de QA | Resultados QA · AGSVK-5631 · B1 Ajuste de accesos y pase en Nest | — | interna (correos) | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5631-20261126.md` | resultados de QA | QA AGSVK-5631 · 2.ª vuelta · 26/11/2026 · No pasa (revisión de código) | — | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5633-20261125.md` | resultados de QA | Resultados QA · AGSVK-5633 · B2a «Solicitar autorización» hace una sola llamada a Nest | — | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5655-20261126.md` | resultados de QA |  | — | interna | 2026-11-26 |  | migrada |
| `qa-review-text/resultados-AGSVK-5674-20261118.md` | resultados de QA |  | — | interna | 2026-11-18 |  | migrada |
| `qa-review-text/resultados-AGSVK-5681-20261124.md` | resultados de QA | Resultados QA · AGSVK-5681 · MON-8b · Cuenta "Monato" al ligar la BU | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5683-20261124.md` | resultados de QA | Resultados QA · AGSVK-5683 · MON-15 · Limitar los condominios que procesa cada ambiente | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5683-retest-20261125.md` | resultados de QA | Resultados QA AGSVK-5683 (MON-15) re-prueba · 25/11/2026 · ✅ con observaciones | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5688-20261119.md` | resultados de QA |  | — | interna | 2026-11-19 |  | migrada |
| `qa-review-text/resultados-AGSVK-5688-retest-20261120.md` | resultados de QA |  | — | interna | 2026-11-20 |  | migrada |
| `qa-review-text/resultados-AGSVK-5695-20261127.md` | resultados de QA | Resultados QA · AGSVK-5695 · 27/11/2026 | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/resultados-AGSVK-5695-20261130.md` | resultados de QA | Re-test QA · AGSVK-5695 · 30/11/2026 | — | interna | 2026-11-30 |  | migrada |
| `qa-review-text/resultados-AGSVK-5698-20261123.md` | resultados de QA | QA · AGSVK-5698 · Pagos anticipados o sin identificar · Nest | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5701-20261127.md` | resultados de QA | AGSVK-5701 · Pagos masivos Nest: generar y aplicar — Resultados QA (27/11/2026) | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/resultados-AGSVK-5702-20261201.md` | resultados de QA | Resultados QA · AGSVK-5702 · Importar pagos · Nest | — | interna | 2026-12-01 |  | migrada |
| `qa-review-text/resultados-AGSVK-5716-20261125.md` | resultados de QA | Resultados QA · AGSVK-5716 · CEP del envío de Monato al banco del condominio | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5718-20261120.md` | resultados de QA | Resultados QA · AGSVK-5718 · Botón del CEP en traspasos entre cuentas | — | interna | 2026-11-20 |  | migrada |
| `qa-review-text/resultados-AGSVK-5719-20261123.md` | resultados de QA | QA · AGSVK-5719 · Monato · Unificar cómo se leen las CLABEs de Monato | — | restringida (clabe) | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5722-20261123.md` | resultados de QA | Resultados QA · AGSVK-5722 · NXP-1 [Back] Subsección en las viviendas | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5723-20261123.md` | resultados de QA | Resultados QA · AGSVK-5723 · NXP-2 [Front] Selector de subsección en Directorios y catálogo | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5724-20261123.md` | resultados de QA | Resultados QA · AGSVK-5724 · NXP-3 [Back] Grupos de puertas y listado de puertas | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5725-20261123.md` | resultados de QA | Resultados QA · AGSVK-5725 · NXP-4 [Back] Permisos de los grupos por sección y subsección | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5726-20261123.md` | resultados de QA | Resultados QA · AGSVK-5726 · NXP-5 [Front] Configuración de Puertas, Grupos y Permisos | — | interna | 2026-11-23 |  | migrada |
| `qa-review-text/resultados-AGSVK-5727-20261127.md` | resultados de QA | Resultados QA · AGSVK-5727 · NXP-6 [Back] Pases Hikvision según la vivienda del residente | — | interna | 2026-11-27 |  | migrada |
| `qa-review-text/resultados-AGSVK-5771-20261124.md` | resultados de QA | Resultados QA · AGSVK-5771 — Control de Egresos · Nest: tope del Excel a 10,000 | — | interna | 2026-11-25 |  | migrada |
| `qa-review-text/resultados-AGSVK-5793-20261124.md` | resultados de QA | Resultados QA · AGSVK-5793 · La pantalla de primeros pasos solo debe aparecer a los sitios en prueba | — | interna | 2026-11-24 |  | migrada |
| `qa-review-text/resultados-AGSVK-5794-20261124.md` | resultados de QA | Resultados QA · AGSVK-5794 · Monato · Que la activación del condominio use la regla única de CLABE visible | — | interna | 2026-11-24 |  | migrada |
| `qa-review-text/resultados-AGSVK-5802-20261124.md` | resultados de QA |  | — | restringida (phone-mx) | 2026-11-24 |  | migrada |
| `qa-review-text/resultados-AGSVK-5839-20261130.md` | resultados de QA |  | — | interna | 2026-11-30 |  | migrada |
| `qa-review-text/resultados-AGSVK-5843-20261130.md` | resultados de QA | Resultados QA · AGSVK-5843 (MON-9b) · Confirmar con Monato cada depósito antes de registrarlo | — | interna | 2026-11-30 |  | migrada |
| `qa-review-text/resultados-AGSVK-5843-retest-20261201.md` | resultados de QA | Re-prueba QA · AGSVK-5843 (MON-9b) · corrección de O3 y O1 (#847) | — | interna | 2026-12-01 |  | migrada |
| `qa-review-text/resultados-AGSVK-5843-retest2-20261201.md` | resultados de QA | Re-prueba 2 QA · AGSVK-5843 (MON-9b) · corrección de O4 y O5 (#859) | — | interna | 2026-12-01 |  | migrada |
| `qa-review-text/resultados-AGSVK-5844-20261127.md` | resultados de QA | Resultados QA · AGSVK-5844 (MON-13c) · Alerta antes de que venza el certificado HTTPS | — | interna | 2026-11-28 |  | migrada |
| `qa-review-text/resultados-AGSVK-5856-20261201.md` | resultados de QA | Resultados QA · AGSVK-5856 · Registrar y devolver los depósitos SPEI que llegan sin `sub_category` | — | interna | 2026-12-01 |  | migrada |
| `qa-review-text/resultados-AGSVK-5857-20261201.md` | resultados de QA |  | — | restringida (clabe) | 2026-12-02 |  | migrada |
| `qa-review-text/resultados-AGSVK-5859-20261204.md` | resultados de QA |  | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/resultados-AGSVK-5860-20261204.md` | resultados de QA |  | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/resultados-AGSVK-5861-20261204.md` | resultados de QA | Resultados QA · AGSVK-5861 · La descripción de la retransferencia incluye la sección | — | interna | 2026-12-04 |  | migrada |
| `qa-review-text/resultados-AGSVK-5872-20261203.md` | resultados de QA | AGSVK-5872 — Volumen de avisos de cobro PDF (03/12/2026) | — | interna | 2026-12-03 |  | migrada |
| `qa-review-text/resultados-rama-5586-login-2-20261203.md` | resultados de QA |  | 40-epicas | interna | 2026-12-03 |  | migrada |
| `qa-review-text/tecnico-AGSVK-5489-vs-legacy-20261112.md` | nota / documento de QA | AGSVK-5489 · Formulario de egreso · Revisión técnica vs legacy PHP | 40-epicas | interna | 2026-11-13 |  | migrada |
| `repo-auto-qa-docs/.claude/agents/qa-auditor.md` | doc de repo (Auto-QA) | Produces validated, evidence-based QA audit data. | — | interna | 2026-10-29 |  | excluida |
| `repo-auto-qa-docs/README.md` | doc de repo (Auto-QA) | Auto-QA | 40-epicas, docs | interna | 2026-12-03 |  | migrada |
| `repo-auto-qa-docs/docs/environment-configuration.md` | doc de repo (Auto-QA) | Environment Configuration | docs | interna | 2026-12-03 |  | migrada |
| `repo-auto-qa-docs/docs/jira-webhooks.md` | doc de repo (Auto-QA) | Jira Webhooks | — | interna | 2026-12-03 |  | excluida |
| `repo-auto-qa-docs/docs/project-context.md` | doc de repo (Auto-QA) | Auto-QA: Context and Architecture | docs | interna | 2026-12-03 |  | migrada |
| `repo-auto-qa-docs/docs/pull-request-detection.md` | doc de repo (Auto-QA) | Pull Request Detection from Jira | — | interna | 2026-10-28 |  | excluida |
| `repo-auto-qa-docs/docs/structured-audit-contract.md` | doc de repo (Auto-QA) | Structured Audit Contract | docs | interna | 2026-10-29 |  | migrada |
| `repo-auto-qa-docs/docs/use-comand.md` | doc de repo (Auto-QA) | Auto-QA: Commands | — | interna | 2026-12-03 |  | excluida |
| `repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/SKILL.md` | doc de repo (Vivook-QA) | >- | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/reference.md` | doc de repo (Vivook-QA) | Recetas de `gh` y curl (sin clonar) | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/SKILL.md` | doc de repo (Vivook-QA) | >- | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion/reference.md` | doc de repo (Vivook-QA) | Recetas de `gh` y curl (sin clonar) | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/.claude/skills/guias-usuario/SKILL.md` | doc de repo (Vivook-QA) | >- | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/CLAUDE.md` | doc de repo (Vivook-QA) | Vivook QA — guía del framework de pruebas | 10-platafo | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/COMMANDS.md` | doc de repo (Vivook-QA) | Comandos de prueba — Vivook QA | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/KRONOS.md` | doc de repo (Vivook-QA) | Protocolo KRONOS — QA Scout Autónomo | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/ONBOARDING.md` | doc de repo (Vivook-QA) | Onboarding | — | interna (correos) | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/PLAYBOOK.md` | doc de repo (Vivook-QA) | PLAYBOOK — Vivook QA Platform | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/README.md` | doc de repo (Vivook-QA) | Vivook QA — Framework de Automatización con Playwright | 40-epicas, docs | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/ci/INTEGRACION-EQUIPO-DEV.md` | doc de repo (Vivook-QA) | Integración del QA automático en el repo del equipo de desarrollo | — | interna (correos) | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/ci/qa-pr.yml` | doc de repo (Vivook-QA) | ───────────────────────────────────────────────────────────────────────────── | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/hallazgos-abiertos.md` | doc de repo (Vivook-QA) | Hallazgos abiertos | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/plataforma.md` | doc de repo (Vivook-QA) | Mapa de la plataforma Vivook | — | restringida (password-assign) | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/por-que-existe.md` | doc de repo (Vivook-QA) | Por qué existe este repositorio | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/practicas-de-trabajo.md` | doc de repo (Vivook-QA) | Prácticas de trabajo | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/protocolos.md` | doc de repo (Vivook-QA) | Protocolos | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/vivook-comunicacion.md` | doc de repo (Vivook-QA) | Vivook — Comunicación (Nuevo Post) | — | restringida (password-assign) | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/vivook-endpoints.md` | doc de repo (Vivook-QA) | Vivook — Endpoints por flujo | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/vivook-login.md` | doc de repo (Vivook-QA) | Vivook — Login (Sign In) | — | interna | 2026-10-22 |  | migrada |
| `repo-vivook-qa-docs/docs/vivook-tickets.md` | doc de repo (Vivook-QA) | Vivook — Tickets | — | interna | 2026-10-22 |  | migrada |
| `skill-plan-de-pruebas-vivook/SKILL.md` | skill | >- | 40-epicas, skills | interna | 2026-12-01 |  | migrada |
| `skill-plan-de-pruebas-vivook/ejemplos/plan-AGSVK-5360.md` | skill | Plan de pruebas · AGSVK-5360 · Refresh de Notificaciones y aviso al autorizar acceso | — | interna | 2026-10-29 |  | migrada |
| `skill-plan-de-pruebas-vivook/referencia/cuentas-qa.md` | skill | Cuentas, condos y dispositivos de QA | — | interna (correos) | 2026-11-10 |  | migrada |
| `skill-plan-de-pruebas-vivook/referencia/dominio.md` | skill | Dominio Vivook: módulos y flujos | 40-epicas | interna | 2026-12-01 |  | migrada |
| `skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md` | skill | Plantilla del plan | — | interna | 2026-11-30 |  | migrada |
| `skill-plan-de-pruebas-vivook/referencia/plataforma.md` | skill | Plataforma Vivook: superficies, backends, repos y ambientes | — | interna | 2026-11-10 |  | migrada |
| `skill-plan-de-pruebas-vivook/referencia/reglas-qa.md` | skill | Reglas de QA en Vivook | — | interna | 2026-12-01 |  | migrada |
| `skill-qa-epica-atribucion-marketing/SKILL.md` | skill | Revisión QA de tickets de la épica AGSVK-5154 (atribución, Pixel, GA4, Agenda una demo, Customer Type/Subscribe Date) y otros de tracking/ma | 40-epicas, skills | restringida (card) | 2026-10-22 |  | migrada |
| `skill-revisar-ticket/SKILL.md` | skill | >- | 40-epicas, skills | interna | 2026-11-30 |  | migrada |
| `skill-revisar-ticket/referencia/estado-por-ticket.md` | skill | Estado por ticket · épica AGSVK-5154 (delta sobre skill v7.1 + simulación v3) | 40-epicas | interna (correos) | 2026-10-23 |  | migrada |
| `skill-test-plan/README.md` | skill | `/test-plan` — Guía rápida | 40-epicas, docs | interna | 2026-07-15 |  | migrada |
| `skill-test-plan/SKILL.md` | skill | Genera un checklist MANUAL de pruebas que el desarrollador debe ejecutar antes de abrir su PR, a partir del git diff del branch, la historia | 40-epicas, skills | interna | 2026-07-15 |  | migrada |
| `skill-test-plan/template.md` | skill | Plantilla de salida — `test-plan-<YYYYMMDD-HHMM>.md` | — | interna | 2026-07-15 |  | migrada |
