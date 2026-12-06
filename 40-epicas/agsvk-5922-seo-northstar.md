---
id: epic-agsvk-5922-seo-northstar
title: AGSVK-5922 · Marketing Northstar, requerimientos técnicos de SEO
category: epic
domain: null
projects: [marketing-seo, web-angular, legacy-php-mithril]
tags: [seo, indexacion, redirecciones, htaccess, northstar]
sources:
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
    note: estado al 04/12/2026
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: []
---

# AGSVK-5922 · SEO Northstar

**Objetivo:** cumplir los "SEO Technical Requirements" de Northstar (documento del 1 de diciembre de 2026) en www y la webapp: indexación correcta, redirecciones 301, rastreo desde la Home y velocidad. Tickets SEO-1..8 = AGSVK-5931..5938, desarrollados por el dev de marketing. Proyecto: [marketing y SEO](../20-proyectos/marketing-seo/README.md); épica hermana de atribución: [5154](agsvk-5154-marketing-northstar.md).

## Regla de negocio acordada

- La webapp principal es Angular `/2025`; Mithril/PHP son legacy (decisión del líder de QA, 04/12/2026). Lo legacy que redirige a `/2025` cuenta como noindex.
- El CA que depende de Search Console lo revisa Northstar y no bloquea.

## Tickets y veredictos (al 04/12/2026)

| Ticket | Clave | Veredicto |
|---|---|---|
| 5931 | SEO-1 | ✅ con observación hacia SEG-1 (5930): los reportes ReporteConsolidadoIE/IEDoc responden 200 sin sesión y son indexables |
| 5933 | SEO-3 | ❌ esperando dos reglas 301 en el `.htaccess` de www |
| 5934 | SEO-4 | ✅ |
| 5935 | SEO-5 | ❌ esperando las mismas reglas 301 |
| 5936 | SEO-6 | ✅ (Lighthouse local antes/después; lo visual lo confirmó el líder de QA) |
| 5938 | SEO-8 | ✅ con observaciones |

## Brechas

- El `.htaccess` de la raíz de www y de la webapp no se despliega desde el repo: es el pendiente que se repite; el dev de marketing coordina con backend y avisa para el re-test.
- Herramientas de verificación (Prueba de resultados enriquecidos de Google, curl con user-agent de Googlebot, httpstatus.io, Screaming Frog, PageSpeed): ver [estrategia manual](../50-estrategias-prueba/manual/README.md).
