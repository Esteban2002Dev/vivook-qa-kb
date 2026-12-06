---
id: dom-accesos-nexpass
title: Hardware de accesos (Syscom, Nexpass, Hikvision) y permisos por puerta
category: domain
domain: accesos
projects: [backend-nest, web-angular, mobile]
tags: [nexpass, syscom, hikvision, gocheck, puertas, subsecciones, pases, rfid]
sources:
  - type: memory
    reference: mem-qa-review/nexpass-epica-5657-qa.md
    note: épica 5657 NXP-1..8, 23–27/11/2026
  - type: memory
    reference: mem-qa-review/syscom-chapultepec-edge.md
    note: Syscom activo solo en 11597, escrituras en GoCheck (12/11/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: credenciales de Syscom en la respuesta de config (2026-09)
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-accesos, epic-agsvk-5657-nexpass]
---

# Hardware de accesos: Syscom, Nexpass, Hikvision

Integraciones con controladores físicos (puertas, tótems, tablets, lectores QR, tarjetas RFID). Base del flujo de visitas: [README](README.md). Historia: [épica 5657](../../40-epicas/agsvk-5657-nexpass.md). Todo `historical`.

## Syscom

- Activación por condominio con un JSON en system settings. `GET api-test /api/syscom-access-control/v1/config` → activo si `config.enabled && config.facility_id`. Al 12/11/2026 solo **CHAPULTEPEC (11597)** lo tiene en test.
- Con Syscom, Mi Acceso muestra la tabla agrupada (Asignar) en lugar de los botones Residentes/Vehículos.
- **Asignar o editar el RFID** en la tabla agrupada (`POST /syscom-access-control/v1/vehicle`) crea una persona y una tarjeta en **GoCheck** y deja `UserId` en el vehículo: **no se revierte desde Vivook**. Avisar y pedir OK antes.
- Hallazgo de seguridad (2026-09, sin ticket): `GET /syscom-access-control/v1/config` devuelve `config.api.token`, `api_key` y `client_secret` en claro a cualquier usuario autenticado; en condominios con hardware real controlan puertas. Propuesta: devolver solo `{ configured: true }`.

## Nexpass: subsecciones, grupos de puertas y permisos

Modelo (PR vivook-nest-api #757 y vivook-angular #1457, 23/11/2026):

| Concepto | Regla observada |
|---|---|
| Subsección | Subdivisión de una sección (torre) asignada a la vivienda. CRUD por `TorreId` en `/api/nexpass/subsections`; asignación en `/api/hikvision-access-control/v1/subsection-apartment` |
| Grupo de puertas | `/api/nexpass/door-plan` (GET; `groups` POST/PUT/DELETE). Una puerta solo puede estar en un grupo (`GroupId` en `hikvision_doors`). Un grupo con `puertas: []` se acepta |
| Regla por sección | Tipo **A** (toda la sección, incluye subsecciones creadas después) o **C** (solo subsecciones elegidas). `doors/:id/rules`; `PUT … {reglas: []}` restaura una puerta suelta |
| Puertas accesibles | `accessible-doors` para verificar permisos |
| Listado | `get/all` con `{offset, limit≤500}` |

- Tablas `nexpass_*` sin migración en el repo.
- Borrar una subsección bloquea por reglas (409), no por viviendas, y no borra permisos; borrar una asignada dejaba la vivienda huérfana (`get/all` null pero POST → 409). Según el dev, primero hay que desactivar la subsección.
- No existe nombre de subsección configurable por sección ("Piso"/"Calle").
- El front solo se ve con Syscom activo (`isSyscomEnabled`). Rutas: Directorio `/condominio/panel-del-administrador/directorios/residentes` (selector de subsección en Editar vivienda); "Puertas Nexpass" en `/condominio/control-gerencial/modulos-adicionales/control-accesos/configuracion`. El catálogo solo se abre con "+ Subsección" dentro de una regla de grupo. La pantalla real no tiene pestañas, árbol con casillas, "Área común" ni "Nadie tiene acceso" (❌ 5726).
- Aviso al eliminar grupo: "quedarán sin grupo con sus mismos permisos"; el CA decía que se borran → pregunta abierta para producto (23/11).

## Pases por vivienda (NXP-6, 5727 ❌ 27/11/2026)

- PR nest #810 solo cubría visitantes (`resolvePassDeviceAccess` en `hikvision-visitors.service`); persona/vehículos/QR sin cambios; QR sigue con `getDevIndexes(CondoId)`.
- Sin subsección o sin reglas → 400 `NO_SUBSECTION` en vez de todas las puertas; puertas sueltas sin regla no entran.
- `POST api-test /api/hikvision-access-control/v1/qr` exige Syscom activo y valida subsección/puertas antes de escribir. Con dispositivos habilitados en la base pero no activos en test, un pase con puertas pasa el resolver y falla con 400 genérico "Error al crear un pase." sin dejar pase.
- La DoD de la épica (pase que abre solo sus puertas, verificado en el dispositivo) depende de dispositivos activos en test (no lo estaban al 27/11).

## Escenarios QA

- Por API se puede usar Oaxaca 234363 (secciones editables, sin puertas Hikvision); el front requiere 11597 o simular el config de Syscom con un parche de XHR ([estrategia web](../../50-estrategias-prueba/playwright-web/README.md)).
- En 11597 la configuración de puertas, grupos y subsecciones **no es de QA**: probar en viviendas sin residentes, foto antes y comparar al final ([datos de prueba](../../60-datos-qa/fixtures-publicables.md)).
- Puerta en varios grupos (choca con el modelo: una puerta, un grupo).
