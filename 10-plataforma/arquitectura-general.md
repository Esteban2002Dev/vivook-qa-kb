---
id: plat-arquitectura-general
title: Arquitectura general de Vivook (superficies, backends, repos y mapa de módulos)
category: platform
projects: []
tags: [arquitectura, superficies, backends, repos, mapa-de-modulos, migracion, legacy]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: tres superficies, dos backends, trampa de pantallas Angular no enlazadas
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/plataforma.md
    note: mapa de URLs por módulo (76 módulos, 66 alcanzados), subvistas, discrepancias con FrameWork.xlsx (2026-09-11)
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: superficies completas, repos de AGS-Vivook, clones locales
  - type: memory
    reference: mem-qa-review/angular-es-la-referencia-actual.md
  - type: memory
    reference: mem-qa-review-claude/vivook-work-context.md
    note: idéntica a mem-vivook-qa/vivook-work-context.md
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/php-tree.txt
    note: árbol del repo vivook-php, resumido
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md
    note: estado de migración por módulo (12/11/2026)
documented_at: 2026-11-12
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [plat-ambientes, plat-servicios-e-integraciones, plat-roles-y-permisos, plat-glosario]
---

# Arquitectura general de Vivook

Vivook es un SaaS de administración de condominios (México y LatAm). **No es una app sino varias superficies** que conviven en producción sobre una misma base de datos, en plena migración de legacy (PHP → Mithril → Angular; Node → Nest). Saber qué superficie y qué backend se está probando decide si algo es bug o falso positivo.

## Superficies

| Superficie | URL / paquete | Tecnología | Usuarios | Proyecto en esta base |
|---|---|---|---|---|
| Webapp nueva | `webapp.vivook.com/2025/...` (en test: `test.vivook.com/...`) | Angular (Material, ag-Grid, TinyMCE, Quill) | Administrador, residente, empleado | [web-angular](../20-proyectos/web-angular/README.md) |
| Legacy intermedia | `webapp.vivook.com/vvk-2020/index.html#!/...` y `financiero.html#!/...` | Mithril SPA | Administrador | [legacy-php-mithril](../20-proyectos/legacy-php-mithril/README.md) |
| Legacy vieja | `webapp.vivook.com/Accounting/*.php`, `/Configuracion/*.php`, `/CondoAdmin/*` | PHP con sesión propia | Administrador | [legacy-php-mithril](../20-proyectos/legacy-php-mithril/README.md) |
| App móvil | `com.vivook` (Android/iOS) | React Native | Residente, vigilante, administrador, supervisor | [mobile](../20-proyectos/mobile/README.md) |
| CRM interno | crm3 (y `crm.vivook.com` legacy PHP) | `crm-angular` + `crm-nest` | Equipo Vivook (ventas, soporte) | [crm](../20-proyectos/crm/README.md) |
| WhatsApp residentes (ARIA) | `asistente.vivook.com` | `vivook-whatsapp` (Nest + Angular) | Residentes, staff | [aria](../20-proyectos/aria/README.md) |
| Sitio y registro | `www.vivook.com` | `vivook-web` | Prospectos (trial, demo) | [marketing-seo](../20-proyectos/marketing-seo/README.md) |

## Backends

| Host | Qué es | Proyecto |
|---|---|---|
| `api-vvk.vivook.com` | Legacy Node (`vivook2020-node`, Express). Mismo host en test y producción | [backend-node](../20-proyectos/backend-node/README.md) |
| `api-test.vivook.com` | Nest de **test** (rama `testing/backend`) | [backend-nest](../20-proyectos/backend-nest/README.md) |
| `api-nst.vivook.com` | Nest de **producción**, destino de la migración; JWT `Authorization: Bearer` | [backend-nest](../20-proyectos/backend-nest/README.md) |
| `vivook-api-publica` | API pública para integraciones (colección Postman en `Development`) | — |
| `uploads.vivook.com` | S3: imágenes y adjuntos con URL firmada de corta duración | — |

Qué backend usa cada superficie en cada ambiente: [ambientes.md](ambientes.md).

## Repos (org de GitHub `AGS-Vivook`)

| Repo | Contenido | Notas |
|---|---|---|
| `vivook-angular` | Webapp nueva | Único con preview por PR (Firebase Hosting). `environment.apiURL` = Node; `apiURLNest` = Nest. Rutas en `app.routing.ts` y `views/**/**.routing.ts` |
| `vivook-nest-api` | Backend Nest | Módulos en `src/<módulo>/` (controllers, services, DTOs, constants) |
| `vivook2020-node` | Backend legacy | Referencia para paridad; routers en `app/`, `financiero/` |
| `vivook-mas` | Webapp Mithril | `src/` (financiero, comunicacion, configuracion, panelControl, control-infantes, personal-domestico, pase-temporal, invitacion, servicios, notificaciones); `screens.js` lista pantallas |
| `vivook-php` | Legacy PHP | Reglas en `<Pantalla>_events.php` (OnValidate, BeforeInsert…). Resumen del árbol abajo |
| `mobile-canvas`, `testrn79` | App React Native | Config de hosts en `app/config/axios.tsx` |
| `crm-nest`, `crm-angular` | CRM interno (crm3) | |
| `vivook-whatsapp` | Canal de WhatsApp (ARIA) | |
| `vivook-web` | Sitio público y registro | |
| `vivook-api-publica` | API pública | |
| `Vivook-QA` | Suite Playwright y protocolos de QA | Ver [../50-estrategias-prueba/playwright-web/README.md](../50-estrategias-prueba/playwright-web/README.md) |

Clones locales en la PC de QA (`Development/Repositories/`): `vivook-angular`, `vivook-nest-api`, `vivook2020-node`, `vivook-api-publica`, `vivook-whatsapp`, `Vivook-QA` ‹historical · skill plataforma · 2026-11-10›. **No** clonados: móviles, CRM, `vivook-mas`, `vivook-php` (se leen con `gh`). Los clones pueden estar desactualizados respecto a `testing/*`: revisar la fecha del último commit antes de concluir.

## Qué superficie es "la referencia"

- **Angular es el comportamiento vigente.** Cuando PHP/Mithril y Angular difieren, la regla actual es la de Angular; las diferencias del legacy se anotan como "comportamiento legacy". Si una función solo existe en PHP o Mithril, ahí manda el legacy ‹documented · decisión de Esteban 11/11/2026 · mem-qa-review/angular-es-la-referencia-actual.md›.
- En una **migración hacia** Angular/Nest la paridad se mide contra el legacy; la regla de paridad está en [../00-reglas-qa/regresion-y-legacy.md](../00-reglas-qa/regresion-y-legacy.md).

### Trampa: Angular desplegado ≠ Angular enlazado

Que un módulo exista en Angular no significa que sea el que abre el menú. Varias pantallas Angular están desplegadas pero no enlazadas; el menú sigue abriendo Mithril. Caso registrado: Estado de Cuenta — se auditó `/2025/condominio/estado-cuenta-nuevo` creyendo que era producción, cuando el menú abría `vvk-2020/index.html#!/estado-cta?apptoId=&anyo=` (otro backend, sin la columna comparada). **Antes de comparar contra "producción", confirmar qué superficie abre el menú de verdad.** ‹historical · repo-vivook-qa-docs/CLAUDE.md›

## Mapa de módulos por superficie

Fuente: recorrido automatizado de 76 módulos (66 alcanzados) más correcciones posteriores, en el condominio de referencia de la suite ‹historical · repo-vivook-qa-docs/docs/plataforma.md, discrepancias fechadas 2026-09-11›. Bases: Angular `https://webapp.vivook.com/2025`, Mithril `https://webapp.vivook.com/vvk-2020/`, PHP `https://webapp.vivook.com/`. El estado de migración cambia rápido: tratar esta tabla como punto de partida y confirmar en el menú.

### Movimientos financieros

| Módulo | FW | Ruta |
|---|---|---|
| Capturar Pagos — Individuales / Aplicar Descuento | PHP | `/Accounting/AplicarDescSelect.php` |
| Control de Ingresos | Mithril | `financiero.html#!/control-ingresos` |
| Reporte Detallado Ingresos | Angular | `/condominio/panel-financiero/ver-reporte?Clave=DetIng` |
| Comprobantes de Pago | Mithril | `index.html#!/comprobantes-de-pago` |
| Control de Descuentos | PHP | `/Accounting/Descuentos.php` |
| Generar Cuotas y Adeudos | PHP | `/Accounting/Adeudos.php` |
| Adeudos Recurrentes | PHP | `/Accounting/PagosRecurrentes.php` |
| Editar Adeudos | PHP | `/Accounting/AdeudosListaEditar.php` |
| Control de Cobranza | Mithril | `financiero.html#!/control-cobranza` |
| Generar Recargos | PHP | Form embebido en `/condominio/panel-del-administrador` |
| Recargos Automáticos | Mithril | `financiero.html#!/automatic/penalties` |
| Estado de Cuenta Masivo | Angular | `/condominio/financiero/estado-cuenta-masivo` |
| Captura de Egresos | PHP | Form embebido en el panel |
| Control de Egresos | PHP | `/Accounting/EgresosGrid.php` |
| Reporte Detallado Egresos | Angular | `/condominio/panel-financiero/ver-reporte?Clave=DetEg` |
| Capturar CxP | PHP | `/Accounting/CxPNuevo.php` |
| Control de Cuentas por Pagar | PHP | `/Accounting/CxPGrid.php` |
| Reporte Detallado CxP | PHP | `/Accounting/ReporteCxP.php` |
| Antigüedad de Compras | Angular | `/condominio/financiero/compras-antiguedad` |

### Control gerencial

| Módulo | FW | Ruta |
|---|---|---|
| Conciliación | Mithril | `financiero.html#!/conciliaciones` |
| Resumen / Estado de Cuenta de Fondos | Angular | `/condominio/historial/fondos` (mismo path, distintas tabs) |
| Presupuesto | PHP | `/Accounting/PresupuestosCompleto.php` |
| Consolidado | Angular | `/condominio/panel-financiero/ver-reporte?Clave=IngEg` |
| Liquidación Anual | Angular | `/condominio/control-gerencial/reportes/liquidacion-anual` |
| Resumen Financiero | PHP | `/Accounting/ResumenFinanciero.php` |
| Antigüedad de Adeudos | Angular | `/condominio/financiero/adeudo-antiguedad` |
| Cuentas por Cobrar | Angular+PHP | `/condominio/control-gerencial/reportes/cuentas-por-cobrar` |
| Adeudos y Recargos | Mithril (ver discrepancias) | `financiero.html#!/adeudos-recargos` |
| Morosos | Angular | `/condominio/panel-financiero/ver-reporte?Clave=Morosos` |
| Activos Fijos (Inventario) | Mithril | `financiero.html#!/inventario` |
| Facturación Electrónica | Angular | `/condominio/control-gerencial/modulos-adicionales/facturacion-vivook/facturacion-electronica` |
| Control de Accesos — Config / Bitácora | Angular | `/condominio/control-gerencial/modulos-adicionales/control-accesos/configuracion` · `.../bitacora` |
| Paquetería — Config / Bitácora | Angular | `/condominio/control-gerencial/modulos-adicionales/paqueteria/configuracion` · `.../bitacora` |
| Cuentas Contables | Mithril | `financiero.html#!/conta-config` (config) · `#!/contabilidad` (pólizas) |
| API Pública | Angular | `/condominio/panel-del-administrador/api-publica` |
| Listado de Tickets | Angular | `/condominio/comunicacion/tickets-administrador/<condoId>` |
| Recorridos del Supervisor | Angular | `/condominio/recorridos-supervisor` |
| Estado de Cuenta individual | Angular (no enlazada en el menú al 2026-09-11) | `/condominio/estado-cuenta-nuevo?type=annual&year=&apartmentId=` |

### Configuración

| Módulo | FW | Ruta |
|---|---|---|
| Datos Generales | Angular | `/condominio/panel-del-administrador/datos-generales` |
| Datos Financieros (configuración) | Angular | `/condominio/panel-del-administrador/datos-financieros` |
| — Cheques / Firma | PHP | `/Accounting/Cheques.php` · `/Accounting/Avisos_maint.php` |
| Encabezado y Página Pública | Angular | `/condominio/panel-del-administrador/configuracion-pagina-publica` |
| Configuración de Blogs | Angular | `/condominio/configuracion/listado-blogs` |
| Permisos y Roles | PHP | `/Configuracion/GruposUsuarios.php` |
| Invitar a Residentes | Mithril | `financiero.html#!/envio-invitaciones` |
| Establecer Presupuesto | PHP | `/Accounting/PresupuestoDesglose.php` |
| Boletín / Aviso de Privacidad / Respaldo Excel | Angular | Tabs de `/condominio/panel-del-administrador` |
| Google Sheets | Mithril | `financiero.html#!/formulas/google/sheets` |
| Directorio — Residentes / Empleados / Proveedores / Vehicular | Mithril | `financiero.html#!/directorio-principal` · `directorio-empleados` · `directorio-proveedores` · `directorio-vehiculos` |
| Amenidades | Mithril | `financiero.html#!/directorio-instalaciones` |
| Cuentas de Caja y Bancos | Angular | `/condominio/historial/cuentas-caja-bancos` |
| Verificar Email / Historial | Angular | `/condominio/historial/verificar-email` |
| Avisos y Recibos Enviados | PHP | `/Configuracion/MailsEstatusNew.php` |
| Bitácora de Movimientos | PHP | `/CondoAdmin/historial.php?URL=...&dominio=webapp.vivook.com` (link en el panel) |

### Comunicación

| Módulo | FW | Ruta |
|---|---|---|
| Posts | Angular | `/condominio/comunicacion` |
| Encuestas | Angular | `/condominio/comunicacion/encuestas` |
| Instalaciones / Reservaciones | Angular | `/condominio/comunicacion/instalaciones` |
| Calendario de Eventos | Angular | `/condominio/comunicacion/calendario-eventos` |

### Subvistas por pantalla

Varias entradas de menú agrupan flujos distintos (dato del `FrameWork.xlsx` original, no deducible de las URLs):

| Pantalla | Subvistas |
|---|---|
| Capturar Pagos (PHP) | Individuales · Masivos · Excel · Pago de terceros · Sin identificar |
| Generar Cuotas y Adeudos (PHP) | Mismo monto · Monto diferente · Por factor · Por consumo · Excel |
| Generar Recargos | Por lote · Por clasificación (PHP) · Automáticos (Mithril) |
| Captura de Egresos (PHP) / Capturar CxP (PHP) | Individual · Excel |
| Finanzas — Estado de Cuenta | Resumen de cuentas · Estado de cuenta · Conciliación |
| Finanzas — Fondos | Resumen de fondos · Estado de cuenta |
| Activos Fijos (Mithril) | Inventario · Mantenimientos |
| Pagos en Línea (Mithril) | Configuración · Domiciliación |
| Cuentas Contables (Mithril) | Pólizas · Configuración |
| Datos Financieros | Configuración (Angular) · Cheques (PHP) · Firma (PHP) |
| Control de Accesos / Paquetería | Configuración · Bitácora |

No alcanzados en el recorrido (sin URL confirmada): Chat, Material de Ayuda, Mi Cuenta (Pago de Suscripción, Mi suscripción), Mantenimientos de Activos Fijos.

Módulos contratados pero sin configurar en el condominio de referencia de la suite (redirigen al panel; no reportarlos como rotos): STP, Chat y Voz, Material de Ayuda, Mi Suscripción; Pagos en Línea no aparece en el sidebar de Mithril (posiblemente inactivo).

### Discrepancias del `FrameWork.xlsx` con lo observado (2026-09-11)

El xlsx original fue la fuente del mapa pero está desactualizado; no se versiona. Su columna "Dificultad" (NA/A/M/B) no se trasladó porque su alineación con las filas es ambigua.

| Módulo | Dice el xlsx | Observado |
|---|---|---|
| Finanzas → Estado de cuenta | Angular | El menú abre Mithril (`#!/estado-cta`); la Angular existe sin enlace |
| Adeudos y Recargos | Mithril | Ya migrado a Angular/Nest |
| Control de Ingresos | Mithril | Migración a Angular en curso |
| Morosos | Angular | Su endpoint migró a NestJS |
| Amenidades | Angular y Mithril | Se alcanza por Mithril |

### Estado de migración señalado en la ingeniería de requerimientos (12/11/2026)

‹historical · qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md› Las preguntas abiertas completas se reparten por dominio en [../30-dominios/](../30-dominios/); aquí solo lo que describe la topología:

- **Directorio:** el Angular solo estaba en `testing/frontend`; en `master` el menú seguía en Mithril y el enlace "Validar" del correo apuntaba a Mithril (AGSVK-5353). Proveedores, Vehicular y Miembros del comité no tienen versión Angular.
- **Tickets:** Angular todavía creaba tickets (`new-task`) y subía adjuntos por Node, con la ruta Nest comentada (ver contradicción en [servicios-e-integraciones.md](servicios-e-integraciones.md#contradicciones)).
- **Panel:** Presupuestos y Morosos saltan a PHP salvo en condominios de prueba (lista `testCondos` en Angular).
- **Estados de cuenta:** aviso de cobro, saldar centavos y envío masivo van de Angular a Node legacy.
- **Encuestas:** participantes, respuestas y fijar siguen en Node desde Angular.
- **Ingresos/egresos/adeudos:** varias funciones (factor, consumo, importación CSV, cheques masivos, captura de presupuesto anual) solo existen en PHP.
- **Accesos:** la bitácora anterior y el backend Node de accesos siguen sirviendo anular, salida del modelo anterior e importar vehículos.
- **Recorridos:** `complete/*` y `create/activity` siguen en Node; Control de activos solo en Mithril.
- **Reservaciones:** alta y edición de instalaciones solo en Mithril (Angular redirige).

## Estructura del legacy PHP (`vivook-php`)

Resumen del árbol del repo (listado de 1529 rutas, generado el 2026-11-10) ‹historical · qa-review-text/Ingenieria de requerimientos/php-tree.txt›:

| Zona | Entradas | Contenido |
|---|---|---|
| `Accounting/` | 1164 | Pantallas administrativas y financieras (≈260 pantallas base): adeudos, pagos, egresos, CxP, presupuestos, bancos, reportes. Cada pantalla suele tener `X.php`, `X.html` y `X_events.php` |
| `Accounting/EdosCta/` | 220 | Estados de cuenta y avisos |
| `Accounting/Excel/`, `Accounting/Word/` | 29 / 4 | Exportaciones |
| Raíz | 365 | Login y sesión (`Login*`, `LoginCliente*`, `RecuperarPassword`, `SelectCondo`, `CambiarCondoLista`, `vvk-auth`, `AutLogVk`), sitio público antiguo y marketing (cursos, webinars, partners, `PoliticaPrivacidad`, `TerminosUso`), pagos (`PaymentService`, `paypal`, `pyp*`, `ContratoPayU`, `SubirComprobante`), facturas (`loadFacturas`, `updateFacturas`, `VivInvoice`), carga inicial (`CargaInicialVivook`), entradas a Mithril (`mithril`, `vvk-financiero`, `vvk-comunicacion`) y librerías (`db_*`, `Classes`, `Common*`) |

Totales: 814 archivos `.php`, de los cuales 357 son `*_events.php` (donde viven las reglas). Variantes obsoletas frecuentes: `*2.php`, `*Old.php`, `*_.php`, `*New.php`, `*Adx.php`; `*Ajax.php` son endpoints de soporte, no pantallas.

**Hueco:** el árbol no incluye `Configuracion/` ni `CondoAdmin/`, aunque el mapa de módulos los usa (`/Configuracion/GruposUsuarios.php`, `/CondoAdmin/historial.php`). La ingeniería de requerimientos registró que `CondoAdmin/General.php` ("Reporte Global") no está en el repo ‹pendiente de validación›.

## Ingeniería de requerimientos

Existe un catálogo de requerimientos de toda la plataforma (PHP, Mithril, Angular, Nest, app) en un Notion privado del líder de QA: 23 módulos, 385 pantallas, 613 reglas, 225 requerimientos, completo el 12/11/2026; 43 reglas "Inferida · por validar" dependen de respuestas de producto. Cómo está organizado y cómo se usa: [servicios-e-integraciones.md](servicios-e-integraciones.md#ingeniería-de-requerimientos-notion).
