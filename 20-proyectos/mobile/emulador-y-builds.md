---
id: proj-mobile-emulador-y-builds
title: App móvil - emuladores, builds debug, Metro y forzar backends
category: project
projects: [mobile]
tags: [android, emulador, adb, metro, gradle, iptables, root, play-beta]
sources:
  - type: memory
    reference: mem-qa-review/mobile-canvas-rama-con-metro.md
    note: AGSVK-5631 (26/11), 5824 (01/12), 5642 (03/12)
  - type: memory
    reference: mem-qa-review/app-release-apunta-a-nest-prod.md
  - type: memory
    reference: mem-qa-review/app-beta-play-emulador.md
  - type: memory
    reference: mem-qa-review/firebase-analytics-app-logcat.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
    note: Chrome del emulador por CDP
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-mobile]
---

# App móvil: emuladores, builds debug, Metro y forzar backends

> La estrategia de prueba asociada está en [50-estrategias-prueba/mobile/rama-mobile-canvas-con-metro.md](../../50-estrategias-prueba/mobile/rama-mobile-canvas-con-metro.md) (parte estrategias). Este documento es la referencia técnica del proyecto.

Todo esto es de la PC del líder de QA (Windows, sin Docker ni WSL). Las rutas son de esa máquina.

## Emuladores (AVD)

| AVD / puerto | Uso | Notas |
|---|---|---|
| `QA_LowRAM_Play34` | Revisión de la Internal Beta de Play; correos en Gmail | Android 14 con Play Store y la cuenta de Vivook. Tiene la app de producción: no deja downgrade a debug. |
| `QA_LowRAM_2GB` (`-port 5560`) | Build debug de `C:\q61` (Node = `localhost:3000`); segundo emulador cuando otra sesión ocupa el 5556 | Usar siempre `adb -s emulator-5560`. |
| `Resizable_Experimental` (`-port 5556`) | Build debug de la rama; forzar release contra test | userdebug: `adb root` funciona. El 5554 es `user` (sin root). |

## Build debug de una rama sin APK del dev (AGSVK-5631, 26/11/2026)

1. Worktree desde `Development/Repositories/mobile-canvas` en una **ruta corta**: `C:\Users\luich\mc` (`git worktree add`). Rutas largas rompen CMake (>260 caracteres); `subst` mezcla raíces y falla en codegen; la raíz `C:\` pide admin.
2. Copiar `android/app/google-services.json` y `.env` del checkout principal. `npm install --legacy-peer-deps` (el lock no está en sync; `git checkout -- package-lock.json` después).
3. Cambio local solo para QA en `app/config/axios.tsx`: en `__DEV__`, Nest = `https://api-test.vivook.com` (la rama trae `localhost:3001`). Node sigue en api-vvk.
4. `cd android && ./gradlew assembleDebug -PreactNativeArchitectures=x86_64` (~6 min).
5. Metro: `npx react-native start --port 8081` + `adb reverse tcp:8081 tcp:8081`. Si 8081 está ocupado es un Metro huérfano: revisar su CommandLine antes de matarlo (también bloquea mover la carpeta).
6. Debug y release tienen el mismo paquete con distinta firma: respaldar `/data/data/com.vivook` con root (tar) antes de `uninstall`, y restaurar con `chown` al uid nuevo + `restorecon`. Así se conserva la sesión del guardia sin contraseña. La sesión del guardia de Oaxaca City se restaura con un respaldo `vivook-guard2.tgz` (copia en un scratchpad; `chown` al uid de cada emulador).

Variante contra backends locales (AGSVK-5561): compilar debug con `localEnvironment` = `localhost:3000` en una ruta corta real (`C:\q61`), `-PreactNativeArchitectures=x86_64`, `adb reverse` 3000/3001/8081, en `QA_LowRAM_2GB`. Backends locales: [backend-nest/local-sin-escribir.md](../backend-nest/local-sin-escribir.md).

## Dos sesiones de Claude a la vez (AGSVK-5824, 01/12; AGSVK-5642, 03/12/2026)

- Otra sesión puede estar usando `C:\Users\luich\mc`, su Metro en 8081 y `emulator-5556`. Revisar `netstat` / CommandLine (`Get-CimInstance Win32_Process`; dos `android-adb-mcp/server.js` = dos sesiones) antes de tocar `axios.tsx` o los `adb reverse`.
- Síntomas de choque: la app se reinicia sola, borra `com.vivook_preferences.xml` y vuelve a `10.0.2.2:8081`. El MCP de adb toma el primer dispositivo.
- Solución: `QA_LowRAM_2GB` en `-port 5560`, Metro propio desde `C:\q61` en `--port 8082`.
- En el emulador la app baja el JS de `10.0.2.2:8081` (el Metro del host, el de la otra sesión) aunque exista el reverse. Dos formas que funcionaron:
  - Fijar `debug_http_host=localhost:8081` en `shared_prefs/com.vivook_preferences.xml` con `run-as` y borrar `files/*DevBundle.js`, con `adb -s emulator-5560 reverse tcp:8081 tcp:8082`.
  - Dentro del emulador: `su 0 iptables -t nat -A OUTPUT -p tcp -d 10.0.2.2 --dport 8081 -j DNAT --to-destination 10.0.2.2:8082` (borrarlo al terminar).
- `TaskStop` no mata el node de Metro: buscar el PID por `--port 8082` y `Stop-Process -Force`.

## Forzar la APK release contra test sin pedir build (26/11/2026)

- En `emulator-5556` (root): `iptables -t nat -I OUTPUT -d <IP de api-nst> -p tcp --dport 443 -j DNAT --to-destination <IP de api-test>:443`. IPs con `Resolve-DnsName` en el momento (cambian).
- `/etc/hosts` **no** sirve (Android 14 lo ignora).
- El certificado de api-test vale para api-nst y su nginx atiende el Host api-nst con el Nest de test. Verificar con `curl --resolve api-nst.vivook.com:443:<ip test> https://api-nst.vivook.com/api-json` y buscar un campo que solo exista en test.
- Quitar la regla al terminar (`-D` en lugar de `-I`); se pierde al reiniciar el emulador.
- Para escribir en el login, `pm clear com.vivook` antes de cada intento: borrar texto con adb no es confiable. Había un script `scratchpad/app-login.ps1`.

## Forzar fallos (AGSVK-5791, 01/12/2026)

| Escenario | Cómo |
|---|---|
| Servidor inaccesible | `adb root` + `iptables -I OUTPUT -d <ip api-test> -j REJECT`. No usar modo avión. |
| Node bloqueado solo en un paso | `iptables -I OUTPUT -d <ip api-vvk> -j REJECT` justo antes de «Solicitar»/«Autorizado» (ojo: nslookup también da 8.8.8.8). |
| 5xx / 400 | Servidor node falso en el host + `adb reverse tcp:3999` + Nest de `axios.tsx` en `http://localhost:3999` (solo local). |
| Token viejo (>1 día) | `settings put global auto_time 0` + `date -u` +2 días; regresar `auto_time 1`. |

## Instalar APKs

- Descarga desde Drive con la cuenta de Vivook (`/drive/u/4/`); `adb install -r`; si es downgrade, `uninstall com.vivook` primero (respaldar sesión antes, ver arriba).
- Comparar MD5 entre APKs.

## Internal Beta de Play

- El líder de QA es tester interno. Abrir `market://details?id=com.vivook` con `am start` (el link `play.google.com/apps/internaltest/...` en Chrome se queda en blanco porque Chrome no tiene sesión de Google). La ficha dice "Vivook (Internal Beta)" y se actualiza sola (installer `com.android.vending`).
- Verificar versión: `dumpsys package com.vivook | grep version`. El 27/11/2026 era la 5.5.7 (244), con AGSVK-5435 y AGSVK-5789.

## Gmail y correos responsive en el AVD

- Gmail en `QA_LowRAM_Play34` tiene la cuenta de trabajo del líder de QA. Workspace exige bloqueo de pantalla (logcat `DeviceManagementScreenlockRequired`; Gmail se queda en "Getting your messages…"); desde el 27/11/2026 tiene bloqueo y sincroniza.
- Anchos: `adb shell wm density 540` ≈ 320 dp, `480` ≈ 360 dp, `440` ≈ 392 dp; `wm density reset` al terminar. Un deslizamiento horizontal que cambia de conversación = no hay scroll horizontal dentro del correo (AGSVK-5737).
- **No cambiar `wm density` en el emulador de la build debug** (`Resizable_Experimental`): rompe el layout y reinicia.

## Chrome del emulador (formularios web en celular)

reCAPTCHA rechaza contextos Playwright nuevos; para probar formularios web como celular usar el Chrome real del emulador: `adb forward tcp:9333 localabstract:chrome_devtools_remote` + script CDP en Node para leer/llenar el DOM, con toques reales por adb. ‹historical · otp-whatsapp-verificacion-qa.md›

## Capturas

`screencap` necesita `-d <display id>`; mejor la captura del MCP de adb.
