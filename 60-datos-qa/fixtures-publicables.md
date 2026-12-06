---
id: data-fixtures-publicables
title: Datos de prueba publicables (condos, IDs, cuentas de prueba, convenciones y tokens)
category: qa-data
projects: [web-angular, legacy-php-mithril, backend-node, backend-nest, mobile, crm]
tags: [datos-qa, fixtures, ids, tokens, emuladores, convenciones, limpieza]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/cuentas-qa.md
    note: catálogos financieros de 234363 al 09/11/2026, condos, emuladores, convenciones
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: probar Nest por API sin copiar el token
  - type: memory
    reference: mem-qa-review/condo-oaxaca-city-test.md
  - type: memory
    reference: mem-qa-review/condo-status-letras.md
  - type: memory
    reference: mem-qa-review/tokens-nest-firmados-api-test.md
  - type: memory
    reference: mem-qa-review/correo-qa-alias-y-gmail.md
  - type: memory
    reference: mem-qa-review/php-legacy-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/residencial-toluca-condo-en-prueba.md
  - type: memory
    reference: mem-qa-review/syscom-chapultepec-edge.md
  - type: memory
    reference: mem-qa-review/app-release-apunta-a-nest-prod.md
  - type: qa-review
    reference: qa-review-text/qa-AGSVK-5341-ids.md
    note: registros de prueba de la importación masiva (31/10/2026)
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: prefijo [PRUEBA QA], credenciales fuera de los specs
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [data-entornos-autorizados, plat-ambientes, plat-roles-y-permisos]
---

# Datos de prueba publicables

Aquí solo van IDs de condos y de cuentas **de prueba**. Contraseñas y tokens nunca se escriben (ni aquí ni en planes): el plan dice **qué** cuenta usar, no cómo entrar. IDs de cuentas de personas reales: ‹dato restringido: ver restricted/plataforma-datos.md›. Los IDs cambian (bajas lógicas, reactivaciones): confirmarlos con `admin-condos` o `get/residents` antes de un caso.

## Oaxaca city test (CondoId 234363)

Condo principal de QA, estatus `S`. `maxaptos` = 600 desde AGSVK-5341 (antes 10; confirmado el 23/11/2026 en AGSVK-5516): el límite del plan ya no estorba; para probar el bloqueo por máximo de viviendas hay que pedir que lo bajen en el CRM (Editar Condominio → Máx de Unidades) o usar otro condo. Sin STP ni Stripe activos. 4 viviendas activas de base. Oportunidad en el CRM: `IdOppty=1140610`.

### Cuentas de prueba

| Rol | Cuenta | IDs | Notas |
|---|---|---|---|
| Residente | "Tía Meche" | UserId 1886694 desde el 10/11/2026 (antes 1878652); vivienda Casa Tlayuda 1275620 | Comparte correo con la cuenta de admin del operador: al entrar a la web hay que elegir el perfil "Oaxaca city - Admin"; si queda Tía Meche, el JWT trae `isAdmin: N`. Se le dio de baja con `del-user` en AGSVK-5044 (sin endpoint para reactivar; la reactiva el operador) |
| Residente | "Jimena" (Casa Tlayuda) | — | Cuenta de prueba confirmada el 26/11/2026 (correo de Gmail del operador) |
| Vigilante | "Vigilante fernando" | UserId 1878760 | Control de accesos: Entrada, Salida, Paquetería |
| Administrador | Cuenta de admin del operador | ‹dato restringido: ver restricted/plataforma-datos.md› | Admin web; le llegan los correos de admin del condo |
| Administrador (solo Oaxaca) | Cuenta cuyo único condo es Oaxaca | UserId 1889138 | Para el caso "único condo" del login por estatus |
| Residente (histórico) | "Quico" | UserId 1874195 | **Ya no existe** desde el 09/11/2026 |

Para casos de permisos de Egresos (nivel 0/1/2) no hay usuarios de prueba: crearlos (ver [../10-plataforma/roles-y-permisos.md](../10-plataforma/roles-y-permisos.md#crear-usuarios-de-prueba-con-contraseña-conocida)) o pedirlos. Existen dos usuarios desechables creados para pruebas de borrado (correos del dominio corporativo, omitidos).

### Viviendas y secciones

| Tipo | ID | Nombre / uso |
|---|---|---|
| Vivienda | 1271452 | Admin |
| Vivienda | 1275619 | "1": el directorio de Mithril no la lista. Para dar de baja a un contacto: "Editar vivienda" desde un enlace Validar (`?fillId=&CondoId=`), lápiz del contacto y su BORRAR (no el de la vivienda) |
| Vivienda | 1275620 | Casa Tlayuda (sección San Antonio de la cal); tiene instrucciones de pago (ExtraPago) de varias líneas |
| Vivienda | 1278928 | Casa quesillo |
| Vivienda | 1280132 | **Casa mezcal** (antes "Torre 1-Casa 1"), contacto principal "Champurradito" ("la vivienda de Champurradito"). Desde el 24/11/2026 tiene 47 adeudos `QA5739` (IDs en `QA REVIEW/evidencia-AGSVK-5739/resultados-AGSVK-5739-20261124.md`) |
| Sección | 82714 | San Antonio de la cal (`S`) |
| Sección del sistema | 82799 / 82876 | Vigilantes / Empleados (`V`) |

### Catálogos financieros (al 09/11/2026)

| Catálogo | IDs |
|---|---|
| Bancos / cajas | 270286 cuenta bancaria de prueba "BBVA TEST"; 268182 "Caja chica". No hay cuenta `Ba-PayPal` ni egresos STP |
| Presupuestos | 878797–878812 (EgOrd a–m, EgExtr a–c; 878800 = a. Papelería y Copias) |
| Clasificación usada para adeudos en masa | 878786 |
| Fondos | 179989 Ordinario, 179990 Extraordinario, 179991 Reserva |
| Fecha de cierre | `null` (estado normal; si se pone una para probar, regresarla a `null`) |
| Proveedores de QA | "QA5482 …" 484791–484802 y CxP 1188613 (AGSVK-5482). Antes del 09/11/2026 el condo no tenía egresos |

### Configuración de blogs

`test.vivook.com/condominio/configuracion/listado-blogs`: Obras y Reparaciones y Calendario de Eventos en Abierto, comentarios Sí, privada No (27/11/2026).

### Registros de la importación masiva AGSVK-5341 (31/10/2026)

Quedaron con baja lógica (`del-apt`); el borrado físico se dejó como borrador SQL **no ejecutado** (no consta que se haya corrido) ‹pending-validation›:

| Tipo | IDs | Detalle |
|---|---|---|
| Secciones | 82881 "QA-5341" (eliminada con `delete/section`), 82882 "QA-5341-CA2" | — |
| Viviendas | 1279020–1279033 (14) | 101–104, 201, 301–304 en QA-5341; 501–505 en QA-5341-CA2 |
| Usuarios | 1882865–1883405 (541) | 1882865–1882881 casos 1–7; 1882882–1882885 caso 8 (deducido); 1882886–1883405 CA2 (104 por vivienda). Correos generados con dominios de ejemplo |

El borrador tocaba `acl_userfunciones`, `users`, `apartment` y la tabla de secciones, con verificación previa por rangos; el SP `psNuevoUsuario` puede escribir en otras tablas (el dev mencionó 10). El plan decía regresar `maxaptos` a 10 tras el borrado; al 23–27/11/2026 seguía en 600.

## Otros condos con datos útiles

| Condo | CondoId | Datos |
|---|---|---|
| Las Nuevas Vegas | 229212 | Sección 71168 "Eversoft" (`S`), útil como "sección de otro condo". Facturación con 0 timbres al 29/10/2026 y sin CFDI timbrado |
| Residencial Toluca | 226425 | `P` vigente; facturación con timbres; ver CFDI abajo. Cuentas: ‹dato restringido: ver restricted/plataforma-datos.md› |
| RESIDENCIA FLAMINGOS | 226033 | `S`; la cuenta admin de Toluca también la tiene → prueba de cambio `P ↔ S` |
| Residencia QA - No llamar | 234824 | `P`; `IdOppty=1141132`; su admin de prueba 1891763 quedó con `UserEstatus = I` (desactivado con `api-vvk /api/--financiero/desactivar-empleado`, sin endpoint para reactivar) |
| Condo Barbosa | 1138 | Datos de prueba de la API Nest |
| CHAPULTEPEC | 11597 | Syscom activo (`enabled: true`, `facility_id: 1`); revisado el 12/11/2026 que 229212, 223385, 234363, 1138 y 226033 no lo tienen |
| Hogsmeade | 223385 | Monato/STP; cuentas y restricciones en restricted |
| Maqcondo | 10567 | Monato; cuentas en restricted |

### Facturación (CFDI)

| CFDI | Condo | Estado | Uso |
|---|---|---|---|
| 993828 (AUT-267) | 229212 | Sin timbrar | Casos que deben fallar |
| 994332 (TOL-72) | 226425 | Timbrado | Consulta |
| 986300 (TOL-70) | 226425 | Cancelado con UUID | Consulta de cancelados |
| 999758 (TOL-73) | 226425 | Timbrado por Nest ($10, público en general), cancelación motivo 02 solicitada el 09/11/2026 (AGSVK-5450) | Consulta |
| AUT-9 | — | — | **No usar**: receptor persona real |

RFC de los emisores: ‹dato restringido: ver restricted/plataforma-datos.md›.

## Dispositivos

| Serial / AVD | Uso habitual | Notas |
|---|---|---|
| emulator-5554 | Residente (Tía Meche) | Imagen `user` (sin root). Los roles se reasignan: confirmarlo con la persona antes de cada sesión |
| emulator-5556 | Vigilante (fernando) | Imagen `userdebug`, `adb root` funciona; es el que sirve para redirigir la app release a `api-test` |
| QA_LowRAM_Play34 | Beta de Play | El 01/12/2026 arrancó con pantalla negra y sin `/sdcard`; no se pudo usar Gmail Android |

En flujos entre roles, el plan dice qué hace cada dispositivo en cada paso. Descarga e instalación de APK: [../50-estrategias-prueba/mobile/README.md](../50-estrategias-prueba/mobile/README.md).

## Convenciones de datos de prueba

| Dato | Patrón | Nota |
|---|---|---|
| Nombres de registros | `Visita <lugar> QA<ticket>` (lugares de Oaxaca para no repetir) | p. ej. "Visita Mitla QA5360" |
| Asuntos | `QA AGSVK-<NNNN> <caso>` | |
| Suite Playwright | Prefijo `[PRUEBA QA]` | Sin borrado automático; borrar es decisión humana |
| Correo que no debe llegar | `qa+<ticket>-<caso>@<dominio corporativo>` | No llega a ningún buzón; si el flujo manda un código, pedir un alias que sí llegue |
| Correo que debe llegar (web) | `<buzón del operador>+qa<ticket>@<dominio corporativo>` | Vivook lo trata como correo distinto y llega al buzón del operador (validado en AGSVK-5444) |
| Correo en la app móvil | Variantes con puntos de una cuenta Gmail del operador | La app **no acepta `+`** ("El formato del correo no es válido"); los puntos llegan a la misma bandeja y Vivook los trata como correos distintos. Los correos de Vivook caen en Spam en esa cuenta. Es bandeja personal: buscar solo correos de Vivook |
| ¿El correo ya existe en el condo? | `GET api-vvk…/api/v1/check?CondoId=<id>&Email=<correo>` | 500 "No existe el email en el condominio." = libre |
| CRM | Solo oportunidades de QA | Lista en `QA REVIEW/AGSVK-5154 Marketing Northstar/_comun/datos-qa-a-excluir.md` |
| Registro de lo creado | Anotar en el plan cada registro que el caso va a crear | Facilita la limpieza |

## Cómo obtener tokens de prueba sin escribirlos

Ningún token se pega en chat, planes, Jira ni en esta base.

| Vía | Cómo | Cuándo |
|---|---|---|
| Sesión en el navegador | La persona inicia sesión en `test.vivook.com` en la pestaña que va a usar el agente; desde esa misma página se llama a `https://api-test.vivook.com/api/...` con `fetch` leyendo `localStorage.JWT_TOKEN` (`Authorization: Bearer`). CORS lo permite. Para Node, `localStorage['vvk:token']` en `Authorization` sin `Bearer` | Por defecto |
| Token firmado | Firmar HS256 `{UserId, CondoId}` con el secreto de Nest de test guardado en un `.env` local fuera del repo (‹dato restringido: ver restricted/plataforma-datos.md›); `api-test` lo acepta directo como Bearer, sin `login-condo`. Script de ejemplo de solo lectura: `QA REVIEW/evidencia-AGSVK-5862/call.js` | Autorizado por Esteban el 01/12/2026 (AGSVK-5862) para las cuentas de prueba que da el dev, sin pedir que la persona inicie sesión |
| Reusar tokens viejos | Los tokens firmados "nunca expiran" según la fuente | Mismo permiso del 01/12/2026 |

Para sacar UserIds sin acceso a la BD: `GET /api/v2/user/admin-condos` y `GET /api/--directorio-principal/get/residents` como admin. Antes de probar, confirmar el `CondoId` del token (las pestañas comparten sesión). Una cuenta con varios perfiles requiere elegir el perfil correcto en el login.

## Endpoints para preparar y limpiar datos

Todos contra `api-test` con `JWT_TOKEN` salvo que se indique (con ese token `api-vvk` responde "Acceso no autorizado" en estas rutas). Solo en condos de QA.

| Para | Endpoint |
|---|---|
| Ver movimientos de una vivienda | `POST /api/--financiero/get/bank-statements-v2` `{periodo:true, fechaInicio, fechaFin, aptmId, year}` |
| Crear adeudos / recargos en masa | `POST /api/--reportes-financieros/create-cuota` y `create-penalidad` (clasificación 878786, fondo 179989, `viviendasIds:[id]`) (AGSVK-5754) |
| Borrar adeudo o recargo | `POST /api/--reportes-financieros/delete-cuota` `{idMovimiento}` |
| Borrar ingreso | `POST /api/--reportes-financieros/delete-ingreso` `{IdMovimiento}` |
| Activar / inactivar vivienda | `api-vvk /api/--directorio-principal/update-apartment-status` `{apartmentsIDS, status}` con `vvk:token` |
| Desactivar empleado | `api-vvk /api/--financiero/desactivar-empleado` (sin endpoint inverso) |
| PDF de aviso de cobro (legacy) | `api-vvk.vivook.com/api/--financiero/v2/pdf/aviso-cobro` con `Authorization: <vvk:token>` |
| Listar admins (destinatarios) | `POST /api/--tareas/v2/users/all` con `app-token` |
| Ver si Syscom está activo | `GET /api/syscom-access-control/v1/config` |
