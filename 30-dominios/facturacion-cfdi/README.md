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
documented_at: 2026-11-09
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-control-ingresos]
---

# Facturación electrónica (CFDI)

Facturas (CFDI 4.0) de ingresos del condominio, timbradas ante el SAT a través de un PAC. Todo `historical`; la sección de timbrado se basa en `testing/backend` `a86150f1` (vivook-nest-api#587) y vivook-angular#1341 (29/10/2026): un PR más nuevo manda.

## Regla de riesgo: no hay sandbox

En test.vivook.com el timbrado **no tiene sandbox**: cada timbre es un CFDI real ante el SAT y gasta timbres reales (confirmado por el líder de QA el 2026-10-27) `‹documented · mem-qa-review/cfdi-test-sin-sandbox.md · 2026-10-27›`. Timbrar o cancelar es irreversible y tiene efecto fiscal.

- Antes de timbrar en QA, confirmar qué y cuántos; "solo timbra lo necesario".
- Preferir casos que no timbran (validaciones del formulario, emisor sin timbres, errores del PAC) y revisar el resto por código.
- La compra de timbres (Stripe) la hace el usuario, nunca QA.
- Regla general: [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).

## Arquitectura del timbrado

- `nest-api` arma la petición y la manda a **panel-cfdi** (`pacnel-express`, servicio aparte, fuera de los repos de Vivook), que timbra con el PAC y guarda el UUID. Nest no escribe `cfdis.UUID` ni `cfdis.timbrado`.
- Webapp: `cfdis-invoice.service.ts` llama a Nest (`apiURLNest`) para timbrar; marcar/desmarcar, `invoicesGrid` y detalle siguen en Node legacy (`api-vvk`, header `app-token`). El botón "Timbrar" de la webapp llamaba al legacy `api-vvk` (dato del 09/11/2026).
- Generar una factura siempre inserta `cfdis.xml` (legacy `Factura.js` y Nest `generar-factura-individual.service.ts`); cancelar vía panel-cfdi no lo vacía.

## Endpoints Nest (`api/--facturacion/v1`, `CfdisController`)

Solo `JwtAuthGuard`, sin guard de rol. **Responden siempre HTTP 200 con `{ success, data | error }`** (paridad con legacy), salvo validación de params (400) y falta de token (401).

| Endpoint | Comportamiento observado (29/10/2026) |
|---|---|
| `POST cfdis/timbrar/:cfdi_id` | "La factura ya está timbrada." si tiene `timbrado`/`UUID` (también canceladas). "La factura se está timbrando…" con dos peticiones simultáneas. "No existe la factura." si es de otro condominio (filtra por `e.idExterno`). Tras timeout bloquea 10 min. Bloqueos en memoria por proceso |
| `POST cfdis/changeXML` | Filtra por condominio desde AGSVK-5443: ajeno o inexistente → "No existe la factura o no tiene XML.". Solo devuelve el XML, no guarda. Ninguna pantalla lo llama |
| `POST cfdis/cancelar` | **No filtraba por condominio**: con un CFDI ajeno devolvía 201 + URL de panel-cfdi con su UUID; inexistente → 404 "No existe el cfdi.". Llamarlo solo arma la URL; **abrir la URL sí cancela ante el SAT**. La webapp cancela por legacy (`apiURL`) |
| `POST cfdis/timbrarall` | Excluye timbradas. Ninguna pantalla lo llama. Timbra **todas** las pendientes: no correr en vivo |
| `POST timbrarmarcadas` | Timbra todo lo marcado hoy por el usuario en el condominio (`SeleccionarAux`); se salta las timbradas. Si solo había timbradas, la UI dice "Se timbraron correctamente" |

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
| `POST cfdis/cancelar` no filtra por condominio (devuelve URL de cancelación de un CFDI ajeno) | Abierto según la fuente | 29/10/2026 |
| Endpoints sin guard de rol | Abierto según la fuente | 29/10/2026 |
| "Se timbraron correctamente" cuando solo había timbradas | Observación | 29/10/2026 |
