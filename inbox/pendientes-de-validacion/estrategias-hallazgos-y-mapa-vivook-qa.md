---
id: inbox-estrategias-hallazgos-y-mapa-vivook-qa
title: Conocimiento de plataforma y dominios encontrado en el repo Vivook-QA (para absorber por otras capas)
category: inbox
projects: [web-angular, legacy-php-mithril, backend-nest, backend-node, mobile, marketing-seo]
tags: [hallazgos, mapa-plataforma, urls, seguridad, permisos, migracion, seo, pendiente]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/hallazgos-abiertos.md
    note: última actualización declarada 2026-09-11
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/plataforma.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/por-que-existe.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
    note: estado de tickets SEO al 2026-12-04
documented_at: 2026-12-04
verified_at: null
confidence: historical
status: requires-validation
sensitivity: internal
related: [strat-playwright-web, strat-playwright-web-framework]
---

# Conocimiento de plataforma y dominios del repo Vivook-QA

La parte `estrategias` recibió estas fuentes, pero su contenido no es estrategia de prueba. Se deja aquí, completo y estructurado, para que las capas `10-plataforma`, `30-dominios`, `20-proyectos` y `40-epicas` lo absorban. Todo es `historical`: observado en producción entre mayo y septiembre de 2026 por el framework Vivook-QA (sin fecha de re-verificación) salvo donde se indica.

## 1. Hallazgos abiertos (sin ticket a 2026-09-11)

Destino sugerido: `30-dominios/<dominio>` y `10-plataforma/roles-y-permisos.md`. Verificar si hoy siguen vigentes o ya tienen ticket.

### Seguridad

| Prioridad | Hallazgo | Detalle | Dominio |
|---|---|---|---|
| Crítico | Panel del Administrador sin guard de rol en front ni API | Cualquier autenticado (residente, empleado, vigilante) abre `/condominio/panel-del-administrador/datos-generales` con formulario habilitado; `GET /api/panel-administrador/v1/general` responde 200 con token de vigilante. Permite cambiar nombre, dirección, tipo de unidad, zona horaria, configuración de pagos y API keys. Confirmado con 3 perfiles; detectado 2026-05-20, extendido a empleados 2026-06-19. Hay ACs `test.fixme` en `panel-administrador-seguridad-tests.spec.ts`. Arreglo propuesto: guard en `panel-del-administrador/**` y middleware en `GET /api/panel-administrador/**` | roles-y-permisos |
| Alto | Mismo hueco en módulos financieros | Vigilante por URL directa llega a `/control-gerencial/reportes/cuentas-por-cobrar`, `/estado-cuenta-nuevo` y `/financiero/estado-cuenta-masivo` (puede generar y enviar estados de cuenta de todas las viviendas) y `/recorridos-supervisor`. Sí redirigen: `/comunicacion`, `/comunicacion/encuestas`, `/panel-financiero/ver-reporte?Clave=Morosos`, `/financiero/adeudo-antiguedad` | roles-y-permisos, control-ingresos |
| Alto | Credenciales Syscom en respuesta | `GET /syscom-access-control/v1/config` devuelve `config.api.token`, `api_key`, `client_secret` en claro (vacíos en Las Nuevas Vegas; reales en condos con hardware). Propuesta: devolver `{configured: true}` | accesos |
| Medio | Correo del usuario en la URL | `GET /api/--financiero/my-houses/:UserEmail`; marcado migrado desde abril 2026 en el tracker pero reconfirmado respondiendo 200 desde `api-vvk` el 2026-07-19 | residentes |

### Pérdida o corrupción de datos

| Prioridad | Hallazgo | Detalle | Dominio |
|---|---|---|---|
| Alto | Movimientos del día 31 invisibles en vista Mensual (Angular) | El front pide `fechaFin` un día antes del fin de mes (p. ej. 2026-08-30). Viene de PR887; vivo en Angular; la Mithril del menú no lo tiene | control-ingresos / estado de cuenta |
| Medio | Detalle de fondo corta a 25 filas | 25 de 36 movimientos sin aviso; PR956 lo corrige | control-ingresos (fondos) |
| Medio | `delete-ingreso` no bloquea pagos de Stripe/PayPal | Borra ingresos originados en pasarela sin validar origen; detectado al borrar un dato de prueba ligado a un pago real | pagos |

### Funcionales

| Prioridad | Hallazgo | Detalle | Dominio |
|---|---|---|---|
| Alto | Enviar correo masivo sin confirmación | Estado de Cuenta Masivo → "Enviar por Email" despacha a todos con un clic | control-ingresos |
| Alto | Tarjetas del Kanban de tickets no abren nada | Sin red, overlay, cambio de URL ni error; sospecha: `(click)` del wrapper `cdkDrag` choca con el arrastre. No hay ruta para anular/borrar ticket desde esa vista; `listado-tickets` es solo lectura | tickets |
| Medio | Adeudos y Recargos en inglés | Módulo completo en inglés tras migrar; Morosos muestra claves sin traducir (`MOROSOS.BUDGET_ACCOUNT`, `MOROSOS.FUND`, `MOROSOS.CONCEPT`…); verificado solo en dos condos de prueba | control-ingresos |
| Medio | Funciones perdidas en Angular | "Nuevo descuento" (contra cualquier vivienda) no migrado; confirmar/desconfirmar y editar por fila faltan en Control de Ingresos ("Editar" no aparece en ninguno de los 11 tickets de la épica) | control-ingresos |
| Medio | Validaciones laxas | Adeudos y penalidades: monto 0 aceptado, monto con coma → 400, fecha fin antes de inicio se guarda. Comprobante de pago: formato validado solo por extensión | control-ingresos, pagos |
| Medio | Fallos silenciosos | `change-view-state` (Recorridos del Supervisor); Bitácora de Residentes sección "Sin sección" → 400 (199/200 pasan); `POST notification` de reservaciones no migrado a Nest (huérfano) | varios |

### Contrato de API

| Prioridad | Hallazgo | Detalle |
|---|---|---|
| Medio | Errores de negocio que devuelven 500 (QR móvil) | Token con formato inválido → 500 (no 401); `NIVEL_DE_ACCESO_NO_PERMITIDO` → 500 (no 403), 5/5 |
| Medio | Pases con foto imposibles | El 403 pide `required: ["foto_id","foto_visitante"]`, pero el DTO (whitelist) rechaza esos campos (`property X should not exist`) |
| Bajo | 201 donde había 200 | Control de Ingresos en Nest; datos idénticos (26/26), Mithril lo tolera |
| Bajo | Apartados de tickets sin endpoint documentado | `GET /api/--tareas/v2/users/task/:id` expone `notas`, `log`, `images`, `files`; listado trae `NumImages`, `NumFiles`, `SupervisorId`; el tracker no documenta escritura de notas/adjuntos, bitácora ni asignar supervisor (sí la familia `config-*`) |

### Rendimiento

- Adeudos y Recargos: "marcar todos" + recargar dispara ~70 `POST seleccionar-aux` (heredado).
- Corridas completas de la suite generan picos sobre la tabla `userdevices`; considerar al subir frecuencia en CI.

## 2. Estado de la migración observado (2026-09-11)

Destino sugerido: `20-proyectos/backend-nest`, `10-plataforma/arquitectura-general.md`.

- Entre el 2026-08-18 y el 2026-09-11 pasaron a Nest nueve endpoints: los cinco de Control de Accesos, Recargos Automáticos, Recorridos del Supervisor, Paquetería y Convenios.
- Tracker vs realidad: tres endpoints marcados no migrados ya responden desde Nest (Morosos, antigüedad de adeudos, antigüedad de compras); nueve endpoints en producción no figuran en ningún lado; Adeudos y Recargos y Control de Ingresos catalogados como Mithril cuando ya son Angular.

## 3. Mapa de URLs por módulo (recorrido automatizado, 76 módulos, 66 alcanzados)

Destino sugerido: `10-plataforma/arquitectura-general.md` o un anexo. Bases: Angular `https://webapp.vivook.com/2025`, Mithril `https://webapp.vivook.com/vvk-2020/`, PHP `https://webapp.vivook.com/`. Condominio de referencia: Las Nuevas Vegas.

| Área | Módulo | FW | Ruta |
|---|---|---|---|
| Movimientos | Capturar Pagos — Individuales / Aplicar Descuento | PHP | `/Accounting/AplicarDescSelect.php` |
| Movimientos | Control de Ingresos | Mithril | `financiero.html#!/control-ingresos` |
| Movimientos | Reporte Detallado Ingresos / Egresos | Angular | `/condominio/panel-financiero/ver-reporte?Clave=DetIng` / `DetEg` |
| Movimientos | Comprobantes de Pago | Mithril | `index.html#!/comprobantes-de-pago` |
| Movimientos | Control de Descuentos | PHP | `/Accounting/Descuentos.php` |
| Movimientos | Generar Cuotas y Adeudos / Adeudos Recurrentes / Editar Adeudos | PHP | `/Accounting/Adeudos.php`, `PagosRecurrentes.php`, `AdeudosListaEditar.php` |
| Movimientos | Control de Cobranza / Recargos Automáticos | Mithril | `financiero.html#!/control-cobranza`, `#!/automatic/penalties` |
| Movimientos | Generar Recargos / Captura de Egresos | PHP | formularios embebidos en `/condominio/panel-del-administrador` |
| Movimientos | Estado de Cuenta Masivo | Angular | `/condominio/financiero/estado-cuenta-masivo` |
| Movimientos | Control de Egresos | PHP | `/Accounting/EgresosGrid.php` |
| Movimientos | Capturar CxP / Control CxP / Reporte CxP | PHP | `/Accounting/CxPNuevo.php`, `CxPGrid.php`, `ReporteCxP.php` |
| Movimientos | Antigüedad de Compras | Angular | `/condominio/financiero/compras-antiguedad` |
| Gerencial | Conciliación / Adeudos y Recargos / Activos Fijos / Cuentas Contables | Mithril | `financiero.html#!/conciliaciones`, `#!/adeudos-recargos`, `#!/inventario`, `#!/conta-config` y `#!/contabilidad` |
| Gerencial | Resumen y Estado de Cuenta de Fondos | Angular | `/condominio/historial/fondos` (tabs) |
| Gerencial | Presupuesto / Resumen Financiero | PHP | `/Accounting/PresupuestosCompleto.php`, `ResumenFinanciero.php` |
| Gerencial | Consolidado / Morosos | Angular | `ver-reporte?Clave=IngEg` / `Clave=Morosos` |
| Gerencial | Liquidación Anual / Cuentas por Cobrar (Angular+PHP) | Angular | `/condominio/control-gerencial/reportes/liquidacion-anual`, `.../cuentas-por-cobrar` |
| Gerencial | Antigüedad de Adeudos | Angular | `/condominio/financiero/adeudo-antiguedad` |
| Gerencial | Facturación Electrónica | Angular | `/condominio/control-gerencial/modulos-adicionales/facturacion-vivook/facturacion-electronica` |
| Gerencial | Control de Accesos / Paquetería (Config y Bitácora) | Angular | `/condominio/control-gerencial/modulos-adicionales/{control-accesos,paqueteria}/{configuracion,bitacora}` |
| Gerencial | API Pública | Angular | `/condominio/panel-del-administrador/api-publica` |
| Gerencial | Listado de Tickets | Angular | `/condominio/comunicacion/tickets-administrador/<condoId>` |
| Gerencial | Recorridos del Supervisor | Angular | `/condominio/recorridos-supervisor` |
| Gerencial | Estado de Cuenta individual | Angular (no enlazada) / Mithril (la del menú) | `/condominio/estado-cuenta-nuevo?type=annual&year=&apartmentId=` / `index.html#!/estado-cta?apptoId=&anyo=` |
| Configuración | Datos Generales / Datos Financieros / Encabezado y Página Pública | Angular | `/condominio/panel-del-administrador/{datos-generales,datos-financieros,configuracion-pagina-publica}` |
| Configuración | Cheques / Firma | PHP | `/Accounting/Cheques.php`, `/Accounting/Avisos_maint.php` |
| Configuración | Configuración de Blogs | Angular | `/condominio/configuracion/listado-blogs` |
| Configuración | Permisos y Roles | PHP | `/Configuracion/GruposUsuarios.php` |
| Configuración | Invitar a Residentes / Google Sheets / Directorios (residentes, empleados, proveedores, vehicular) / Amenidades | Mithril | `financiero.html#!/envio-invitaciones`, `#!/formulas/google/sheets`, `#!/directorio-{principal,empleados,proveedores,vehiculos}`, `#!/directorio-instalaciones` |
| Configuración | Establecer Presupuesto | PHP | `/Accounting/PresupuestoDesglose.php` |
| Configuración | Boletín / Aviso de Privacidad / Respaldo Excel | Angular | tabs en `/condominio/panel-del-administrador` |
| Configuración | Cuentas de Caja y Bancos / Verificar Email | Angular | `/condominio/historial/cuentas-caja-bancos`, `/condominio/historial/verificar-email` |
| Configuración | Avisos y Recibos Enviados / Bitácora de Movimientos | PHP | `/Configuracion/MailsEstatusNew.php`, `/CondoAdmin/historial.php?URL=...` |
| Comunicación | Posts / Encuestas / Instalaciones / Calendario | Angular | `/condominio/comunicacion`, `/encuestas`, `/instalaciones`, `/calendario-eventos` |

Subvistas no deducibles de la URL: Capturar Pagos (Individuales · Masivos · Excel · Pago de terceros · Sin identificar); Generar Cuotas (Mismo monto · Monto diferente · Por factor · Por consumo · Excel); Generar Recargos (Por lote · Por clasificación PHP · Automáticos Mithril); Captura de Egresos y CxP (Individual · Excel); Finanzas — Estado de Cuenta (Resumen de cuentas · Estado de cuenta · Conciliación); Fondos (Resumen · Estado de cuenta); Activos Fijos (Inventario · Mantenimientos); Pagos en Línea (Configuración · Domiciliación); Cuentas Contables (Pólizas · Configuración); Datos Financieros (Configuración Angular · Cheques PHP · Firma PHP); Control de Accesos/Paquetería (Configuración · Bitácora). No alcanzados: Chat, Material de Ayuda, Mi Cuenta (Pago de Suscripción, Mi suscripción), Mantenimientos de Activos Fijos.

Módulos inactivos en Las Nuevas Vegas (redirigen al panel, no reportar como rotos): STP, Chat y Voz, Material de Ayuda, Mi Suscripción; Pagos en Línea posiblemente inactivo.

Discrepancias del `FrameWork.xlsx` original con lo observado (2026-09-11): Estado de cuenta (dice Angular; el menú abre Mithril), Adeudos y Recargos (dice Mithril; ya Angular/Nest), Control de Ingresos (dice Mithril; migración a Angular en curso), Morosos (endpoint ya en Nest), Amenidades (dice Angular y Mithril; se alcanza por Mithril). La columna "Dificultad" (NA/A/M/B) no se trasladó por alineación ambigua.

## 4. Perfiles y permisos (Las Nuevas Vegas)

Sección *Lacayos (Empleados)*: Vigilante → `/panel-del-empleado` (solo Amenidades); Empleado → `/panel-del-empleado`. El panel no refleja lo alcanzable por URL (ver §1). Destino: `10-plataforma/roles-y-permisos.md`.

## 5. Crear usuarios de prueba con contraseña conocida (técnica del framework)

Directorio de empleados (`financiero.html#!/directorio-empleados`) → registrar usuario (nombre, email, rol) → abrir en modo edición → el formulario tiene campo de contraseña → guardar. Sirve para cualquier rol; permisos en `/Configuracion/GruposUsuarios.php`. **Advertencia:** registrar el usuario envía una invitación por correo y escribe en producción; choca con la regla de no enviar correos/notificaciones ([seguridad](../../00-reglas-qa/seguridad-y-restricciones.md)). Requiere validación antes de adoptarse. Destino: `60-datos-qa`.

## 6. Estado de tickets SEO de la épica AGSVK-5922 (al 2026-12-04)

‹historical · mem-qa-review/seo-northstar-qa-herramientas.md›. Destino: `40-epicas/` (épica 5922) y registro de tickets.

- SEO-1 (5931) ✅ con observación a SEG-1 (AGSVK-5930): dos reportes PHP (`ReporteConsolidadoIE`, `ReporteConsolidadoIEDoc`) responden 200 sin sesión e indexables; quedan como observación de SEG-1, no rechazan. Evidencia en `QA REVIEW/AGSVK-5931`.
- 5934 ✅; 5938 ✅ con observaciones; 5936 ✅ (Lighthouse antes/después, visual confirmado por la persona).
- 5933 y 5935 ❌, esperando dos reglas 301 en el `.htaccess` de www; producto coordina con infraestructura y avisa para re-test.
- Pendiente recurrente: el `.htaccess` de la raíz de www y de la webapp no se despliega desde el repo.

## 7. Observación de seguridad en la app (2026-11-27)

La build release imprime en logcat el usuario completo con contraseña en texto plano (`ReactNativeJS 'Condominios'`); reportado como observación. Destino: `20-proyectos/mobile`.
