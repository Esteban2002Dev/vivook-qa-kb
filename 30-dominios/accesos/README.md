---
id: dom-accesos
title: Control de accesos, visitas y autorización del residente
category: domain
domain: accesos
projects: [mobile, backend-nest, backend-node, aria, web-angular]
tags: [accesos, visitas, vigilante, autorizacion, whatsapp, pases, notificaciones, paqueteria]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: flujo de entrada manual, notificaciones, chat y paquetería
  - type: memory
    reference: mem-qa-review/aria-accesos-5628-qa.md
    note: cadena B1–B4/K3/K6/K11/P1 de la épica 5628, hasta el 04/12/2026
  - type: memory
    reference: mem-qa-review/configuracion-visitas-sin-datos.md
    note: AGSVK-5836 configuración de visitas
  - type: qa-review
    reference: qa-review-text/K3-AGSVK-5638-borrador.md
    note: guion del escenario de dos números (04/12/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: contrato del API de QR y pases con foto (2026-09)
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-accesos-nexpass, dom-residentes, dom-asistente-aria, epic-agsvk-5628-aria-accesos, epic-agsvk-5657-nexpass]
---

# Control de accesos y visitas

Entrada y salida de visitas al condominio: el vigilante registra en la app, el residente autoriza (app, chat o WhatsApp vía Aria), y se generan pases. Hardware de puertas (Nexpass, Syscom, Hikvision): [nexpass-syscom-hikvision.md](nexpass-syscom-hikvision.md). Todo `historical`.

## Roles

| Rol | Superficie | Qué hace |
|---|---|---|
| Vigilante (guardia) | App móvil | Mi Acceso (QR), Bitácora de visitas, Pases creados, Entrada (manual), Salida, Paquetería |
| Residente | App móvil y WhatsApp (Aria) | Autoriza visitas, recibe push/notificaciones/chat, recibe paquetes |
| Administrador | Webapp | Configuración de accesos por condominio (`--control-accesos/config`) |

## Flujo de entrada manual con autorización

1. Vigilante: Entrada → Torre → Vivienda → Residente → Nombre, Asunto, Vínculo (Familiar, Amistad, Transporte…) → Siguiente.
2. "Autorizar nueva visita": Emisor, Detalle, Visitante, Autoriza, Nota, **Persona que autoriza**.
3. "Solicitar Autorización" → push + mensaje en el chat ("Hola <residente>, solicitamos su autorización de acceso para: …") + ítem en Notificaciones. Con el canal de WhatsApp activo, también aviso por WhatsApp (ver abajo).
4. El residente responde; al vigilante le llega push.
5. Vigilante presiona **Autorizado** → "Éxito – Entrada confirmada" (crea el pase: `POST --control-accesos/passes/create` con `accessRequestId`).

Comportamiento conocido: al confirmar la entrada **no** se notifica al residente; así funciona desde legacy (AGSVK-5360). En P1 (5642, 03/12/2026) el escenario 14 "aviso al residente al autorizar" quedó ❌ porque el PR de 5360 solo arregló el refresh.

## Solicitudes de acceso (Nest)

| Endpoint | Notas |
|---|---|
| Crear solicitud (como guardia) | Multipart `apartmentId, residentId, visitorName, relationship, subject` |
| `PUT /api/--control-accesos/access-requests/:id/cancel` (token de guardia) | 409 «ya está autorizada» o `{status:"cancelled"}`. Responde igual si ya estaba cancelada. **Cancela también las vencidas** (se guardan como `pending`): no usarlo para consultar el estado de una vencida |
| `GET /api/--control-accesos/pases` | Con token del **guardia** (con el del admin sale vacío) |
| `PUT --control-accesos/config/update` `{selectedOption, newConfig, limiteEstacionamiento}` | Configuración del condominio, p. ej. «Confirmación para nuevas visitas: A todos en la vivienda». Guardar el GET antes y comparar al restaurar (incluye `archivoReglamentoUnsigned:null`); guardar desde la pantalla Angular apagó también «placas» (vigilancia y datosARegistrar) el 04/12 |
| `POST /api/--notifications/get/all` | Notificaciones in-app del residente |
| Node `POST /api/--chat/update/status {status:0|1}` | Prender/apagar el chat del condominio (dejarlo en 1) |

- Reglas observadas en la cadena de la [épica 5628](../../40-epicas/agsvk-5628-aria-accesos.md):
  - Aviso tras timeout de 30 s o rechazo inmediato; el reintento crea otra solicitud (5633 CA7).
  - Nest juntaba los 400 de validación en un solo texto ("; ") y la app mostraba class-validator en inglés; acuerdo del 27/11: error técnico = mensaje genérico; desde el 01/12 el catch muestra `message` y separar validación con `code: 'VALIDATION_ERROR'` queda como mejora aparte.
  - Nest `getConfig` convierte a V2 en la primera lectura (desde AGSVK-3999): no existe condominio «sin V2».
  - Ruta pública `--chat/messages` retirada (404).
- La app debug muestra el `id` de la solicitud en logcat (`ReactNativeJS`, línea `'created'`).

## Canal de WhatsApp para visitas (Aria)

- Con K3 en producción (0.30.0) una solicitud en los condominios piloto manda WhatsApp real al residente; el canal manda **un WhatsApp por número** (`unoPorTelefono`). Nest usa `EmergencyPhone` del residente como teléfono.
- Respuestas "Sí" y luego "No" al mismo aviso escribían las dos en el chat del guardia; Nest solo deduplica por `wamid` (P1 escenario 9 ❌, 03/12/2026).
- «hay fuego» → 911 + caso urgente a la administración, nada al guardia ✅; «es la ambulancia» → el guardia no se entera (observación alta). Comprobantes y emergencias abren casos a la administración (avisan a terceros: pedir OK).
- 3 visitas en 1 minuto ✅, pero el chat del guardia no dice qué visitante (observación).
- Módulo «Avisos de visita» por condominio en el panel de staff (5849, probado en producción). QA no tiene el secreto del canal ni acceso a `control_accesos_v2_solicitudes`: CA de aviso real se cierran con evidencia del dev o en la prueba piloto P1.
- Escenario de dos números (K3, ✅ 04/12/2026 en vivo con un segundo teléfono): prender «A todos en la vivienda», crear visita, llegan dos WhatsApp, uno contesta Sí y otro No después, apagar «A todos» y comparar configuración, cancelar la visita.

## Configuración de visitas (AGSVK-5836, ✅ 27/11/2026)

- `GET api-test…/api/--access/legacy/v1/configuracion-visitas/:CondoId` responde 403 `CondoId no autorizado` si el path ≠ condominio del token (PR nest #815).
- La tabla `visita_configuracion` no tiene filas en los condominios de prueba (234363, 11597, 1138, 229212, 223385) y ningún código de Node, Nest ni la app la escribe: el 200 del condominio propio siempre sale `info: []`.
- El Node legacy (`api-vvk`, header `app-token`) sigue respondiendo 200 para condominios ajenos (observación Alta).
- CA2 sin prueba e2e quedó como observación por decisión del líder de QA ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Notificaciones, chat y paquetería (app)

- **Notificaciones** (campana): paginada de 20 en 20 (`limit: 20, offset: 0/20/40…`; log `ReactNativeJS` con `'Pa', { limit, offset, endReached, unread }`). Filtro "sin leer". Pull-to-refresh reinicia lista y offset (corregido en 5360, build 240). Hora en 12 h sin AM/PM: pendiente de definir.
- **Chat** residente ↔ vigilancia por vivienda; las solicitudes de acceso se publican ahí. Historial del chat del guardia legible vía PubNub (canal `vvk_ch_<max>_<min>`).
- **Paquetería:** registro → "Paquete Recibido"; entrega → "Tu paquete ha sido entregado / se entregó a <nombre>"; el admin puede marcar entregado desde web. Caso borde: nombre vacío ("se entregó a -").
- Salida de la visita → notificación "Tu visita X ha salido del condominio".

## Escenarios QA

- App del residente en primer plano, segundo plano y cerrada; doble tap en Solicitar/Autorizado; cambiar la persona que autoriza; vivienda con varios residentes; cancelar; salida.
- Condominio con chat apagado sin solicitud previa (5631 CA4).
- Probar avisos de WhatsApp solo con números del equipo QA (regla de [avisos a terceros](../../00-reglas-qa/seguridad-y-restricciones.md)); datos en [entornos autorizados](../../60-datos-qa/entornos-autorizados.md).

## Hallazgos abiertos

| Hallazgo | Proyecto | Estado | Fecha |
|---|---|---|---|
| QR móvil: token con formato inválido → 500 (no 401); `NIVEL_DE_ACCESO_NO_PERMITIDO` → 500 (no 403) | Nest | Producción, sin ticket | 2026-09 |
| Pases con foto: el 403 pide `foto_id`/`foto_visitante` pero el DTO los rechaza (whitelist) | Nest | Producción, bloquea pases con foto obligatoria | 2026-09 |
| Sí/No en el mismo aviso escribe ambos en el chat | Nest/canal | ❌ P1 | 03/12/2026 |
| Sin aviso al residente al autorizar | App/Nest | ❌ P1 | 03/12/2026 |
| Configuración de visitas en Node no valida condominio | Node | Observación Alta | 27/11/2026 |
| Sin indicador de carga en «Solicitar» | App | Observación | 01/12/2026 |
| `POST notification` de reservaciones no migrado a Nest (huérfano) | Nest | Producción | 2026-09 |
