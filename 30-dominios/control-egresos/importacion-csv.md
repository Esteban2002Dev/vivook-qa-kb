---
id: dom-control-egresos-importacion
title: Importación por CSV (egresos, CxP y pagos)
category: domain
domain: control-egresos
projects: [backend-nest, web-angular]
tags: [importacion, csv, codificacion, egresos, cxp, pagos]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: tickets 5487, 5492, 5501, 5695, 5771, 5850
  - type: memory
    reference: mem-qa-review/captura-pagos-4494-qa.md
    note: tickets 5702, 5876, 5877 (importar pagos)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-egresos, dom-cuentas-por-pagar, dom-pagos, epic-agsvk-4493-importaciones]
---

# Importación por CSV

Egresos, CxP y pagos comparten el lector `csv-importacion.util.ts` y el interceptor `ArchivoCsvInterceptor` (`src/shared/importacion`) en Nest. Historia: [épica 4493](../../40-epicas/agsvk-4493-importaciones.md) y [épica 4458](../../40-epicas/agsvk-4458-control-egresos.md). Todo `historical` (17/11–04/12/2026).

## Endpoints

| Qué | Endpoint | Notas |
|---|---|---|
| Egresos | `POST /api/--egresos/importar?soloValidar=` (campo `archivo`) | No hay plantilla de egresos en Nest (`/--egresos/importar/plantilla` → 404, 03/12) |
| CxP | `POST /api/--reportes/control-cxp/importar?soloValidar=&recurrencia=` (campo `archivo`); `GET …/importar/plantilla` | Guardar con errores → 200 `insertados:0` (no 400) |
| Pagos | `POST /api/--captura-pagos/importar?soloValidar=`; `GET /--captura-pagos/importar/plantilla` | Ver [pagos](../pagos/README.md) |

## Reglas

- **Todo o nada:** con errores no se inserta nada. Nest insertaba las filas válidas aunque hubiera errores (❌ CA1 de 5487, 17/11); corregido con PR #722 v0.194.1 (✅ 18/11/2026). El front sí filtraba.
- **Límites:** `FILAS_MAX` 2,000 filas (2,001 → 400) y 1 MB. Más de 1 MB respondía 413 "File too large" de Multer en inglés y sin `code` (❌ 5695, 27/11); con PR #850 → 400 `EGRESOS_IMPORTAR_ARCHIVO_MUY_GRANDE`; 1 MB exacto entra (✅ 30/11/2026).
- **Codificación cp1252:** api-test decodificaba `TextDecoder('windows-1252')` como latin1 (0x96 → U+0096) aunque en Node 22 local y en el unit test salía bien (❌ 5501, 24/11). PR #800 usa tabla propia para 0x80–0x9F (✅ 26/11/2026). Verificar con bytes armados (`Uint8Array` con 0x96) y revisar codepoints; en egresos se ve en el eco de `proveedoresNuevos`.
- **Separadores:** el delimitador `,`/`;` va amarrado al separador decimal del condominio (Oaxaca en coma decimal usa `;`; 229212 usa `;`). Es igual en legacy; `sep=;` rompe acentos. Ticket 5877 (Tarea, sin asignar al 01/12) para separarlo.
- **Catálogos por ID o nombre:** en 229212 cuenta/presupuesto/fondo van por ID; en Oaxaca el proveedor va por nombre.
- **Forma de pago:** debe ser clave de 2 dígitos (`3` → `FORMA_PAGO_NO_EXISTE`, no regresión). 5876 (PR #889, ✅ 03/12/2026) acepta 1–9 sin cero a la izquierda en CxP, pagos y egresos. Importar CxP rechaza formas de otro país (TB/EF).
- **Proveedor nuevo con acentos en distinta caja** (`Ñandú`/`ñandú`) creaba dos proveedores; con PR #800 crea uno.
- **Plantilla CxP** (5850, PR #890, 03/12/2026): solo encabezado ✅ en back; ❌ CA4 por textos de Angular (`PLANTILLA_INSTRUCCIONES/NOTA` con `###`) y la pantalla todavía pedía `/control-egresos/proveedores`. `catalogos` ya trae `proveedores[]`.

## Escenarios QA

- Validar (`soloValidar=true`) y luego guardar el mismo archivo; archivo con una fila mala entre buenas.
- Archivo de 2,000 y 2,001 filas; 1 MB exacto y 1 MB + 1 byte.
- Bytes cp1252 0x80–0x9F, ñ y acentos en distinta caja.
- Carrera: dos importaciones simultáneas del mismo archivo.
- Volumen: importar 2,000 filas en un mes vacío (~1.2 s por lote de 2,000 en api-test, 24/11) y limpiar con marcas + borrado masivo.
- Abrir la plantilla en Excel real con el separador decimal del condominio (regla de [evidencias](../../00-reglas-qa/evidencias-y-reportes.md)).
