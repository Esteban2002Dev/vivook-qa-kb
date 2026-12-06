---
id: plat-glosario
title: Glosario de Vivook para QA
category: platform
projects: []
tags: [glosario, terminos, condo-status, facelift]
sources:
  - type: memory
    reference: mem-qa-review/condo-status-letras.md
  - type: memory
    reference: mem-qa-review/paginas-facelift-en-notion.md
  - type: memory
    reference: mem-qa-review/flujo-test-antes-de-master.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/KRONOS.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/vivook-comunicacion.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/brief-ingenieria-requerimientos.md
  - type: qa-review
    reference: qa-review-text/qa-AGSVK-5341-ids.md
documented_at: 2026-11-26
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [plat-arquitectura-general, plat-ambientes, plat-roles-y-permisos]
---

# Glosario

## CondoStatus

Campo `condo.CondoStatus` ‹historical · mem-qa-review/condo-status-letras.md · 2026-11-26›:

| Letra | Significado | Nota |
|---|---|---|
| `S` | Suscrito | Estado normal de un cliente activo |
| `P` | Prueba | Vencida si `endsubscription` ya pasó ("Fin de prueba" en el CRM) |
| `X` | Suspendido por pago | |
| `C` | Cancelado | |
| `D` | Lost (perdido) en el CRM | Status "Lost" con "Motivo de la pérdida" obligatorio; nunca aparece en el login |
| `PD`, `PT` | Viejos, sin uso | 6 condos |

Se cambia en el CRM legacy, "Editar Condominio" (`crm.vivook.com/Sales/ViewCondo_maint.php?CondoId=…&IdOppty=…`). Efecto en el login: [roles-y-permisos.md](roles-y-permisos.md#acceso-según-el-estatus-del-condominio).

## Términos de producto

| Término | Significado |
|---|---|
| Condominio / condo (`CondoId`) | Cliente de Vivook; unidad de aislamiento de datos |
| Vivienda / apartamento (`ApmtId`, `AptId`) | Unidad dentro del condo; tiene contactos (principal y otros) |
| Sección / torre (`TorreId`) | Agrupador de viviendas. Hay secciones del sistema (p. ej. Vigilantes, Empleados) |
| `maxaptos` / Máx de Unidades | Límite de viviendas del plan del condo (en el CRM, "Editar Condominio") |
| Residente, contacto principal | Usuario ligado a una vivienda; el principal recibe ciertos envíos (ver `EnvioEdos`) |
| `EnvioEdos` | A quién se envía el estado de cuenta: `P` = solo principal (PHP), `T` = todos (Nest/Angular) |
| Adeudo / cuota / recargo (penalidad) | Cargos a una vivienda; recargo = cargo por mora |
| Ingreso / pago / aplicar | Pago registrado y su aplicación contra adeudos |
| Egreso, CxP | Gasto del condo; cuenta por pagar a proveedor |
| Fondo (Ordinario, Extraordinario, Reserva) | Bolsas contables del condo |
| Clasificación presupuestal / concepto | Partida del presupuesto (EgOrd, EgExtr…) |
| Fecha de corte / fecha de cierre | Fecha hasta la que el periodo contable queda cerrado |
| Estado de cuenta (EDC), aviso de cobro, aviso de pago | Documentos enviados a residentes |
| Convenio de pago, morosos | Morosidad y acuerdos de pago |
| CFDI, timbrar, timbres | Factura electrónica mexicana; timbrar = certificarla ante el SAT; los timbres se compran |
| STP, CLABE, CEP | Cobro por SPEI con CLABE por vivienda; CEP = comprobante electrónico de pago |
| Syscom / GoCheck | Integración de control de accesos vehicular con RFID |
| Bitácora | Registro de accesos, paquetería o movimientos |
| Recorridos del Supervisor | Rondas con actividades y fotos registradas en la app |
| Ticket / solicitud / tarea | Solicitud de residente o tarea interna (`--tareas`) |
| Post / sección de comunicación | Publicación en el muro del condo; una sección puede requerir aprobación ("Sin aprobar") |
| Tipo de notificación de post | Normal, Urgente, No enviar; tono del correo: Formal, Amigable, Urgente |
| Panel del administrador / del empleado | Pantallas de inicio por rol |
| Facelift | Rediseño visual de una pantalla migrada a Angular; sus revisiones viven en páginas Notion "<módulo> - Facelift" con subpágina "UI/UX Facelift" |
| ARIA | Asistente de WhatsApp para residentes (`asistente.vivook.com`) |
| crm3 | CRM interno actual (crm-angular + crm-nest); `crm.vivook.com` es el CRM legacy PHP |
| Oportunidad (opp, `IdOppty`) | Registro de venta en el CRM |
| Baja lógica (`del-user`, `del-apt`) | Marca de inactivo; varias no tienen endpoint para revertir |
| `UserEstatus` / estatus de vivienda `I`/`A` | Inactivo / activo |

## Términos técnicos y de proceso

| Término | Significado |
|---|---|
| Superficie | Cada frontend que convive: Angular, Mithril, PHP, app, CRM, ARIA, sitio |
| Legacy | PHP, Mithril y Node (`api-vvk`); Angular + Nest son el destino de la migración |
| Paridad | Criterio de una migración: comportarse como el legacy (ver [../00-reglas-qa/regresion-y-legacy.md](../00-reglas-qa/regresion-y-legacy.md)) |
| test.vivook.com | Ambiente de test de Angular + Nest (ramas `testing/*`), con BD de producción |
| `testing/frontend`, `testing/backend` | Ramas desplegadas en test; el PR a `master` va después de QA |
| Preview de PR | Despliegue efímero de `vivook-angular` en Firebase por PR |
| `apiURL` / `apiURLNest` | Variables de entorno de Angular: backend Node / backend Nest |
| `JWT_TOKEN`, `vvk:token`, `VVK_DATA` | Claves de sesión en `localStorage` |
| `testCondos` | Lista en Angular de condos de prueba que no saltan a PHP en Presupuestos y Morosos |
| `[PRUEBA QA]` | Prefijo para datos escritos por la suite Playwright |
| KRONOS, GODIN, NEMESIS, Maullido Feroz, Juego de Gemelas, Bola de Nieve | Protocolos de la suite `Vivook-QA` (scout, análisis de reglas, regresión, vigilancia de contratos, diff entre ambientes, datos a escala). Ver [../50-estrategias-prueba/playwright-web/README.md](../50-estrategias-prueba/playwright-web/README.md) |
| RN-/RF-/RNF-`<MOD>`-NNN | Códigos de reglas y requerimientos de la ingeniería de requerimientos |
| AGSVK-NNNN | Clave de ticket en Jira |
