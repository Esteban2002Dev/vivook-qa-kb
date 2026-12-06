---
id: plat-roles-y-permisos
title: Roles, permisos y sesión en Vivook
category: platform
projects: [web-angular, legacy-php-mithril, backend-nest, backend-node, mobile]
tags: [roles, permisos, sesion, jwt, login, condo-status, seguridad]
sources:
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/plataforma.md
    note: perfiles vigilante/empleado, hallazgo de acceso por URL directa, alta de usuarios con contraseña conocida
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: payload del JWT
  - type: memory
    reference: mem-qa-review/condo-status-letras.md
  - type: memory
    reference: mem-qa-review/tokens-nest-firmados-api-test.md
  - type: memory
    reference: mem-qa-review/residencial-toluca-condo-en-prueba.md
  - type: memory
    reference: mem-qa-review/condo-oaxaca-city-test.md
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/brief-ingenieria-requerimientos.md
    note: catálogo de actores
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md
    note: huecos de permisos en backend (12/11/2026)
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [plat-glosario, plat-arquitectura-general, data-fixtures-publicables]
---

# Roles, permisos y sesión

## Actores

Catálogo usado por la ingeniería de requerimientos ‹documented · brief-ingenieria-requerimientos.md›:

| Actor | Superficies habituales | Notas |
|---|---|---|
| Administrador | Webapp (Angular, Mithril, PHP), app | `UserIsAdmin`; ve el panel del administrador y el selector "Cambiar de Condominio" |
| Usuario con permiso | Webapp | Administrador o empleado con un grupo de permisos y nivel por módulo |
| Residente | App, webapp, WhatsApp (ARIA) | Ligado a una vivienda (`AptId`) |
| Vigilante | App (Entrada, Salida, Paquetería), webapp `/panel-del-empleado` | |
| Empleado | Webapp `/panel-del-empleado` | |
| Supervisor | App (recorridos) | |
| Público | Sitio, página pública del condo, enlaces públicos de avisos | |
| Staff Vivook | CRM, panel staff de ARIA | Ver [../20-proyectos/crm/README.md](../20-proyectos/crm/README.md) y [../20-proyectos/aria/README.md](../20-proyectos/aria/README.md) |

## Dónde se configuran los permisos

- Grupos y niveles: **Permisos y Roles** (PHP, `/Configuracion/GruposUsuarios.php`). API de grupos en Nest: `/api/--permisos/v1`.
- Niveles por módulo (p. ej. Egresos 0/1/2, Bancos y cajas 2/3, Facturación HIGH/ALL, Datos generales 3). El detalle de cada nivel está en el dominio correspondiente de [../30-dominios/](../30-dominios/).
- Nest toma el **mayor nivel** entre los grupos de un administrador, aunque la UI solo ofrece asignar administradores sin grupo (pregunta abierta USR-4).

## Sesión y token

- Login Nest: `POST /api/v2/auth/login` → `POST /api/v1/auth/login-condo`. El JWT queda en `localStorage.JWT_TOKEN`; el legacy usa `vvk:token` (ver [ambientes.md](ambientes.md#sesión-y-tokens-en-test)).
- Payload: `CondoId`, `UserId`, `UserIsAdmin` (en algunos flujos aparece como `isAdmin: N/S`).
- Si un token no trae `UserIsAdmin`, Nest decide el rol con la tabla `users` ‹historical · mem-qa-review/tokens-nest-firmados-api-test.md›.
- Un mismo correo puede tener varios perfiles (admin y residente) en el mismo condo: al iniciar sesión hay que elegir el perfil. Si queda el de residente, el JWT trae `isAdmin: N` y no hay menú para cambiar de perfil, solo Cerrar Sesión ‹historical · 2026-11-27›.
- El selector "Cambiar de Condominio" de Angular solo está en el panel del administrador; cambia de condo sin volver a iniciar sesión.
- La sesión PHP es independiente de la de Angular (ver [servicios-e-integraciones.md](servicios-e-integraciones.md#login-web)).

## Acceso según el estatus del condominio

Significado de las letras en [glosario.md](glosario.md#condostatus). Reglas del login de Nest ‹documented · decisiones de Esteban 18/11/2026 y de producto 26/11/2026 · mem-qa-review/condo-status-letras.md›:

| Caso | Comportamiento esperado |
|---|---|
| Condo `D` (Lost) | Nunca aparece en la lista, ni siendo el único condo de la cuenta (eso da 401 y es correcto): "si ya fue perdido ya no debe aparecer". Aunque un CA diga "cualquier otro estatus", `D` oculto no es ❌ |
| Condo `C` (Cancelado) | Se oculta **solo si la cuenta tiene otro condo visible** |
| Todos los condos bloqueados (C, X, usuario o vivienda inactivos) con credenciales correctas | Debe salir el **modal del estatus**, nunca "Usuario / Contraseña incorrecta." |
| Condo `P` con prueba vencida (`endsubscription` pasado) | El login lo detiene |

Historial: la regla del 19/11/2026 incluía `D` en el modal; la reemplazó la del 26/11/2026 (los Lost "nunca estuvieron realmente activos"). Escenarios de prueba y cuentas para cada caso: [../60-datos-qa/fixtures-publicables.md](../60-datos-qa/fixtures-publicables.md).

## Lo que muestra el panel no es lo que se puede alcanzar

Hallazgo abierto de seguridad registrado por la suite ‹historical · repo-vivook-qa-docs/docs/plataforma.md›: con perfil vigilante (panel por defecto `/panel-del-empleado`, solo Amenidades), navegando por URL directa se llegaba sin bloqueo a módulos con datos financieros:

| Alcanzable por URL (no debería) | Redirigen correctamente |
|---|---|
| `/panel-del-administrador`, `/control-gerencial/reportes/cuentas-por-cobrar`, `/estado-cuenta-nuevo`, `/financiero/estado-cuenta-masivo` (desde donde podía generar y enviar estados de cuenta de todas las viviendas), `/recorridos-supervisor` | `/comunicacion`, `/comunicacion/encuestas`, `/panel-financiero/ver-reporte?Clave=Morosos`, `/financiero/adeudo-antiguedad` |

Regla para pruebas de permisos: no asumir restricciones por lo que muestra el panel; verificar la URL directa y el API.

## Huecos de autorización en backend (preguntas abiertas, 12/11/2026)

Varias reglas de permiso solo se aplican en el cliente. Lista para orientar casos de seguridad; cada una se detalla en su dominio ‹historical · preguntas-abiertas.md›:

| Módulo | Hueco |
|---|---|
| Permisos (`/api/--permisos/v1`) | Solo exige sesión; el nivel "Datos generales 3" se aplica en el cliente |
| Facturación | Niveles HIGH/ALL solo en la UI; `cfdis/cancelar` no filtra por condominio (AGSVK-5447) |
| Bancos | Alta/edición/baja en Angular solo exige sesión |
| Morosidad y convenios | Backend solo exige JWT |
| Datos generales / página pública | No exigen administrador; borrado de recordatorios toma `CondoId` del body |
| Paquetería, recorridos, activos | Solo validan sesión y condominio, no módulo activo ni rol |
| Rutas Angular | `bitacora-residentes`, `pases-vigentes` y `/recorridos-supervisor` no declaran permiso |
| Encuestas v2 `answer-poll` | No valida en servidor cierre, voto duplicado ni audiencia |
| Control de ingresos (Mithril) | No valida permiso al aplicar/confirmar/eliminar; Angular sí |
| Login | Bloqueo tras más de 5 intentos solo en PHP; la web revela si un correo existe al recuperar contraseña (la app no, y tiene límite 429); el legacy guarda contraseñas en texto plano (no verificado en Nest) |
| Directorio | El rechazo de solicitudes legacy (GET en `api-vvk`, AutologinRouter) tiene el secreto del token en el código |

## Crear usuarios de prueba con contraseña conocida

Sin buzón ni "olvidé mi contraseña" ‹historical · repo-vivook-qa-docs/docs/plataforma.md›: en el directorio de empleados (Mithril `financiero.html#!/directorio-empleados`) registrar el usuario (nombre, email, rol; la invitación se puede ignorar), abrirlo en modo edición y escribir la contraseña en el campo del formulario. Sirve para cualquier rol; los permisos se configuran aparte en Permisos y Roles. Para usuarios de residente en el directorio, ver [../30-dominios/residentes/README.md](../30-dominios/residentes/README.md). Esto escribe en producción: solo en condos de QA.
