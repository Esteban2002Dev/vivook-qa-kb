---
id: meta-migracion-parte-plataforma
title: Migración — parte plataforma
category: meta
projects: []
tags: [migracion, trazabilidad, plataforma]
sources:
  - type: decision
    reference: docs/migration/brief-migracion.md
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Parte plataforma

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| repo-vivook-qa-docs/CLAUDE.md | 10-plataforma/arquitectura-general.md, ambientes.md, servicios-e-integraciones.md; inbox/pendientes-de-validacion/plataforma-automatizacion-web.md; inbox/pendientes-de-validacion/plataforma-metodo-del-repo-qa.md | migrada | Superficies, backends, trampa Angular no enlazado, ambientes/preview → 10; gotchas y suite → inbox para `estrategias`; método de bug → inbox para `reglas` |
| repo-vivook-qa-docs/docs/plataforma.md | arquitectura-general.md (mapa de módulos, subvistas, xlsx), roles-y-permisos.md (perfiles, hallazgo URL directa, alta de usuarios), servicios-e-integraciones.md (sesión PHP) | migrada | Mapa de URLs completo conservado |
| repo-vivook-qa-docs/docs/vivook-endpoints.md | servicios-e-integraciones.md | migrada | Contradicción con preguntas-abiertas (tickets Nest vs Node) |
| repo-vivook-qa-docs/docs/vivook-login.md | servicios-e-integraciones.md (comportamiento), inbox/…/plataforma-automatizacion-web.md (selectores) | migrada | |
| repo-vivook-qa-docs/docs/vivook-comunicacion.md | inbox/…/plataforma-automatizacion-web.md; glosario.md (tipos de notificación, "Sin aprobar") | migrada | Material de automatización para `estrategias` |
| repo-vivook-qa-docs/docs/vivook-tickets.md | inbox/…/plataforma-automatizacion-web.md; servicios-e-integraciones.md (contradicción condo 454910) | migrada | |
| repo-vivook-qa-docs/KRONOS.md | servicios-e-integraciones.md (Supabase), glosario.md (protocolos), inbox/…/plataforma-automatizacion-web.md | migrada | Solo lo de plataforma en 10; el protocolo completo en inbox para `estrategias` |
| skill-plan-de-pruebas-vivook/referencia/plataforma.md | ambientes.md, arquitectura-general.md, servicios-e-integraciones.md, fixtures-publicables.md (tokens) | migrada | Tabla de hosts por ambiente (31/08/2026) |
| skill-plan-de-pruebas-vivook/referencia/cuentas-qa.md | fixtures-publicables.md, entornos-autorizados.md, restricted/plataforma-datos.md | migrada | Cuentas con nombre real → restricted |
| mem-qa-review/node-sin-ambiente-test.md | ambientes.md | migrada | Caso AGSVK-5738/5873/5874 queda para `reglas` (alcance acordado) |
| mem-qa-review/php-legacy-sin-ambiente-test.md | ambientes.md, entornos-autorizados.md, fixtures-publicables.md (endpoints de limpieza) | migrada | |
| mem-qa-review/crm-sin-ambiente-test.md | ambientes.md, entornos-autorizados.md | migrada | |
| mem-qa-review/cfdi-test-sin-sandbox.md | ambientes.md, entornos-autorizados.md, servicios-e-integraciones.md | consolidada | Regla funcional del dominio queda en 30-dominios/facturacion-cfdi |
| mem-qa-review/angular-es-la-referencia-actual.md | arquitectura-general.md | migrada | Decisión 11/11/2026 (documented) |
| mem-qa-review/condo-status-letras.md | glosario.md, roles-y-permisos.md, entornos-autorizados.md, fixtures-publicables.md, restricted | migrada | Cambio de regla 19/11 → 26/11 registrado como historial |
| mem-qa-review/pestanas-comparten-sesion-test.md | ambientes.md | migrada | |
| mem-qa-review/paginas-facelift-en-notion.md | servicios-e-integraciones.md, glosario.md | migrada | |
| mem-qa-review/ingenieria-requerimientos-vivook.md | servicios-e-integraciones.md, arquitectura-general.md | migrada | IDs de Notion conservados (no sensibles) |
| mem-qa-review/condo-oaxaca-city-test.md | fixtures-publicables.md, entornos-autorizados.md, ambientes.md, roles-y-permisos.md | migrada | |
| mem-qa-review/condos-prueba-admins-externos.md | entornos-autorizados.md, servicios-e-integraciones.md | migrada | Dominios de correo externos descritos genéricamente |
| mem-qa-review/residencial-toluca-condo-en-prueba.md | entornos-autorizados.md, fixtures-publicables.md, restricted | migrada | |
| mem-qa-review/syscom-chapultepec-edge.md | servicios-e-integraciones.md, entornos-autorizados.md, fixtures-publicables.md, restricted | migrada | Preferencia de navegador enlazada a 00/preferencias-del-operador |
| mem-qa-review/correo-qa-alias-y-gmail.md | fixtures-publicables.md (patrones), restricted (perfiles de Gmail sin direcciones) | migrada | Direcciones reales excluidas |
| mem-qa-review/tokens-nest-firmados-api-test.md | fixtures-publicables.md, roles-y-permisos.md, restricted | migrada | |
| mem-qa-review/no-usar-daniel-maximiliano-ramirez.md | entornos-autorizados.md (regla genérica), restricted/plataforma-datos.md (detalle) | migrada | |
| mem-qa-review/app-release-apunta-a-nest-prod.md | ambientes.md | migrada | Pasos de iptables enlazados a 50-estrategias-prueba/mobile; IP concretas omitidas (cambian) |
| mem-qa-review/flujo-test-antes-de-master.md | ambientes.md, glosario.md | migrada | La regla de veredicto queda para `reglas` |
| mem-qa-review-claude/vivook-work-context.md | arquitectura-general.md (repos, Vivook-QA), inbox/…/plataforma-automatizacion-web.md | consolidada | Rutas de carpetas personales y archivos privados no se migran |
| mem-vivook-qa/vivook-work-context.md | — | consolidada | Duplicado idéntico (mismo SHA-256) de la anterior |
| qa-review-text/Ingenieria de requerimientos/brief-ingenieria-requerimientos.md | servicios-e-integraciones.md (estructura Notion, códigos, confianza), roles-y-permisos.md (actores), arquitectura-general.md (repos/fuentes) | migrada | Instrucciones de escritura en Notion para subagentes excluidas (operativas, ya cumplidas) |
| qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md | inbox/…/plataforma-preguntas-abiertas-producto.md; arquitectura-general.md (migración); roles-y-permisos.md (huecos de permisos) | migrada | Para absorber por `dominios` |
| qa-review-text/Ingenieria de requerimientos/php-tree.txt | arquitectura-general.md (resumen del árbol) | migrada | Resumido: conteos por zona y familias de archivos; no copiado |
| qa-review-text/qa-AGSVK-5341-ids.md | fixtures-publicables.md | migrada | SQL de borrado resumido, no copiado; estado de ejecución pendiente |

## Contradicciones

| # | Tema | Versión A (fuente, fecha) | Versión B (fuente, fecha) | Registrada en | Estado |
|---|---|---|---|---|---|
| 1 | Existencia de ambiente de test | "No existe staging"; solo previews (repo-vivook-qa-docs/CLAUDE.md, 2026-10-22) | `test.vivook.com` + `api-test` sobre `testing/*` (skill plataforma 2026-11-10; memorias) | ambientes.md | pendiente |
| 2 | Tecnología de `api-vvk` | Express/Phalcon (CLAUDE.md) | `vivook2020-node`, Express (skill) | ambientes.md | pendiente |
| 3 | reCAPTCHA en test.vivook.com | Activo solo en producción (CLAUDE.md) | Sin dato para test | ambientes.md | pendiente de validación |
| 4 | Backend de creación de tickets | Nest en su totalidad (vivook-endpoints.md, captura 2026-05-09) | Angular crea por Node, ruta Nest comentada (preguntas-abiertas.md, 2026-11-12) | servicios-e-integraciones.md | pendiente |
| 5 | CondoId de Las Nuevas Vegas | 454910 "Las Nuevas Vegas - 04" (vivook-tickets.md) | 229212 (memorias, skill) | servicios-e-integraciones.md | pendiente de validación |
| 6 | Estado de NEMESIS | Suite de regresión de 132 specs (CLAUDE.md) | "🔜 Pendiente" (KRONOS.md) | inbox/…/plataforma-automatizacion-web.md | pendiente |
| 7 | `maxaptos` de 234363 | Regresarlo a 10 tras el borrado (qa-AGSVK-5341-ids.md, 31/10/2026) | Sigue en 600 (condo-oaxaca-city-test.md, 23–27/11/2026) | fixtures-publicables.md | no es contradicción de regla: el borrado no consta como ejecutado |
| 8 | UserId de Tía Meche | 1878652 (índice MEMORY.md) / "pendiente" (cuentas-qa.md, 10/11) | 1886694 desde el 10/11 tarde (condo-oaxaca-city-test.md) | fixtures-publicables.md | resuelta por fecha (la más reciente), ambas registradas |
| 9 | Regla de `D` en el login | `D` mostraba modal (regla del 19/11/2026) | `D` nunca aparece (26/11/2026) | roles-y-permisos.md | resuelta por la fuente (la nueva reemplaza a la vieja) |
| 10 | Rutas `Configuracion/` y `CondoAdmin/` | Usadas en el mapa de módulos (docs/plataforma.md) | No aparecen en php-tree.txt | arquitectura-general.md | pendiente de validación |

## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)

| Tipo | Fuente | Tratamiento |
|---|---|---|
| Correo corporativo del líder de QA y su patrón de alias | cuentas-qa.md, correo-qa-alias-y-gmail.md | Sustituido por `<buzón del operador>+qa<ticket>@<dominio corporativo>` |
| Correo Gmail personal y su variante con puntos | correo-qa-alias-y-gmail.md | Excluido; solo se describe la técnica |
| Correos de usuarios desechables y de la cuenta de CI | cuentas-qa.md, vivook-work-context.md | Excluidos |
| Correo y nombre de una persona real (residente de Hogsmeade) | no-usar-daniel-maximiliano-ramirez.md | Correo excluido; nombre, vivienda y clave STP solo en restricted |
| Dominios de correo de administradores externos | condos-prueba-admins-externos.md | Descritos como "correos externos" |
| Nombres + UserId de personas reales (admin del operador, colega de facturación, cuentas de Hogsmeade/Maqcondo/Chapultepec) | cuentas-qa.md, residencial-toluca…, tokens-nest…, syscom… | Solo en restricted |
| RFC de emisores de CFDI | cuentas-qa.md, cfdi-test-sin-sandbox.md | Solo en restricted |
| Dígitos de la cuenta bancaria de prueba | cuentas-qa.md | Omitidos (solo ID y "BBVA TEST") |
| Clave de rastreo de un pago STP real | no-usar-daniel-maximiliano-ramirez.md | Solo en restricted |
| Ruta del archivo con `JWT_SECRET` | tokens-nest-firmados-api-test.md | Solo en restricted (sin valor) |
| Mención de contraseña compartida entre cuentas | condo-status-letras.md | Excluida (ni valor ni cuenta de origen) |
| IP de api-nst y api-test | app-release-apunta-a-nest-prod.md | Omitidas (cambian; se resuelven en el momento) |
| Rutas de archivos personales (contrato, recovery codes) | vivook-work-context.md | Excluidas |

## Pendientes de validación

- Si el borrado SQL de los registros de AGSVK-5341 se ejecutó (fixtures-publicables.md).
- reCAPTCHA en `test.vivook.com`.
- Condo 454910 vs 229212.
- Backend vigente de creación de tickets.
- Ubicación de `Configuracion/` y `CondoAdmin/` del PHP (no están en el árbol).
- Nivel de autorización de 234824, 226033, 223385 y 10567 (deducido).
- Si `test.vivook.com` y `api-nst` comparten secreto de firma (deducido).
- Material en inbox: `plataforma-automatizacion-web.md` (para `estrategias`), `plataforma-metodo-del-repo-qa.md` (para `reglas`), `plataforma-preguntas-abiertas-producto.md` (para `dominios`; dominios sugeridos sin carpeta: bancos-conciliacion, presupuesto-fondos, estados-de-cuenta, morosidad, comunicacion).

## Documentos creados (id → archivo)

| id | Archivo |
|---|---|
| plat-arquitectura-general | 10-plataforma/arquitectura-general.md |
| plat-ambientes | 10-plataforma/ambientes.md |
| plat-servicios-e-integraciones | 10-plataforma/servicios-e-integraciones.md |
| plat-roles-y-permisos | 10-plataforma/roles-y-permisos.md |
| plat-glosario | 10-plataforma/glosario.md |
| data-entornos-autorizados | 60-datos-qa/entornos-autorizados.md |
| data-fixtures-publicables | 60-datos-qa/fixtures-publicables.md |
| data-plataforma-datos-restringidos | restricted/plataforma-datos.md (no versionado) |
| inbox-plataforma-automatizacion-web | inbox/pendientes-de-validacion/plataforma-automatizacion-web.md |
| inbox-plataforma-metodo-del-repo-qa | inbox/pendientes-de-validacion/plataforma-metodo-del-repo-qa.md |
| inbox-plataforma-preguntas-abiertas-producto | inbox/pendientes-de-validacion/plataforma-preguntas-abiertas-producto.md |
| meta-migracion-parte-plataforma | docs/migration/parts/plataforma.md |
