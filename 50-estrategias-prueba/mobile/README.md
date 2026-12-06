---
id: strat-mobile
title: Estrategia MOBILE — app React Native en emuladores Android
category: test-strategy
projects: [mobile, backend-nest, backend-node]
tags: [mobile, android, emulador, adb, logcat, firebase-analytics, play-beta, react-native, estrategia]
sources:
  - type: memory
    reference: mem-qa-review/app-beta-play-emulador.md
  - type: memory
    reference: mem-qa-review/mobile-canvas-rama-con-metro.md
  - type: memory
    reference: mem-qa-review/firebase-analytics-app-logcat.md
  - type: memory
    reference: mem-qa-review/replicar-bug-natural-no-forzado.md
  - type: memory
    reference: mem-qa-review/correos-celular-tabla-sin-scroll.md
    note: densidades de pantalla para correos en Gmail Android
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: app debug contra node local
  - type: skill
    reference: skill-plan-de-pruebas-vivook/SKILL.md
    note: listas de casos de red/app, notificaciones, logcat
  - type: skill
    reference: skill-plan-de-pruebas-vivook/ejemplos/plan-AGSVK-5360.md
    note: evidencia móvil (versión, logcat de offsets y push)
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: conflict
sensitivity: internal
related: [strat-mobile-rama-metro, strat-api, strat-manual]
---

# Estrategia MOBILE

Ejecutor: **MOBILE**. App `com.vivook` (repos `mobile-canvas` y `testrn79`, React Native) en emuladores Android controlados con `adb` (capturas, `uiautomator dump`, logcat, taps). iOS no se cubre con esta estrategia salvo que el dev entregue build. Contexto del proyecto: [mobile](../../20-proyectos/mobile/README.md).

## Cuándo usarla

- El ticket cambia la app (pantallas, notificaciones, sesión, accesos de vigilante/residente).
- Validar una build antes de liberación (Internal Beta de Play).
- Eventos de Firebase Analytics de la app.
- Correos que hay que ver en un cliente móvil (Gmail Android) — junto con [MANUAL](../manual/verificaciones-de-entregables.md#correos-html).

Si el fix está solo en el backend y la build release apunta a otro backend, el caso de app queda en pausa y se prueba por [API](../api/README.md) (ver [app release usa Nest prod](../../20-proyectos/mobile/README.md)).

## Precondiciones

- Saber **qué build** se prueba y **a qué backend apunta** (pregunta abierta habitual). Registrar `adb shell dumpsys package com.vivook | grep version` (versionName/versionCode) en cada emulador. Comparar APKs por MD5: el dev a veces re-sube el mismo build con otro nombre.
- Usuarios y dispositivos por rol (residente, vigilante, admin) en el condominio de prueba ([fixtures](../../60-datos-qa/fixtures-publicables.md)); en flujos entre roles, un emulador por rol.
- Si no hay APK con el commit del PR: compilar la rama ([rama con Metro](rama-mobile-canvas-con-metro.md)).

## Emuladores conocidos

‹historical · memorias de nov–dic 2026›

| AVD | Uso | Notas |
|---|---|---|
| `QA_LowRAM_Play34` | Android 14 con Play Store y la app de producción / Internal Beta; Gmail | No permite downgrade a una debug |
| `QA_LowRAM_2GB` | Debug compilada en `C:\q61` (node = localhost:3000); segundo emulador en `-port 5560` | Usar siempre `-s emulator-5560` cuando hay otra sesión |
| `Resizable_Experimental` | Debug con Metro, `-port 5556` (userdebug, permite root) | Lo puede estar usando otra sesión |

## Procedimiento

1. Identificar build, backend, usuarios y emuladores; anotar versión.
2. Ver si otra sesión usa emuladores, Metro o puertos (`netstat`, `Get-CimInstance Win32_Process`: dos procesos `android-adb-mcp/server.js` = dos sesiones). El MCP de adb toma el primer dispositivo: fijar `-s <serial>`.
3. Casos de la app (piso, ver [plan de pruebas](../manual/plan-de-pruebas-ticket.md)):
   - Flujo real por rol; en flujos entre roles, qué ve cada dispositivo.
   - Notificaciones: push en primer plano, segundo plano y app cerrada; ítem in-app; sin duplicados.
   - Listas paginadas: scroll (offset 0/20/40), pull-to-refresh, ítem nuevo con la pantalla abierta, lista vacía, `endReached`, doble refresh.
   - Red y ciclo de vida: sin red, red lenta (Extended controls → Cellular → network speed), volver de segundo plano, cold start.
   - Permisos y aislamiento: otro rol / otra vivienda / otro condo no ve los datos.
4. Observar por logcat lo que la UI no muestra: `ReactNativeJS` (logs de la app, p. ej. `'Pa'` con `{limit, offset, endReached, unread}` en Notificaciones; `'visitData'` = `createPasses` de Node), `RNFirebaseMsgReceiver` / `onMessageReceived` (llegada de push).
5. Bug intermitente: intentar que ocurra **de forma natural** (RAM baja, uso real). Forzarlo (`am kill`, "No conservar actividades") solo confirma el mecanismo; el resultado se reporta separando "replicado natural sí/no" de "mecanismo confirmado". No convertir efectos posteriores (p. ej. pérdida de un borrador) en CA si el ticket no lo pidió. ‹documented · mem-qa-review/replicar-bug-natural-no-forzado.md · 2026-11-09 (AGSVK-5293)›

## Revisión de la Internal Beta de Play

‹historical · mem-qa-review/app-beta-play-emulador.md · 2026-11-27›

- La persona operadora es tester interna en Play. En `QA_LowRAM_Play34`: `adb shell am start -a android.intent.action.VIEW -d "market://details?id=com.vivook"`; la ficha dice "Vivook (Internal Beta)" y se actualiza sola (installer `com.android.vending`). El enlace web `play.google.com/apps/internaltest/...` en Chrome queda en blanco (Chrome sin sesión de Google).
- El 27/11/2026 la beta era 5.5.7 (244), con AGSVK-5435 y AGSVK-5789.
- Trampas de UI: en "Mis Condominios" la flecha superior izquierda (≈ 68,203) es **Salir** (cierra sesión; no confundir con logout espontáneo). Para ocultar el teclado no usar BACK ni la flecha del teclado (cierran la pantalla): tocar una etiqueta fuera de los campos. En «Selección de vivienda», tocar la tarjeta ya resaltada la des-selecciona: tarjeta + ✓ y reintentar.
- Gmail en ese AVD requiere bloqueo de pantalla por Workspace (logcat `DeviceManagementScreenlockRequired`; se queda en "Getting your messages…"); se configuró el 27/11/2026.
- Observación reportada: la build release imprime en logcat (`ReactNativeJS 'Condominios'`) el usuario completo con la contraseña en texto plano. Nunca copiar ese log a evidencia.

## Firebase Analytics sin consola

‹historical · mem-qa-review/firebase-analytics-app-logcat.md · 2026-12-01 (AGSVK-5791)›

```bash
adb shell setprop debug.firebase.analytics.app com.vivook
adb shell setprop log.tag.FA VERBOSE
adb shell setprop log.tag.FA-SVC VERBOSE
adb logcat -s FA-SVC | grep "Logging event"   # nombre del evento y params
```

Forzar fallos de login (con la build debug + Metro):

- **Servidor inaccesible:** `adb root` + `iptables -I OUTPUT -d <ip de api-test> -j REJECT`. El modo avión no sirve aquí: corta también Metro (10.0.2.2) y la app muestra su aviso global "Sin conexión".
- **5xx / 400:** servidor Node falso en el host + `adb reverse tcp:3999 tcp:3999` + Nest de `axios.tsx` apuntando a `http://localhost:3999` (solo local).
- **`session_restore`** solo llama al servidor si el token tiene más de 1 día: `settings put global auto_time 0` + `date -u` adelantado 2 días; al terminar `auto_time 1`.
- axios 0.27.2: en `ERR_NETWORK`, `error.response` es el XHR con `status: 0` (no `undefined`); la instancia no tiene `timeout`.

## Correos en Gmail Android

‹historical · mem-qa-review/app-beta-play-emulador.md, correos-celular-tabla-sin-scroll.md · 2026-11-27/28›

`adb shell wm density 540` ≈ 320 dp, `480` ≈ 360 dp, `440` ≈ 392 dp; `wm density reset` al terminar. Un deslizamiento horizontal que cambia de conversación = no hay scroll horizontal dentro del correo. Criterio: [verificaciones de entregables](../manual/verificaciones-de-entregables.md#correos-html).

## Cómo evitar escribir en producción

- Cada solicitud de acceso, pase, salida o mensaje creado desde la app es real (push, chat, bitácora). Marcar el plan como `Escribe: <qué> · lo ve <quién>`; nombres de prueba reconocibles (p. ej. `Visita <lugar> QA<ticket>`). Ver [seguridad](../../00-reglas-qa/seguridad-y-restricciones.md).
- En la build debug, apuntar Nest a `api-test` (no a producción) y, si hay que evitar la escritura en Node, bloquear Node con iptables justo antes de la acción ([rama con Metro](rama-mobile-canvas-con-metro.md)).
- Usuarios y sesiones de otras personas no se usan sin indicación.

## Evidencia

Versión de cada emulador; capturas del MCP de adb (mejor que `screencap`, que necesita `-d <display id>`); extractos de logcat filtrados (sin credenciales ni tokens); para push, la línea de recepción con hora; para analítica, las líneas `Logging event`.

## Límites conocidos

- Sin build de iOS no se prueba iOS: queda fuera de alcance en el plan.
- La app release puede apuntar a un backend distinto del que tiene el fix.
- Otra sesión puede reiniciar o cerrar la app del emulador compartido.

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| Modo avión para "sin red" | Caso 15 del plan ejemplo: activar modo avión en el residente (`skill-plan-de-pruebas-vivook/ejemplos/plan-AGSVK-5360.md`, 2026-10-29) | "El modo avión NO sirve: corta Metro" (`mem-qa-review/firebase-analytics-app-logcat.md`, 2026-12-01) | pendiente; causa probable: con APK release (sin Metro) el modo avión sirve; con debug + Metro hay que usar iptables. |
| `wm density` | Usarlo para correos responsive en Gmail (`app-beta-play-emulador.md`) | "No cambiar `wm density` (rompe layout y reinicia)" (`mobile-canvas-rama-con-metro.md`, 2026-11-26) | pendiente; parecen emuladores distintos (Play34 para Gmail vs debug con Metro). |
