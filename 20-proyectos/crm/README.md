---
id: proj-crm
title: CRM interno (crm3 - crm-nest/crm-angular - y CRM legacy PHP)
category: project
projects: [crm]
tags: [crm, crm3, produccion, sin-ambiente-test, ftp, legacy]
repositories: [crm-nest, crm-angular]
keywords: [crm, crm3, oportunidad, ventas]
sources:
  - type: memory
    reference: mem-qa-review/crm-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/crm-legacy-php-ftp-sin-pr.md
  - type: memory
    reference: mem-qa-review/monato-epica-5283-qa.md
    note: CRM local (CORS, cookie access_token, CSRF), token de servicio hacia Nest, sin package-lock
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
    note: crm3 Leads > Oportunidades
  - type: skill
    reference: skill-revisar-ticket/SKILL.md
    note: API de crm3 desde la pestaña con sesión; pantalla de producción; main = producción
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: memory
    reference: mem-qa-review/tickets-nest-seguridad-5262.md
    note: condominio a X en el CRM para probar suspendido
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-monato, proj-marketing-seo, proj-backend-nest]
---

# CRM interno

Lo usa el equipo de Vivook (ventas, soporte). Hay dos sistemas:

| Sistema | URL | Repo | Stack | Cómo se despliega |
|---|---|---|---|---|
| CRM nuevo (crm3) | crm3 (API en `api.crm3.vivook.com`) | `AGS-Vivook/crm-nest` + `AGS-Vivook/crm-angular` | Nest (Prisma) + Angular | Merge a `main` = desplegado en producción |
| CRM legacy | `crm.vivook.com` (p. ej. `/Sales/ViewCondo_maint.php`) | **Ninguno** | PHP | FTP directo al servidor |

‹historical · crm-sin-ambiente-test.md (28/10/2026), crm-legacy-php-ftp-sin-pr.md (03/11/2026)›

## Ambiente: no hay test

- **crm3 no tiene ambiente de test**: los PR de crm-nest y crm-angular se mergean a `main` y quedan en producción (confirmado 28/10/2026, AGSVK-5386). Que un PR del CRM ya esté en `main` antes de QA **no es observación**.
- **CRM legacy PHP**: los cambios se suben por FTP; no hay repo, PR ni rama (confirmado 03/11/2026, AGSVK-5474/5475). Buscar el PR es perder el tiempo, y "sin PR ni control de versiones" no es hallazgo. La revisión es funcional (UI) y por BD; al dev solo se le pregunta qué archivos tocó, para la regresión.

## Rutas y pantallas relevantes conocidas

- crm3 › Leads › Oportunidades: lista de oportunidades (la columna Ejecutivo salía vacía para todas, 02/12/2026). Filtro Tipo es una lista Todos / Vivook Web / Demo / Pagado; hay columna "Tipo de cliente"; el lápiz abre "Modificar oportunidad" con Estatus y Tipo de cliente. ‹documented · skill-revisar-ticket/SKILL.md›
- API de lectura usada en QA: `/opportunities?Tipo=DM`, `/opportunities/condos?registroFrom=` (más en [épica 5154](../../40-epicas/agsvk-5154-marketing-northstar.md)). Rutas en `crm-nest`, `src/**/*.controller.ts`.
- Rutas de Monato en crm-nest (sin GET): ver [monato](../monato/README.md).
- Tabla relevante para marketing: `admin_vivook_crm.opportunity`.

## Cómo levantarlo local

‹historical · monato-epica-5283-qa.md · AGSVK-5566 (19/11), 5688 (19–20/11), 5857 (01/12), 5859 (04/12/2026)›

- crm-angular solo funciona en puertos permitidos por CORS (4200 o 56693). Con un stub propio (`qa/crm-stub.js` en 3005 que reenvía a Nest local) se usó el 4300.
- Sesión: token propio firmado con el `JWT_SECRET` local en la cookie `access_token` (un `set-cookie.js` en 4299 la pone y redirige a 4200, sin mostrar el token).
- `DATABASE_URL_ABITS` debe apuntar a una base existente.
- Los PUT piden CSRF: `GET /auth/csrf-token` con la cookie y luego cabecera `x-csrf-token`.
- `crm-nest` no tiene package-lock: para probar un servicio sin instalarlo, se transpiló con TS y se usó un Prisma falso que ejecuta `sqltag` de `@prisma/client` 6 contra MariaDB (AGSVK-5859).
- Sin `.env` del CRM, crm-angular se levantó contra el stub.

## Cómo se prueba

- **En crm3 (producción) solo sobre oportunidades de QA** registradas en el inventario de datos de QA a excluir; nada destructivo (borrar oportunidades se valida por BD/código). Ver [60-datos-qa/entornos-autorizados.md](../../60-datos-qa/entornos-autorizados.md) y [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).
- El login lo hace la persona en su navegador; con sesión, la API se lee desde la pestaña: `fetch('https://api.crm3.vivook.com/<ruta>', {credentials:'include'})`. Barridos de más de 50 llamadas en segundo plano dentro de la página (una llamada larga congela la herramienta a los 45 s). Playwright no tiene sesión del CRM.
- Pasos manuales: sacarlos de la pantalla de producción, no del repo clonado.
- Estrategias: [api](../../50-estrategias-prueba/api/README.md), [code-review](../../50-estrategias-prueba/code-review/README.md), [manual](../../50-estrategias-prueba/manual/README.md).

## Dependencias

- [backend-nest](../backend-nest/README.md): crm-nest llama a las rutas `admin/monato` de vivook-nest-api con un token de servicio ([monato](../monato/README.md)). Los campos extra de errores de Nest no llegan al CRM por el `AllExceptionsFilter`.
- BD del CRM (`admin_vivook_crm`) y la principal (`admin_vivook`).
- Estatus del condominio que se cambian desde el CRM (S, P, X, C, D): ver [glosario](../../10-plataforma/glosario.md).

## Riesgos y trampas conocidas

- Todo lo que se escribe en crm3 es producción; las vistas y reportes oficiales podrían contar datos de QA como leads reales.
- Cambiar el estatus de un condominio de prueba en el CRM (p. ej. a X para probar "suspendido") exige guardar el FormData antes y regresarlo después.
- La referencia de plataforma (10/11/2026) dice que el CRM no está clonado localmente; sesiones posteriores lo clonaron en scratchpads.
