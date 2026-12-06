---
id: proj-mobile
title: App móvil Vivook (mobile-canvas, React Native)
category: project
projects: [mobile]
tags: [react-native, android, apk, emulador, api-nst, firebase-analytics]
repositories: [mobile-canvas, testrn79]
keywords: [app, movil, android, ios, apk, guardia, vigilante, push]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
    note: paquete com.vivook, repos mobile-canvas y testrn79, APK de pruebas
  - type: memory
    reference: mem-qa-review/app-release-apunta-a-nest-prod.md
  - type: memory
    reference: mem-qa-review/mobile-canvas-rama-con-metro.md
  - type: memory
    reference: mem-qa-review/app-beta-play-emulador.md
  - type: memory
    reference: mem-qa-review/firebase-analytics-app-logcat.md
  - type: memory
    reference: mem-qa-review/qa-local-node-nest-sin-escribir.md
    note: build debug contra Node/Nest locales
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: detección React Native y consumidores en mobile-canvas/src y testrn79/src
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [proj-mobile-emulador-y-builds, proj-backend-nest, proj-backend-node]
---

# App móvil Vivook (`mobile-canvas`)

## Qué es

App de residentes, vigilantes (guardias) y administradores para Android e iOS. Paquete `com.vivook`. ‹documented · plataforma.md›

| Dato | Valor |
|---|---|
| Repos | `AGS-Vivook/mobile-canvas` (la app actual) y `AGS-Vivook/testrn79` (también React Native; la fuente no dice su papel exacto: pendiente) |
| Stack | React Native (detección test-plan: `react-native` o `metro.config.*`), redux, axios 0.27.2, Firebase (Analytics, `google-services.json`) |
| Configuración de backends | `app/config/axios.tsx` |
| Distribución | APK release que comparte el dev por Drive; Internal Beta de Google Play; tiendas |

## A qué backend apunta

Según `app/config/axios.tsx` ‹historical · app-release-apunta-a-nest-prod.md · 26/11/2026›:

| Build | Nest (`node-nest`) | Node |
|---|---|---|
| release (APK del dev, Play) | `https://api-nst.vivook.com` (**Nest de producción**) | `api-vvk` |
| debug (`__DEV__`) | `localhost:3001` (en QA se cambia a `https://api-test.vivook.com`, solo local) | `api-vvk` (o `localhost:3000` en la build de `C:\q61`) |

Consecuencia: **las APK release no le pegan a api-test.** Si el fix de Nest solo está en `testing/backend`, la app se comporta como producción (AGSVK-5586, 26/11/2026: `C`/`C` en la app daba "Usuario y/o contraseña inválidos" porque #747 no estaba en producción). La base es la misma que test, así que los cambios de datos en test (estatus, usuarios) sí se ven en la app.

Regla: antes de probar la app contra un cambio de Nest, confirmar que el PR de Nest ya llegó a producción. Si no, la app queda ⏸ y se pide un build contra api-test, o se fuerza la release contra test con iptables ([emulador-y-builds.md](emulador-y-builds.md)). Ver [flujo de QA](../../00-reglas-qa/flujo-de-qa.md).

## Rutas y llamadas relevantes conocidas

- Formulario de Entrada (guardia): carga viviendas/torres de **Node**.
- `createPasses` de Node: en logcat aparece como `'visitData'`.
- `/app/version` y otras rutas con token: se pueden consultar sin sesión con un proxy que agrega `app-token` firmado con `JWT_SECRET_MOVIL` (`QA REVIEW/evidencia-AGSVK-5824/proxy-token.js`).
- `session_restore` solo llama al servidor si el token tiene más de 1 día.

## Cómo levantarlo / instalarlo

Todo el detalle (worktree en ruta corta, build debug x86_64, Metro, AVDs, root, restaurar sesión, iptables, segundo emulador) está en [emulador-y-builds.md](emulador-y-builds.md).

## Cómo se prueba

- Estrategia: [50-estrategias-prueba/mobile](../../50-estrategias-prueba/mobile/README.md) (adb, `uiautomator dump`, capturas, logcat).
- Eventos de Firebase Analytics sin acceso a la consola: `adb shell setprop debug.firebase.analytics.app com.vivook`, `setprop log.tag.FA VERBOSE`, `setprop log.tag.FA-SVC VERBOSE`, y `logcat -s FA-SVC | grep "Logging event"` (trae nombre y parámetros). ‹historical · firebase-analytics-app-logcat.md · AGSVK-5791, 01/12/2026›
- Forzar fallos de red y de servidor: ver la sección correspondiente de [emulador-y-builds.md](emulador-y-builds.md).
- Revisión previa a liberación desde Play (Internal Beta): ver [emulador-y-builds.md](emulador-y-builds.md#internal-beta-de-play).
- Correos en celular: probar en Gmail del AVD con `wm density` (ver emulador). Regla de veredicto en [criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md).
- Replicar un bug "natural, no forzado": forzar `am kill` solo confirma el mecanismo ([criterios](../../00-reglas-qa/criterios-y-veredictos.md)).

## Dependencias

- [backend-nest](../backend-nest/README.md) (api-nst en release) y [backend-node](../backend-node/README.md) (api-vvk siempre).
- Firebase (Analytics y push), Google Play (Internal Beta).
- Lógica de negocio: [accesos](../../30-dominios/accesos/README.md), [residentes](../../30-dominios/residentes/README.md), [pagos](../../30-dominios/pagos/README.md).

## Riesgos y trampas conocidas

- **Release = producción para Nest.** No asumir que la APK del dev prueba lo que hay en `testing/backend`.
- El dev a veces re-sube el mismo build con otro nombre: **comparar APKs por MD5** antes de probar.
- **La build release imprime en logcat (`ReactNativeJS 'Condominios'`) el usuario completo con la contraseña en texto plano**; se reportó como observación (27/11/2026). No copiar ese logcat a evidencias.
- El token de sesión vive solo en redux: para verlo, log temporal en `axios.tsx` a archivo, nunca impreso.
- axios 0.27.2: en `ERR_NETWORK`, `error.response` es el XHR con `status: 0` (no `undefined`). La instancia no tiene `timeout`.
- En "Mis Condominios", la flecha de arriba a la izquierda es **Salir** (cierra sesión), no el menú: no confundir con un logout espontáneo.
- Para ocultar el teclado no usar BACK ni la flecha del teclado (cierran la pantalla): tocar una etiqueta fuera de los campos.
- En «Selección de vivienda», tocar la tarjeta ya resaltada la des-selecciona: tocar tarjeta + ✓ y reintentar.
- El modo avión no sirve para simular servidor caído en debug: corta Metro y la app muestra su aviso global "Sin conexión".
- Repos móviles: la referencia de plataforma (10/11/2026) dice que no están clonados; las memorias posteriores usan un clon en `Development/Repositories/mobile-canvas`. Ver contradicciones en [docs/migration/parts/proyectos.md](../../docs/migration/parts/proyectos.md).
