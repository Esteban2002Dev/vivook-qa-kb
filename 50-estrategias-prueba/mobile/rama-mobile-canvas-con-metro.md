---
id: strat-mobile-rama-metro
title: Probar una rama de mobile-canvas sin APK del dev (build debug + Metro)
category: test-strategy
projects: [mobile, backend-nest, backend-node]
tags: [mobile, metro, react-native, gradle, worktree, emulador, root, iptables]
sources:
  - type: memory
    reference: mem-qa-review/mobile-canvas-rama-con-metro.md
    note: AGSVK-5631 (26/11), 5824 (01/12), 5642 (03/12)
documented_at: 2026-11-30
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [strat-mobile, strat-api-qa-local]
---

# Rama de mobile-canvas con Metro

Funcionó el 26/11/2026 (AGSVK-5631) cuando la APK del dev no traía el commit; ampliado el 01/12 (AGSVK-5824) y el 03/12 (AGSVK-5642). `historical`.

## Build

1. Worktree desde `Development/Repositories/mobile-canvas` en una **ruta corta** (se usó `C:\Users\luich\mc`) con `git worktree add`. Rutas largas rompen CMake (> 260 caracteres); `subst` mezcla raíces y falla en codegen; la raíz `C:\` pide admin.
2. Copiar `android/app/google-services.json` y `.env` del checkout principal. `npm install --legacy-peer-deps` (el lock no está en sync) y luego `git checkout -- package-lock.json`.
3. Cambio local **solo para QA** en `app/config/axios.tsx`: en `__DEV__`, Nest = `https://api-test.vivook.com` (la rama trae `localhost:3001`). Node sigue en `api-vvk` (producción).
4. `cd android && ./gradlew assembleDebug -PreactNativeArchitectures=x86_64` (~6 min).
5. Metro: `npx react-native start --port 8081` + `adb reverse tcp:8081 tcp:8081`. Si 8081 está ocupado es un Metro huérfano: revisar su línea de comandos antes de matarlo (también bloquea mover la carpeta). `TaskStop` no mata el node de Metro: buscar el PID por `--port` y `Stop-Process -Force`.

## Conservar la sesión al cambiar de firma

Debug y release tienen el mismo paquete con distinta firma. Antes de `uninstall`, respaldar `/data/data/com.vivook` con root (`tar`); después, restaurar, `chown` al uid nuevo y `restorecon`. Así se conserva la sesión del guardia sin contraseña. La sesión del guardia de Oaxaca city test se restauró con un respaldo `vivook-guard2.tgz` guardado en el scratchpad (`chown` al uid de cada emulador). La sesión guardada puede ser de la persona operadora; el guardia lo inicia ella a mano.

## Emulador y red

- Emulador de la debug: AVD `Resizable_Experimental` en `-port 5556` (userdebug).
- El formulario de Entrada carga viviendas/torres de Node. Para que la acción no escriba en Node: `iptables -I OUTPUT -d <ip de api-vvk> -j REJECT` **solo justo antes** de «Solicitar» / «Autorizado» (ojo: `nslookup` también devuelve 8.8.8.8).
- No cambiar `wm density` en este emulador (rompe layout y reinicia).
- El token de sesión vive solo en redux: si hace falta, log temporal en `axios.tsx` a archivo, nunca impreso.
- En logcat `'visitData'` = `createPasses` de Node.

## Segundo emulador sin chocar con otra sesión

Otra sesión puede estar usando el worktree, su Metro en 8081 y `emulator-5556`. Síntomas: la app se reinicia sola, borra `com.vivook_preferences.xml` y vuelve a `10.0.2.2:8081`. Revisar procesos antes de tocar `axios.tsx` o los `adb reverse`.

- Usar `QA_LowRAM_2GB` en `-port 5560` (tiene la debug de `C:\q61`, node = localhost:3000), siempre con `-s emulator-5560`.
- Metro propio desde `C:\q61` en `--port 8082` y `adb -s emulator-5560 reverse tcp:8081 tcp:8082`.
- El emulador baja el JS de `10.0.2.2:8081` (Metro del host, el de la otra sesión) aunque exista el reverse. Dos salidas que funcionaron:
  - Fijar `debug_http_host=localhost:8081` en `shared_prefs/com.vivook_preferences.xml` con `run-as` y borrar `files/*DevBundle.js`.
  - Dentro del emulador: `su 0 iptables -t nat -A OUTPUT -p tcp -d 10.0.2.2 --dport 8081 -j DNAT --to-destination 10.0.2.2:8082` (borrar la regla al terminar).
- Rutas con token sin sesión (p. ej. `/app/version`): proxy local que agrega `app-token` firmado con `JWT_SECRET_MOVIL` (`QA REVIEW/evidencia-AGSVK-5824/proxy-token.js`, fuera de esta base).

## Limpieza

Quitar reglas de iptables (host y emulador), `adb reverse`, Metros propios, `auto_time 1` si se cambió, y revertir el cambio local de `axios.tsx` (nunca se sube).
