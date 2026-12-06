---
id: strat-api
title: Estrategia API — pruebas de endpoints Nest y Node
category: test-strategy
projects: [backend-nest, backend-node, monato, aria]
tags: [api, nest, node, jwt, curl, contrato, paridad, estrategia]
sources:
  - type: memory
    reference: mem-qa-review/tokens-nest-firmados-api-test.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
  - type: memory
    reference: mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: descubrir rutas Nest por el body del 404; dos backends
  - type: repo-doc
    reference: repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion-mejorada/SKILL.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/SKILL.md
    note: casos por API cuando el ticket es solo de backend; consumidores apiURL/apiURLNest
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: estructura de casos por endpoint (transversal, filtros, 400/401/404, aislamiento, paridad)
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [strat-api-qa-local, strat-api-comparar-endpoints, strat-code-review, strat-playwright-web]
---

# Estrategia API

Ejecutor: **API**. Probar endpoints directamente (curl, scripts Node, `fetch`) contra `api-test` (Nest desplegado de `testing/backend`), contra Node (`api-vvk`, producción) solo en lectura, o contra node/nest levantados en local sobre la base de producción con escrituras bloqueadas.

## Cuándo usarla

- El ticket es solo de backend o el endpoint aún no lo consume ningún front.
- La pantalla que lo consume sigue llamando a legacy (`environment.apiURL` = Node) y el fix está en Nest (`environment.apiURLNest`): el cambio no se ve desde la UI, se prueba por API y se deja como pregunta abierta. ‹documented · skill-plan-de-pruebas-vivook/SKILL.md›
- Migración Node → Nest: paridad de contrato ([comparar endpoints](comparar-endpoints-migracion.md); regla de veredicto en [regresión y legacy](../../00-reglas-qa/regresion-y-legacy.md)).
- Seguridad por rol y aislamiento entre condominios (token de residente vs admin, condo ajeno).
- Casos que la UI nunca encadena (forzar el API saltándose pasos): se reportan pero con menor prioridad que lo que un usuario alcanza por la UI (ver [criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Precondiciones

- Saber a qué backend y ambiente apunta cada consumidor ([ambientes](../../10-plataforma/ambientes.md), [servicios](../../10-plataforma/servicios-e-integraciones.md)). Node no tiene ambiente de test: `api-vvk` es producción.
- Usuarios de prueba y sus `UserId` / `CondoId` ([fixtures](../../60-datos-qa/fixtures-publicables.md)).
- Token válido (ver abajo) y, si hay escritura, un backend local con bloqueo de escrituras ([QA local](qa-local-node-nest-sin-escribir.md)).
- Regla de orden: lo que se pueda probar en el ambiente desplegado (api-test / test.vivook.com / crm3) sin esperar más de ~15 min por crons o colas, se prueba ahí primero; lo local queda para lo no desplegado o lento. ‹documented · decisión de la persona operadora, mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md · 2026-11-11›

## Tokens

‹historical · mem-qa-review/tokens-nest-firmados-api-test.md · 2026-12-01 (AGSVK-5862)›

- **Autorización documentada (2026-12-01):** se pueden firmar tokens de Nest, o reusar tokens viejos (no expiran), para las cuentas de prueba que indica el dev, sin pedir a la persona que inicie sesión. Ver [entornos autorizados](../../60-datos-qa/entornos-autorizados.md).
- Nest: JWT HS256 con payload `{UserId, CondoId}` firmado con `JWT_SECRET` del `.env` de nest (lo entrega el dev; nunca se versiona). `api-test` lo acepta directo como `Authorization: Bearer`, sin `login-condo`. Sin `UserIsAdmin` en el token, Nest decide el rol con la tabla `users`.
- `login-condo` con un JWT firmado también sirve en local y en api-test (AGSVK-5459, AGSVK-5792).
- Node: cabecera `app-token: <jwt>` (no Bearer). La app móvil usa tokens firmados con `JWT_SECRET_MOVIL` ([móvil](../mobile/README.md)).
- Obtener `UserId` sin acceso a la base: `GET /api/v2/user/admin-condos` (condos donde un usuario/correo es admin, con su `UserId` por condo) y `GET /api/--directorio-principal/get/residents` como admin (`UserId`, correo, vivienda, `ApmtId`, `UserIsAdmin`).
- Script de referencia de solo GET: `QA REVIEW/evidencia-AGSVK-5862/call.js` (fuera de esta base).
- Los IDs concretos de usuarios usados están en `restricted/estrategias-datos.md` (local).

## Procedimiento

1. **Inventario de endpoints** del ticket/PR: método, ruta con prefijos (`/api`, `/api/v2`, `/--modulo`), auth, DTO. Si el PR no está en `testing/*`, leerlo ([code-review](../code-review/README.md)).
2. **Verificar que la ruta existe:** en Nest, un 404 con `"Cannot GET/POST"` al final del body = no registrada; 404/403 sin ese texto = el handler responde.
3. **Casos por endpoint** (piso, tomado de la estructura de `test-plan`): happy path; cada filtro/param por separado y combinados; inválidos → 400; vacío → 200 `[]` vs inexistente → 404; sin token → 401; token de otro condo → sin fuga de datos; rol sin permiso → 403; casos límite del SQL (joins que duplican, defaults, fechas y moneda); paridad con legacy. Lo transversal (401, aislamiento) una sola vez.
4. **Lecturas primero**, en api-test con token firmado.
5. **Escrituras**: en local con precarga que bloquea o simula (ver [QA local](qa-local-node-nest-sin-escribir.md)); en api-test solo con datos de QA indicados por el dev y si el caso lo exige.
6. **Comparar contra legacy** con el mismo input y normalizando JSON (`jq -S`).
7. **Consumidores:** si hay pantalla que consume el endpoint, sumar el caso de punta a punta ([playwright-web](../playwright-web/README.md), [mobile](../mobile/README.md)).

## Cómo evitar escribir en producción

- Toda la base (test y producción) es la misma: un POST/PUT/DELETE en api-test escribe datos reales. Ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md).
- Scripts de referencia solo GET; escrituras reales solo con datos de QA y confirmación.
- Algunos GET escriben: `hello` (Node y Nest) inserta permisos faltantes en `acl_userfunciones`; el PDF de CLABEs de STP escribe CLABEs faltantes en `stp_viviendas` (AGSVK-5566). ‹historical · mem-qa-review/qa-local-node-nest-sin-escribir.md · 2026-11-19›
- No consultar la base de producción directamente (el modo automático lo bloquea): sacar datos por las rutas de la propia app.
- En Git Bash: `MSYS_NO_PATHCONV=1` (si no, `/api/...` se convierte en `C:/Program Files/Git/api/...`) y `pwd -W` para rutas de `node -r` con espacios.

## Evidencia

Tabla por endpoint con request (sin token), status y extracto del body; diff normalizado legacy vs Nest; para escrituras simuladas, el `writes.jsonl` de la precarga con cada INSERT/UPDATE/DELETE que el código habría ejecutado; HTML de correos capturados por el Mailgun falso. Formato de publicación: [evidencias y reportes](../../00-reglas-qa/evidencias-y-reportes.md).

## Límites conocidos

- Un endpoint sin consumidor solo se prueba por API: decirlo en el resultado.
- Node no tiene ambiente de test: lo de Node desplegado es producción.
- El status `200 → 201` en POST de lectura migrados a Nest es convención de NestJS pero puede romper consumidores que validan el status exacto: reportarlo, no descartarlo ([comparar endpoints](comparar-endpoints-migracion.md#diferencias-esperadas-al-migrar-a-nest)).
- Crons y colas: si tardan más de ~15 min, simular en local.

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Acceso de QA a backends locales | "QA no tiene acceso a los localhost de los proyectos. Todo se hace por GitHub" (`repo-vivook-qa-docs/.claude/skills/comparar-endpoints-migracion*/SKILL.md`, 2026-10-22) | QA levanta node/nest en local con `.env` del dev (`mem-qa-review/qa-local-node-nest-sin-escribir.md`, nov 2026) | pendiente; la skill es de otro equipo/época. Hoy se usan ambos modos. |
