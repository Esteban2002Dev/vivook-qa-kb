---
id: meta-migration-report
title: Reporte de la migración inicial (2026-12-06)
category: meta
projects: []
tags: [migracion, reporte]
sources:
  - type: decision
    reference: docs/migration/parts (9 partes) y source-manifest.json del respaldo
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Reporte de migración

Migración del 2026-12-06, hecha en local, con lectura del respaldo y sin modificar fuentes originales, skills instaladas, Auto-QA ni repos de Vivook. No se hizo ningún commit ni publicación.

## Cifras

| Concepto | Cantidad |
|---|---|
| Fuentes inventariadas (con SHA-256) | **406** archivos de texto/PDF en 12 raíces |
| Con destino (migrada o consolidada) | **360** |
| Excluidas con motivo | **46** |
| Sin trazabilidad | **0** |
| Memorias de agente procesadas | **82** archivos: 78 memorias + 4 índices `MEMORY.md` (74 de QA REVIEW, 3 + 3 de Vivook-QA/QA-REVIEW-Claude, 2 de vivook-nest-api) |
| Documentos generados con metadatos | 88 (7 reglas, 5 plataforma, 12 proyectos, 17 dominios, 15 épicas/registro, 15 estrategias, 2 datos QA, 8 meta, 7 inbox) + 3 skills + `AGENTS.md`/`CLAUDE.md`/`README.md` |
| Confianza de los documentos | 59 `historical`, 28 `documented`, 1 `pending-validation`; ninguno `verified-*` a nivel documento (las verificaciones con evidencia van marcadas en línea) |
| Estado | 64 `current`, 12 `conflict`, 9 `requires-validation`, 3 `historical` |

Desglose por fuente en [source-inventory.md](source-inventory.md); destino de cada archivo en [source-to-knowledge-map.md](source-to-knowledge-map.md); detalle por parte (contradicciones, exclusiones, pendientes) en `parts/`.

## Cómo se procesó cada tipo de fuente

| Tipo | Tratamiento |
|---|---|
| Memorias de agente (82) | Reescritas como documentación estructurada en 00/10/20/30/50/60 con fuente y confianza; ninguna copiada literal |
| Skills (13 archivos) | Proceso portado a `skills/`; `referencia/` repartida en capas (reglas, plataforma, dominio, datos); lo propio de la épica 5154 a `40-epicas/agsvk-5154-…` |
| Docs del repo Vivook-QA (22) | Plataforma, reglas, estrategias Playwright/protocolos; hallazgos abiertos a dominios e inbox |
| Docs de Auto-QA (8) | 4 en `docs/auto-qa-integration.md`; 4 excluidos (operativa propia de Auto-QA) |
| Planes y resultados por ticket (≈230 de QA REVIEW) | Resumidos en `40-epicas/registro-de-tickets/` (123 tickets: veredicto, fechas, dominio, fuentes). El conocimiento durable que traen quedó en `inbox/pendientes-de-validacion/historial-*.md` **sin integrar** a las capas: requiere revisión humana |
| PDF (4) | Leídos e integrados en dominios (control de ingresos, tickets, Aria) |
| Evidencia cruda en texto (42) | Excluida: logs, dumps y salidas de scripts; referenciada desde el registro |

## Fuentes descartadas y motivo

| Grupo | Cantidad | Motivo |
|---|---|---|
| Evidencia cruda de QA REVIEW (dumps de API, logcat, salidas de jest/arnés, html de correos) | 42 | No es conocimiento; queda referenciada desde el registro de tickets. Varias contienen datos sensibles |
| Docs operativos de Auto-QA (`jira-webhooks`, `pull-request-detection`, `use-comand`, `qa-auditor.md`) | 4 | Viven en el repo de Auto-QA; no describen Vivook |
| Fuera del inventario, sin abrir | — | `Documentation/` (contrato personal), `github-recovery-codes.txt` (secreto), evidencia binaria de QA REVIEW (≈213 png, 166 jpg, 203 html, 76 json…), código de repos de Vivook |

## Duplicados consolidados

- `qa-workspace-folder.md`, `vivook-work-context.md` y `MEMORY.md` de `mem-qa-review-claude` y `mem-vivook-qa`: idénticos byte a byte (mismo SHA-256); un solo destino.
- `migraciones-replican-legacy.md` + `migracion-paridad-legacy.md` → `00-reglas-qa/regresion-y-legacy.md`.
- Planes + resultados + retests del mismo ticket → una fila del registro.
- Reglas repetidas entre `reglas-qa.md` de la skill, `PLAYBOOK.md` y memorias → una sola regla en `00-reglas-qa/` con todas sus fuentes.
- Solapamiento técnico detectado entre `20-proyectos/*/` (cómo levantar local, herramientas de navegador, emulador) y `50-estrategias-prueba/*` (procedimiento): quedaron con enlaces cruzados; **pendiente** decidir si se fusionan.

## Conflictos identificados

Se registraron **58** contradicciones (54 en las tablas de las partes y 4 en la tabla del inbox de historial-b) (ninguna resuelta en silencio). Las de mayor impacto:

| Tema | Versión A | Versión B | Dónde |
|---|---|---|---|
| Publicar en Jira | Repo Vivook-QA: no publicar sin aprobación | Memoria: publicar el plan y ejecutar en automático | `parts/reglas.md` (F1/X1) |
| Correos de QA | Ninguno | Los que solo llegan al operador, sí | `parts/reglas.md` (X3) |
| Prefijo de datos de prueba | `[PRUEBA QA]` | `QA AGSVK-XXXX` | `parts/reglas.md` (X2) |
| Existencia de staging | Doc del repo: "no existe staging" | `test.vivook.com` + `api-test` en uso | `parts/plataforma.md`, `parts/estrategias.md` |
| Backend de tickets | Se crean por Nest (mayo) | Se crean por Node (12/11) | `parts/plataforma.md` |
| ID de Las Nuevas Vegas | 454910 | 229212 | `parts/plataforma.md` |
| `maxaptos` del condo 234363 | 10 (planes 5451/5516) | 600 (resultados 5516, CRM) | `parts/historial-b.md` |
| Límite de OTP por IP | Cuenta llamadas rechazadas (5609/5612) | No las cuenta (5802) | `parts/historial-c.md` |
| Vigencia del código OTP | 10 min (ticket) | 5 min (implementación) | `parts/historial-c.md` |
| Respuesta al doble timbrado | Ticket pide 409 | PR responde 200 con `success:false` | `parts/historial-a.md` |
| Impresión "M.N" en Oaxaca | Ya no imprime (19/11) | `poliza-nest.pdf` del 30/11 sí imprime | `30-dominios/control-egresos/impresos-y-exportables.md` |
| "Usar siempre Playwright" | Repo Vivook-QA | Uso del navegador con la sesión del operador | `parts/estrategias.md` |
| Correos reales en protocolos | Bola de Nieve y alta de usuarios envían | Regla de no enviar correos | `parts/estrategias.md` |
| `QA_JIRA_REQUIRE_APPROVAL` | Sin uso (nota 29/10) | Respetado (doc actual) | `parts/orquestador.md` |

12 documentos quedaron con `status: conflict` (lista en `kb-manifest.json`).

## Información sensible excluida

Nada de lo siguiente se copió a archivos versionados (tipo de dato; los valores no aparecen en ningún reporte):

- Secretos: contraseña compartida de cuentas QA, tokens de servicio, secretos JWT y token de panel-cfdi (solo se menciona que existen y dónde buscar su rotación, sin ruta en versionados), URLs prefirmadas de S3, URL de Supabase, túnel ngrok.
- Personas: nombres, correos y teléfonos de residentes, administradores, colegas y del operador (sustituidos por rol); el residente excluido de pruebas y su pago STP; credenciales impresas en logcat; UserIds de personas.
- Financiero/fiscal: CLABEs (también parciales y de prueba), RFC y razón social de emisores, UUID de un CFDI real, montos ligados a condominios reales, saldo de una vivienda.
- Infraestructura: IPs de QA y de oficina, URL de un preview.

Los datos operativos que los agentes sí pueden necesitar (IDs y nombres de personas reales, RFC, clave STP, rutas de secretos) quedaron en `restricted/*.md`, ignorado por git. 34 fuentes contienen patrones sensibles según el escaneo (columna *Sensibilidad* del inventario). `scripts/scan_secrets.py` sobre la base: **0 coincidencias** (2 IDs públicos de Meta Pixel marcados como falso positivo).

## Pendiente de validación

- **Inbox (7 archivos):** conocimiento durable de 123 tickets (`historial-*.md`), hallazgos del framework Vivook-QA, método de decisión de bugs del repo (`plataforma-metodo-del-repo-qa.md`, llegó después de cerrar la parte de reglas) y preguntas abiertas a producto. Ninguno es canónico hasta su revisión.
- **Dominios propuestos sin crear** (sin material suficiente o a decidir): bancos-conciliacion, presupuesto, estados-de-cuenta, morosidad, comunicacion/correos-notificaciones, onboarding-trial, crm-oportunidades, sesion-y-seguridad-app/autenticacion-login, marketing-atribucion.
- **Datos por confirmar:** nivel de autorización de 4 condos deducido; si el Nest de test y prod comparten secreto de firma; reCAPTCHA en test; limpieza de datos de AGSVK-5341 y `maxaptos`; Pixel ID de Vivook; papel de `testrn79`; a qué backend llama Aria; vigencia de hallazgos de Aria (13/10) y Control de Ingresos (05/10).
- Cada parte lista sus pendientes en `parts/<parte>.md` (58 contradicciones, 47 pendientes en total).

## Conocimiento que no se pudo migrar

| Fuente | Por qué | Siguiente paso |
|---|---|---|
| `vivook_work/Seguimiento clientes/` | Incidentes de clientes con datos de clientes; no se abrió sin autorización | Decidir si se procesa y con qué anonimización |
| `vivook_work/Development/DDBB/` (CRM VIVOOK, QUERIES) | Consultas SQL; posible conocimiento de esquema, posible dato real | Revisar con cuidado y extraer solo esquema |
| `vivook_work/Development/postman_config - api publica/` | Colección Postman; puede contener tokens | Revisar y extraer solo endpoints |
| AGSVK-5642 y AGSVK-5858 (casos de comparación) | No hay archivos propios en QA REVIEW; solo menciones en memorias y tickets vecinos | Se usaron tickets cercanos (móvil: 5631/5633/5824/5854; permisos: 5698/5702/5724/5725/5833) |
| Proyecto `vivook-api-publica` | Sin material más allá del nombre | Documentar cuando haya fuente |
| Cómo levantar PHP legacy en local | Ninguna fuente lo documenta | — |

## Casos de comparación

`scripts/resolve_context.py` sobre los tres tickets pedidos (solo lectura):

| Ticket | Seleccionó | Observación |
|---|---|---|
| AGSVK-5447 (CFDI, Node/Nest/legacy) | reglas, ambientes, `proj-backend-nest`, `proj-backend-node`, `proj-legacy-php-mithril`, `dom-facturacion-cfdi`, registro 0000-5449, estrategias api/code-review | El dominio CFDI conserva lo verificado en código del plan manual (`getInvoiceForTimbrado` sin filtro por condo, `timbrarall` vs `timbrarmarcadas`, webapp vs legacy, correo y webhooks tras timbrar). Ruido: `proj-crm` entra por la palabra "legacy" |
| AGSVK-5642 (móvil, guardias) | `proj-mobile`, `proj-mobile-emulador-y-builds`, `dom-accesos`, `dom-supervisor-recorridos`, `strat-mobile`, registro 5600-9999 | Sin fuentes propias del ticket |
| AGSVK-5858 (permisos, PR, regresión) | `plat-roles-y-permisos`, `proj-web-angular`, `proj-backend-nest`, dominios con permisos, estrategias api/code-review/playwright | Sin fuentes propias del ticket |

## Prueba aislada de la skill `plan-de-pruebas` (AGSVK-5447)

Un agente siguió `skills/plan-de-pruebas/SKILL.md` solo con la base (sin Jira ni GitHub) y después comparó su plan con el plan manual del 29/10.

| Aspecto | Resultado |
|---|---|
| Reglas | Respetó Lee/Escribe en todos los casos, ejecutores correctos, no afirmó ejecución; recuperó "no timbrar CFDI reales" y el condo sin timbres para negativos |
| Recuperado desde la base | concurrencia, cancelado con UUID, 409 vs 200, excepción de legacy |
| A medias | `timbrarmarcadas` vs `timbrarall` (la base describe el estado posterior al fix); webapp que timbra con legacy (la base registra ambos datos) |
| No recuperado | `getInvoiceForTimbrado` sin filtro por condo antes del fix: está solo en `inbox/…/historial-0000-5449.md` §1.1, todavía sin promover al dominio |
| Fallas de la skill o la base (corregidas) | ruta de plantilla equivocada → ahora `50-estrategias-prueba/manual/plan-de-pruebas-ticket.md`; `fixtures-publicables` no se seleccionaba; `proj-crm` entraba por la palabra "legacy" (los proyectos ahora solo se eligen por `keywords`); sin instrucción para `status: conflict` ni para trabajar sin Jira/GitHub; el inbox no se podía usar como pista (ahora `inboxHints` y `grep` citado como `pending-validation`) |
| Pendiente | promover al dominio CFDI el estado previo al fix (§1.1 del inbox) tras revisión humana; nombres cortos ambiguos de repo (`nest` coincide con `vivook-nest-api` y `crm-nest`) se reportan como faltantes: usar el nombre completo |
