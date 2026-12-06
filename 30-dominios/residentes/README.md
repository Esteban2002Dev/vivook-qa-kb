---
id: dom-residentes
title: Residentes, viviendas y directorio
category: domain
domain: residentes
projects: [web-angular, backend-nest, backend-node, legacy-php-mithril, mobile]
tags: [directorio, residentes, viviendas, usuarios, autorregistro, permisos, importacion]
sources:
  - type: memory
    reference: mem-qa-review/directorio-angular-ruta-y-7798.md
    note: rutas del directorio, condominio 7798, autorregistro, admin sin permisos
  - type: memory
    reference: mem-qa-review/correo-duplicado-permitido.md
    note: decisión 2026-11-04 sobre correos duplicados
  - type: memory
    reference: mem-qa-review/tickets-nest-seguridad-5262.md
    note: cambio de rol con update-user, empleados
  - type: qa-review
    reference: qa-review-text/borrador-ticket-permisos-edicion-masiva-excel.md
    note: brecha de permisos en edición masiva por Excel (04/11/2026)
  - type: qa-review
    reference: qa-review-text/qa-AGSVK-5341-ids.md
    note: registros de prueba de la importación masiva (31/10/2026)
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: roles, directorio, sesión de usuario borrado
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: correo en la URL de my-houses
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-condominios-estatus, dom-accesos, dom-asistente-aria]
---

# Residentes, viviendas y directorio

Usuarios (residentes, administradores, empleados) ligados a viviendas (`apartment`) dentro de secciones/torres de un condominio. Todo `historical`.

## Entidades y reglas

| Entidad | Reglas observadas |
|---|---|
| Usuario (`users`) | Un usuario puede tener varias viviendas o condominios; elige en "Mis Condominios → Selección de vivienda". Cada condominio es otro `UserId` para el mismo login de admin (lista `adminCondos` en `VVK_DATA`) |
| Correo | **Se permiten varios usuarios con el mismo correo** (una persona en varias viviendas o condominios). El legacy (`FinancieroRouter.js` add-user) hace INSERT directo y Nest lo replica. Decisión del líder de QA, 2026-11-04 (AGSVK-5345) `‹documented · mem-qa-review/correo-duplicado-permitido.md · 2026-11-04›` |
| Rol | `UserIsAdmin`, `UserIsBoard` (consejo), `UserIsEmployed`. Desde 5262 Nest lee el rol de la base (`$ctx.$user`), no del token. `UserIsEmployed` no se puede cambiar en un usuario existente (solo `--financiero/add-empleado` crea uno nuevo, con otra contraseña, y Nest lo trata como otra persona) |
| Vivienda (`apartment`) | Estatus A/I (`api-vvk /api/--directorio-principal/update-apartment-status {apartmentsIDS, status}`). Baja lógica con `del-apt` (no se revierte) |
| Sección (torre) | `TorreId`; consultable en `GET /--directorio-principal/initial-data`. Puede tener subsecciones (Nexpass, ver [accesos](../accesos/nexpass-syscom-hikvision.md)) |
| Límite de viviendas | `condo.maxaptos` según plan (se sube temporalmente para pruebas de importación y se regresa) |

Criterio QA: si un ticket del directorio pide validar correo duplicado, es N/A y no rechaza, salvo que el ticket defina un alcance nuevo explícito (p. ej. el mismo correo dos veces en la misma vivienda).

## Endpoints vistos

| Endpoint | Proyecto | Notas |
|---|---|---|
| `GET --directorio-principal/get/residents` | Nest | Roles y UserIds |
| `POST --directorio-principal/update-user {UserId, AptId, UserName, UserEmail, UserIsAdmin|UserIsBoard}` | Nest | Todo con COALESCE: lo que no se manda no cambia |
| `POST /api/--directorio-principal/request-access` | Nest | Solicitud de autorregistro |
| `POST api-vvk /api/v1/verify {CondoId, Email}` | Node | Manda token por correo para autorregistro |
| `get/all-edicion-masiva`, `confirmar-directorio-masivo`, `editar-directorio-masivo` | Nest (`directorio-edicion-masiva.controller.ts`) | Solo `JwtAuthGuard` + `AdminOnlyGuard` (ver hallazgos) |
| `update-vivienda`, `add-apt`, `del-apt`, `cambiar-permisos-masivo`, `usuarios-importar` | Nest | Parecen revisar solo "es admin"; el nivel lo valida el front (pendiente de revisar) |
| `api-vvk /api/--financiero/desactivar-empleado` | Node | No hay endpoint para reactivar |
| `GET /api/--financiero/my-houses/:UserEmail` | Node (`api-vvk`) | Correo en la URL (hallazgo) |

## Directorio Angular

- Ruta: `/condominio/panel-del-administrador/directorios/residentes` (menú "Administrador y Residentes (nuevo)"). Sin el prefijo `/condominio`, o cualquier ruta inexistente, test **cierra la sesión** (borra `JWT_TOKEN`). Verificar rutas en `vivook-angular` (`app.routing.ts` + `*.routing.ts`) o navegar con clics ([web Angular](../../20-proyectos/web-angular/README.md)).
- Cerrar/iniciar sesión o cambiar de condominio hace `localStorage.clear()` salvo las llaves de `LLAVES_CONSERVADAS_AL_CERRAR_SESION` (desde #1470 / AGSVK-5690, aprobado 24/11/2026, solo `vvk-directorio-autorregistro-pendiente`).
- Permisos del directorio: editar vivienda y permisos masivos piden nivel 3 (`puedeTodo`); subir directorio pide nivel 2 (`puedeAlta`); sin permiso llaman a `sinPermisos()` ("Sin acceso" con la lista de admins). El directorio no tiene guard de ruta: un admin sin grupo entra.
- Quitar permisos a un admin de prueba: `/condominio/configuracion/grupo-administradores` → editar su grupo → "Eliminar del grupo" (queda sin permisos). No editar el grupo "Admins de lectura": su diálogo no lista a todos y al guardar saca usuarios. Regresar al terminar.
- Plantilla de carga masiva (AGSVK-5149); casos: columnas de más o de menos, acentos, duplicados, vivienda sin residente.

## Autorregistro

1. `POST api-vvk /api/v1/verify {CondoId, Email alias}` → el token llega al correo del alias.
2. `POST api-test /api/--directorio-principal/request-access`.
3. El `fillId` está en el payload del token del enlace "Rechazar" del correo al admin. Limpieza: `reject` con ese token.

Riesgo: el correo al admin llega a todos los admins del condominio (incluidos externos en algunos condominios de prueba): ver [entornos autorizados](../../60-datos-qa/entornos-autorizados.md).

## Condominio 7798 (Vivook suscritos)

- Condominio especial de Vivook: cada vivienda es un cliente real (cuenta maestra CRM/STP). En tickets lo llaman "Vivook suscritos" o "sitio en suscritos".
- **Solo lectura** (pedido del líder de QA 06/11/2026, AGSVK-5352). Excepción acordada 20/11/2026 (AGSVK-5690): probar con la vivienda de prueba del cliente Hogsmeade siempre que todo quede como estaba (foto antes y después).
- El reseteo de contraseña de Nest lo excluye (`PASSWORD_RECOVERY_EXCLUDED_CONDO_ID = 7798`): pedir "no actualizar el de suscritos" no es observación (AGSVK-5586, 18/11/2026).

## Sesión y usuarios borrados (app)

Token con refresh. Usuario borrado desde el directorio (Editar vivienda → Extra → Contactos → Editar → Borrar). Casos (AGSVK-3328): login con usuario borrado; usuario borrado con sesión abierta (navegar, volver de segundo plano, cold start); estado de cuenta accesible; mensajes de UX.

## Importación masiva: registros de prueba (AGSVK-5341, 31/10/2026)

En Oaxaca 234363 quedaron con baja lógica 14 viviendas (ApmtId 1279020–1279033, secciones QA-5341 82881 y QA-5341-CA2 82882) y 541 usuarios (UserId 1882865–1883405, correos de dominio de ejemplo o generados). Se preparó un borrador SQL de limpieza (no ejecutado) que toca `users`, `apartment`, `acl_userfunciones` y la tabla de secciones; el SP `psNuevoUsuario` puede escribir en más tablas (el dev mencionó 10). Después de la prueba se debía regresar `condo.maxaptos` a 10. Estado actual de esos registros: pendiente de validación.

## Hallazgos abiertos

| Hallazgo | Proyecto | Estado | Fecha |
|---|---|---|---|
| Admin de solo lectura en "Datos generales" puede editar viviendas con "Editar directorio" (Excel): `abrirEdicionMasiva()` no revisa permisos (`directorio-residentes.component.ts:460`, botón con `@if (esAdmin)`), y Nest no valida nivel. Producto confirmó que es bug (comentario en 5343). Mithril tiene el mismo hueco | Angular + Nest | Borrador de ticket sin publicar (épica 4485), propuesta nivel 3 pendiente de producto | 04/11/2026 |
| Endpoints de escritura del directorio en Nest validan solo "es admin" | Nest | Pendiente de revisar (mismo patrón que AGSVK-5518) | 04/11/2026 |
| `my-houses/:UserEmail` lleva el correo en la URL | Node | Producción, reconfirmado 2026-07-19 | 2026-09 |
| Bitácora de Residentes: la sección "Sin sección" devuelve 400 | Angular/Nest | Producción | 2026-09 |
