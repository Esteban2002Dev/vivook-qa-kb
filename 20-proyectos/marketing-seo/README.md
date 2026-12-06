---
id: proj-marketing-seo
title: Sitio público, formularios de prospectos, tracking y SEO (vivook-web)
category: project
projects: [marketing-seo, web-angular, crm, backend-node]
tags: [vivook-web, seo, tracking, ga4, pixel, google-ads, otp, formularios, demo]
repositories: [vivook-web]
keywords: [seo, sitio, landing, pixel, ga4, utm, demo, atribucion]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: superficie www.vivook.com y repo vivook-web
  - type: skill
    reference: skill-qa-epica-atribucion-marketing/SKILL.md
  - type: skill
    reference: skill-revisar-ticket/SKILL.md
    note: vivook-web sin preview; interceptar terceros; reCAPTCHA; datos de prueba
  - type: skill
    reference: skill-revisar-ticket/referencia/estado-por-ticket.md
    note: archivos y banderas del sitio (agendar-demo.js, calendario-demo.js, ?calendario=propio)
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
  - type: memory
    reference: mem-qa-review/vivook-landing-se-da-de-baja.md
  - type: memory
    reference: mem-qa-review/posthog-captura-en-navegador.md
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [epic-agsvk-5154-marketing-northstar, proj-crm, proj-web-angular]
---

# Sitio público, formularios de prospectos, tracking y SEO

## Qué es

Todo lo que ve un prospecto antes de ser cliente: el sitio `www.vivook.com`, sus formularios (demo, prueba gratis), el registro de cuenta en la webapp, el tracking (GA4, Pixel de Meta, Google Ads, cookie de atribución) y el SEO técnico. Los leads terminan como oportunidades en el [CRM](../crm/README.md).

| Dato | Valor |
|---|---|
| Repo del sitio | `AGS-Vivook/vivook-web` (HTML + JS: `script.js`, `agendar-demo.js`, `landing-movil.js`, `calendario-demo.js`) |
| Registro de cuenta | webapp Angular `webapp.vivook.com/2025/sessions/signup` (al que manda "Comenzar gratis" del home) → [web-angular](../web-angular/README.md) |
| Creación de leads | Node `register-lead` / `createLead` ([backend-node](../backend-node/README.md)) y oportunidades en crm3 |
| Formularios de terceros | Web3Forms (aviso a Ventas) |
| Preview | **No hay**: todo lo de `www.vivook.com` cae en producción. |

‹documented · plataforma.md, skill-revisar-ticket/SKILL.md›

Reglas de negocio de prospectos y registro: [30-dominios/prospectos-registro](../../30-dominios/prospectos-registro/README.md).

Épicas: [AGSVK-5154 Marketing Northstar](../../40-epicas/agsvk-5154-marketing-northstar.md) (atribución, lead, Pixel, demo, eventos, cliente); AGSVK-5922 "Marketing - Northstar" (SEO) y AGSVK-5531 (verificación por WhatsApp) los documenta la parte de dominios en [40-epicas](../../40-epicas/).

## Formularios vigentes

| Formulario | Dónde | Nota |
|---|---|---|
| Agendar demo | Ventana en todas las páginas + tarjeta de `/demo` | Asistente por pasos; crea oportunidad tipo DM. |
| Prueba gratis | `/demo` | — |
| Registro webapp | `/2025/sessions/signup` | Angular. |
| `/landing` | — | **Se da de baja** (decisión 09/11/2026, AGSVK-5540): página de campaña fuera del sitemap, su formulario Web3Forms está incompleto. No probarla ni reportar fallas ahí; ponerla en Fuera de alcance. `/landing` y las landings de Ads redirigen o mandan a `/demo`. |

‹historical · vivook-landing-se-da-de-baja.md, otp-whatsapp-verificacion-qa.md›

## Verificación del teléfono por WhatsApp (OTP)

‹historical · otp-whatsapp-verificacion-qa.md · épica AGSVK-5531, 02/12/2026›

- **Prendida en producción desde el 25/11/2026**: `VERIFICACION_TELEFONO_MODO='api'` en `script.js` de vivook-web; en Angular `verificacionTelefonoModo:"api"`. Ya no hay copia de QA (la página demo-otp se borró): **toda QA crea leads/cuentas reales** → registrarlos en el inventario de datos de QA a excluir de la épica 5154.
- Límite: **10 `enviar` por hora por IP, y cuentan también los rechazados** (429/403); el emulador y la PC comparten IP. Bloqueo por 5 intentos = 30 min al número.
- Un teléfono que ya existe da `isNewPerson:false` → sin `lead` ni conversión de prueba (regla CLI-2).
- Números de prueba: ‹dato restringido: ver restricted/proyectos-datos.md› (solo hay un número con WhatsApp disponible para QA).
- reCAPTCHA rechaza contextos Playwright nuevos (403 "No pudimos confirmar que eres una persona"). Para celular, usar el Chrome real del emulador por CDP ([mobile/emulador-y-builds.md](../mobile/emulador-y-builds.md#chrome-del-emulador-formularios-web-en-celular)).

## Tracking

- Cookie `vvk_attr` (dominio `.vivook.com`, ~90 días) con UTMs, gclid/fbclid y referrer; `clas_origen` (pagado, email, referido_ia, organico, referido, directo). Reglas en la [épica 5154](../../40-epicas/agsvk-5154-marketing-northstar.md).
- GA4: `google-analytics.com/g/collect` (`en=`, `ep.*`/`epn.*`); `dataLayer` en consola. Pixel: `facebook.com/tr` (`ev=Lead`). Google Ads: `pagead/conversion`, `ccm/conversion`, `/ccm/form-data`, `/pagead/form-data` (mandan `em` desde el paso 1 de la demo), `googleads.g.doubleclick.net`.
- PostHog (producto, en la webapp): sin acceso a la herramienta; se lee en el navegador ([web-angular/herramientas-en-navegador.md](../web-angular/herramientas-en-navegador.md)). La medición de producto con PostHog está fuera del alcance de la épica 5154.
- Al probar, **interceptar** GA4 (responder 204; si se aborta, gtag reintenta por google.com y parece doble), PostHog, Pixel y Ads; si no, cada registro de prueba es una conversión real que no se borra. PostHog y Pixel solo en headed. Forzar el envío de GA4 antes de cerrar (`visibilitychange` a `hidden` y esperar ~6 s). ‹documented · skill-revisar-ticket/SKILL.md›
- Eventos de servidor (Measurement Protocol, p. ej. `subscribe`) no se ven en el navegador.

Banderas del sitio conocidas (al 22/10/2026): `?calendario=propio` activa el calendario propio de la demo y persiste en `sessionStorage` (`vvk_calendario`); `?calendario=google` lo apaga; con la bandera en producción el paso 1 escribe de verdad. Réplica pública del calendario: `www.vivook.com/prototipos/demo-calendario-propio` (noindex). Detalle en la épica.

## SEO

‹historical · seo-northstar-qa-herramientas.md · 04/12/2026›

- Tickets SEO-1..8 (AGSVK-5931..5938) de la épica AGSVK-5922, del documento de Northstar "SEO Technical Requirements" (01/12/2026).
- **El `.htaccess` de la raíz de www y de la webapp no se despliega desde el repo**: es el pendiente que se repite (reglas 301).
- Decisión del 04/12/2026: la webapp principal es Angular `/2025`; lo legacy que redirige a `/2025` cuenta como noindex.
- Herramientas sin Search Console: Prueba de resultados enriquecidos de Google (`search.google.com/test/rich-results?url=...&user_agent=1`, sin iniciar sesión) → "¿Se permite la indexación? Sí/No" y "Ver respuesta HTTP" con cabeceras como las ve Googlebot; curl con user-agent de Googlebot; httpstatus.io para redirecciones; Screaming Frog para rastreo desde la Home; PageSpeed/Lighthouse para velocidad (Lighthouse local antes/después con worktrees del commit base y del merge). El CA de Search Console lo ve Northstar y no bloquea.

## Cómo se prueba

- Navegador/Playwright con terceros interceptados: [playwright-web](../../50-estrategias-prueba/playwright-web/README.md).
- Revisión de PR de vivook-web: [code-review](../../50-estrategias-prueba/code-review/README.md).
- Pasos manuales y revisión visual humana (landings, formularios): [manual](../../50-estrategias-prueba/manual/README.md).
- Método completo de la épica 5154 y reglas de datos de prueba: [épica 5154](../../40-epicas/agsvk-5154-marketing-northstar.md).

## Dependencias

[crm](../crm/README.md) (oportunidades), [backend-node](../backend-node/README.md) (`register-lead`), [web-angular](../web-angular/README.md) (signup), Web3Forms, GA4, Meta, Google Ads, reCAPTCHA, Google Workspace/Calendar (demo), Meta/WhatsApp (OTP).

## Riesgos y trampas conocidas

- Sin preview ni test: todo envío de formulario crea datos reales (leads, avisos a Ventas, conversiones).
- El dominio del correo de prueba puede cambiar la clasificación (regla de dominio: todo `@vivook.com` = Existente); el camino "Nuevo" puede requerir un dominio acordado con el dev.
- reCAPTCHA activo en producción: los registros pueden quedar bloqueados para Playwright; pasar el caso a manual antes de repetir corridas que escriben.
- `.htaccess` fuera del repo: un PR mergeado no garantiza la regla en el servidor.
