---
id: epic-agsvk-4485-directorio
title: AGSVK-4485 · Directorio de residentes (Angular/Nest)
category: epic
domain: residentes
projects: [web-angular, backend-nest, legacy-php-mithril]
tags: [directorio, permisos, edicion-masiva]
sources:
  - type: qa-review
    reference: qa-review-text/borrador-ticket-permisos-edicion-masiva-excel.md
    note: borrador de bug de permisos en edición masiva (04/11/2026)
documented_at: 2026-11-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-residentes]
---

# AGSVK-4485 · Directorio de residentes

**Objetivo (según el material):** migrar el Directorio de Residentes a Angular (AGSVK-5350) y Nest (AGSVK-5340), con cutover de Mithril en AGSVK-5353. Reglas: [residentes](../30-dominios/residentes/README.md).

## Material disponible

- QA de 5343 detectó que un admin de solo lectura en "Datos generales" edita viviendas con "Editar directorio" (Excel). Producto confirmó que es bug (comentario de QA en 5343).
- Se redactó un borrador de ticket (Bug, prioridad Alta, sin publicar al 04/11/2026) con CA para Angular (`abrirEdicionMasiva()` → `sinPermisos()` sin `puedeTodo`) y Nest (403 en `confirmar-directorio-masivo` y `editar-directorio-masivo`; decidir si la descarga de plantilla también lo pide). Nivel propuesto: 3, pendiente de confirmar por producto.
- Pendiente: revisar el mismo patrón en `update-vivienda`, `add-apt`, `del-apt`, `cambiar-permisos-masivo`, `usuarios-importar` (relacionado con AGSVK-5518).

Si el ticket se publicó o se corrigió después, no consta en las fuentes de esta parte.
