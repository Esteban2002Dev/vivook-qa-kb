---
id: dom-facturacion-cfdi
title: "Facturación electrónica (CFDI): timbrado, cancelación y riesgos"
category: domain
domain: facturacion-cfdi
projects: [backend-nest, backend-node, web-angular, legacy-php-mithril]
tags: [cfdi, timbrado, cancelacion, sat, facturacion, riesgo-produccion]
sources:
  - type: memory
    reference: mem-qa-review/cfdi-test-sin-sandbox.md
    note: decisión del líder de QA 2026-10-27, timbrar genera CFDI reales
  - type: memory
    reference: mem-qa-review/cfdi-sin-xml-no-reproducible.md
    note: caso "factura sin XML" no reproducible, 09/11/2026
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: timbrado de CFDI actualizado 29/10/2026 tras QA de AGSVK-5447
  - type: qa-review
    reference: qa-review-text/AGSVK-5447
    note: plan y resultados de doble timbrado (29/10/2026), vía inbox historial-0000-5449 §1.1
  - type: code
    reference: vivook-nest-api@origin/testing/backend 0fad0888 src/cfdis/cfdis.repository.ts, cfdi-timbrado.service.ts
    note: leído en el clon local (ref del 04/12/2026, sin fetch) el 06/12/2026
  - type: code
    reference: vivook-angular@origin/master src/app/shared/services/cfdis-invoice.service.ts
    note: ref del 26/11/2026
  - type: code
    reference: vivook2020-node@origin/master facturacion/Cfdis.js timbrarOne
    note: ref del 04/12/2026
documented_at: 2026-12-06
verified_at: 2026-12-06
confidence: historical
status: current
sensitivity: internal
related: [dom-control-ingresos]
---

# Facturación electrónica (CFDI)

Facturas (CFDI 4.0) de ingresos del condominio, timbradas ante el SAT a través de un PAC. El documento es `historical`, salvo lo marcado `verified-code · 2026-12-06`, que se leyó en los clones locales (refs remotas de esa fecha, sin `fetch`). La sección de timbrado se basa en vivook-nest-api#587 (AGSVK-5447), #575 (AGSVK-5443), el commit `0fad0888` (AGSVK-5449) y vivook-angular#1341: un PR más nuevo manda. **No hay en local una rama de producción de nest-api**: lo verificado en Nest es `testing/backend`, no producción.

## Regla de riesgo: no hay sandbox

En test.vivook.com el timbrado **no tiene sandbox**: cada timbre es un CFDI real ante el SAT y gasta timbres reales (confirmado por el líder de QA el 2026-10-27) `‹documented · mem-qa-review/cfdi-test-sin-sandbox.md · 2026-10-27›`. Timbrar o cancelar es irreversible y tiene efecto fiscal.

- Antes de timbrar en QA, confirmar qué y cuántos; "solo timbra lo necesario".
- Preferir casos que no timbran (validaciones del formulario, emisor sin timbres, errores del PAC) y revisar el resto por código.
- La compra de timbres (Stripe) la hace el usuario, nunca QA.
- Regla general: [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).

## Arquitectura del timbrado

- `nest-api` arma la petición y la manda a **panel-cfdi** (`pacnel-express`, servicio aparte, fuera de los repos de Vivook), que timbra con el PAC y guarda el UUID. Nest no escribe `cfdis.UUID` ni `cfdis.timbrado`.
- Webapp: `cfdis-invoice.service.ts` llama a Nest (`apiURLNest`) para `timbrar/:id`, `timbrarall` y `timbrarmarcadas`, en `testing/frontend` **y en `master`** `‹verified-code · vivook-angular@origin/master · 2026-12-06›`. **Cancelar sigue en legacy** (`apiURL`/`--facturacion/v1/cfdis/cancelar`). Marcar/desmarcar, `invoicesGrid` y detalle siguen en Node legacy (`api-vvk`, header `app-token`). Una nota del 09/11/2026 decía que el botón "Timbrar" llamaba a legacy: el código actual la contradice (quizá era otro clon o un despliegue anterior).
- **Legacy Node sigue sin protección** `‹verified-code · vivook2020-node@origin/master · 2026-12-06›`: `timbrarOne` busca la factura solo por `cfdi_id` (sin condominio y sin revisar si ya está timbrada) y llama a panel-cfdi. La webapp ya no lo usa para timbrar, pero el endpoint sigue expuesto en `api-vvk`: por API timbraría otra vez o timbraría un CFDI ajeno. El token de panel-cfdi sigue escrito en el código (valor omitido; reportarlo aparte, nunca en Jira).
- panel-cfdi no valida duplicados y arma el XML con `Fecha = new Date()`: la única defensa contra el doble timbrado es la de Nest `‹historical · plan 5447 · 2026-10-29›`.
- Generar una factura siempre inserta `cfdis.xml` (legacy `Factura.js` y Nest `generar-factura-individual.service.ts`); cancelar vía panel-cfdi no lo vacía.

## Endpoints Nest (`api/--facturacion/v1`, `CfdisController`)

Solo `JwtAuthGuard`, sin guard de rol. **Responden siempre HTTP 200 con `{ success, data | error }`** (paridad con legacy), salvo validación de params (400) y falta de token (401).

| Endpoint | Comportamiento observado (29/10/2026) |
|---|---|
| `POST cfdis/timbrar/:cfdi_id` | `getInvoiceForTimbrado(cfdiId, condoId)` une `invoices`→`cfdis`→`enterprises` con `e.idExterno = :condoId` y trae `tieneTimbrado` (`IFNULL(timbrado,'') <> ''`) y `UUID`; el servicio rechaza si cualquiera de los dos existe `‹verified-code · testing/backend 0fad0888 · 2026-12-06›`. "La factura ya está timbrada." si tiene `timbrado`/`UUID` (también canceladas). "La factura se está timbrando…" con dos peticiones simultáneas. "No existe la factura." si es de otro condominio (filtra por `e.idExterno`). Tras timeout bloquea 10 min. Bloqueos en memoria por proceso |
| `POST cfdis/changeXML` | Filtra por condominio desde AGSVK-5443: ajeno o inexistente → "No existe la factura o no tiene XML.". Solo devuelve el XML, no guarda. Ninguna pantalla lo llama |
| `POST cfdis/cancelar` | **No filtra por condominio**: `getUuidForCancel` hace `SELECT UUID FROM cfdis WHERE id = :cfdiId` `‹verified-code · testing/backend 0fad0888 · 2026-12-06›`; con un CFDI ajeno devolvía 201 + URL de panel-cfdi con su UUID; inexistente → 404 "No existe el cfdi.". Llamarlo solo arma la URL; **abrir la URL sí cancela ante el SAT**. La webapp cancela por legacy (`apiURL`) |
| `POST cfdis/timbrarall` | Excluye timbradas. Ninguna pantalla lo llama. Timbra **todas** las pendientes: no correr en vivo |
| `POST timbrarmarcadas` | Timbra todo lo marcado hoy por el usuario en el condominio (`SeleccionarAux`); se salta las timbradas. Desde AGSVK-5449 (`0fad0888`, 03/11/2026, v0.139.3) `timbrarall` y `timbrarmarcadas` devuelven en `data` `{ total, timbradas, omitidas, conError }` con el motivo por factura; con alguna fallida mantiene el texto de legacy y agrega el resumen `‹verified-code · commit 0fad0888 · 2026-12-06›`. El 29/10 la UI decía "Se timbraron correctamente" cuando solo había timbradas: falta ver si la UI ya muestra el resumen |

Después de timbrar con éxito: **manda correo** (correo de la factura + contactos principales de la vivienda) y webhooks `invoice.create` en 8 condominios. Reintenta bajando decimales ante CFDI40108/CFDI40109. panel-cfdi sin timbres responde "Error al timbrar: Cannot read property 'id' of undefined" (no timbra).

## Pantallas

- Panel admin → Módulos Adicionales → **Vivook Invoice** → "Catálogos de facturación" (`/condominio/control-gerencial/modulos-adicionales/facturacion-vivook/facturacion-electronica`). La ruta lleva `/condominio/`; una URL sin ese prefijo cierra la sesión.
- "Timbrar Factura" solo aparece en el detalle de un CFDI sin timbrar. "Timbrar marcados" exige permiso de Facturación nivel HIGH.
- El contador "Timbres disponibles" del menú lateral sirve para comprobar que no se gastó ninguno (recargar para verlo actualizado).
- En Control de Ingresos, la facturación solo es visible con nivel 3 ([Control de Ingresos](../control-ingresos/README.md#permisos-por-nivel)).

## Casos no reproducibles: CFDI sin XML

Un CFDI sin XML no se puede crear desde Vivook (ni facturando y cancelando). Comprobado el 09/11/2026 en AGSVK-5450: un CFDI de un condominio de prueba en periodo de prueba se timbró y canceló y el XML siguió intacto; ningún condominio de QA tenía CFDI sin XML. Se gastó un timbre real intentándolo; se decidió validar por código.

- Casos "factura sin XML" → validar por código y tests unitarios, o pedir que alguien con acceso a BD deje uno vacío.
- No volver a proponer facturar y cancelar para reproducirlo.

## Escenarios QA útiles

- Montos con y sin centavos, comas, formas de pago, fechas de corte, zona horaria.
- CFDI de otro condominio en cada endpoint (debe responder como inexistente sin filtrar datos).
- Doble petición simultánea de timbrado.
- Emisor sin timbres (respuesta del PAC) para probar errores sin gastar timbres.

## Hallazgos abiertos

| Hallazgo | Estado | Fecha |
|---|---|---|
| `POST cfdis/cancelar` (Nest) no filtra por condominio (devuelve URL de cancelación de un CFDI ajeno) | Sigue en `testing/backend` | verificado en código 06/12/2026 |
| Legacy Node `timbrarOne` sin filtro por condo ni validación de timbrado; endpoint expuesto en `api-vvk` (AGSVK-5443 CA5 sin decisión; 5446 posible duplicado) | Sigue en `master` | verificado en código 06/12/2026 |
| Token de panel-cfdi escrito en `vivook2020-node/facturacion/Cfdis.js` | Sigue en `master` (valor omitido) | verificado en código 06/12/2026 |
| Endpoints Nest de CFDI sin guard de rol (solo `JwtAuthGuard`) | Sigue en `testing/backend` | verificado en código 06/12/2026 |
| "Se timbraron correctamente" cuando solo había timbradas | Observación; el back ya devuelve el resumen (5449), falta revisar la UI | 29/10/2026 · 03/11/2026 |
| panel-cfdi responde "Cannot read property 'id' of undefined" sin timbres | Candidato a ticket aparte | 29/10/2026 |
| Qué cuenta como "ya timbrado": Nest usa `timbrado` **o** `UUID` (una cancelada con UUID también bloquea) | Decidido en código; sin decisión de producto registrada | 06/12/2026 |
| No se puede confirmar qué hay en producción de nest-api (sin rama de producción en el clon local) | Pendiente: confirmar con el dev o con `fetch` | 06/12/2026 |
