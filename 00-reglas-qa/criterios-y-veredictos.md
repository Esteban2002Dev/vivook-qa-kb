---
id: qa-criterios-y-veredictos
title: Criterios de aceptación, alcance y veredictos de QA
category: qa-rule
domain: null
projects: []
tags: [veredicto, alcance, observaciones, prioridad, tipo-de-ticket, revision-humana, correos]
sources:
  - type: qa-review
    reference: qa-review-text/mejoras-auto-qa-AGSVK-5190.md
    note: C13 (casos de otros tickets fuera de la numeración) y C14 (no inventar nombres)
  - type: memory
    reference: mem-qa-review/alcance-qa-solo-lo-reportado.md
  - type: memory
    reference: mem-qa-review/alcance-acordado-por-dev.md
  - type: memory
    reference: mem-qa-review/pendiente-de-confirmar-no-es-acuerdo.md
  - type: memory
    reference: mem-qa-review/ticket-sin-descripcion-menos-estricto.md
  - type: memory
    reference: mem-qa-review/falta-test-automatizado-no-bloquea.md
  - type: memory
    reference: mem-qa-review/bug-backend-fuera-de-ticket-front.md
  - type: memory
    reference: mem-qa-review/correo-formato-mejorable-rechaza.md
  - type: memory
    reference: mem-qa-review/correos-celular-tabla-sin-scroll.md
  - type: memory
    reference: mem-qa-review/rotacion-secretos-pendiente-no-rechaza.md
  - type: memory
    reference: mem-qa-review/error-solo-si-esta-en-produccion.md
  - type: memory
    reference: mem-qa-review/revision-humana-si-hay-front.md
  - type: memory
    reference: mem-qa-review/adjuntar-evidencia-jira-chrome.md
    note: quitar la ⚠️ cuando el operador confirma la revisión visual
  - type: memory
    reference: mem-qa-review/qa-sin-correos-ni-notificaciones.md
    note: casos que envían = ⏸
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [qa-principios, qa-regresion-y-legacy, qa-evidencias-y-reportes, qa-flujo-de-qa]
---

# Criterios de aceptación, alcance y veredictos

Cómo leer los criterios de un ticket, qué entra en el veredicto y qué va como observación. Todas son decisiones del operador (Esteban, líder de QA) tomadas al corregir revisiones reales; cada una cita el ticket donde se originó.

## Símbolos de resultado

| Símbolo | Significado | Cuándo |
|---|---|---|
| ✅ | Aprobado → *Por liberar* | Lo que reporta el ticket funciona (puede llevar observaciones) |
| ❌ | Rechazado | Falla lo que reporta el ticket, un CA vigente no se cumple, regresión contra legacy o brecha de seguridad |
| ⏸ | Pendiente | No se pudo o no se debía ejecutar: envía correos/notificaciones, paso operativo fuera del PR (rotación), espera autorización |
| ⚠️ | Requiere revisión humana | Parte visual que una persona aún no revisa ([C9](#c9-revisión-humana-pendiente)) |
| Fuera de alcance | No cuenta para el veredicto | Comportamiento legacy, acuerdo documentado, otro ticket |

Fuente: `reglas-qa.md` (Evidencia), `qa-sin-correos-ni-notificaciones.md`, `rotacion-secretos-pendiente-no-rechaza.md`.

## C1. El veredicto se decide solo por lo que reporta el ticket

- **Qué:** el ✅/❌ cubre solo el problema que el ticket reporta y su regresión directa. Los hallazgos extra son **observaciones** con prioridad y no bloquean, aunque el ticket tenga CA amplios como "revisar los demás endpoints" o "decidir si se corrige en legacy".
- **Por qué:** en AGSVK-5443 (29/10/2026) el fix de timbrar funcionaba, pero se marcó ❌ por el endpoint de cancelar (mismo patrón) y por una decisión pendiente sobre legacy; Esteban lo corrigió.
- **Cómo aplicar:** tabla de casos solo con lo reportado y su regresión directa; después, tabla de observaciones ([formato](evidencias-y-reportes.md#comentarios-en-jira)). Para cómo se prueba más allá del CA, ver [P2](principios.md#p2-no-limitarse-al-ca-literal-al-probar).

## C2. Observaciones con prioridad

| Prioridad | Cuándo |
|---|---|
| Alta | Escribe datos reales o tiene efectos fiscales, alcanzable desde la UI |
| Media | Solo se alcanza por API |
| Baja | Mensajes, textos, duplicados; pruebas automatizadas faltantes; exclusiones por acuerdo |

Fuente: `alcance-qa-solo-lo-reportado.md`, `falta-test-automatizado-no-bloquea.md`, `alcance-acordado-por-dev.md`.

## C3. Alcance recortado por acuerdo documentado

- **Qué:** si el comentario del dev documenta que una **junta** o **producto** sacó algo del alcance (p. ej. "en la junta solo se habló del motivo"), los criterios se evalúan contra ese alcance; lo excluido **no** es ❌: va como observación Baja ("quedó fuera por acuerdo; si se retoma, ticket aparte").
- **También cuenta como acuerdo:** un comentario del autor del ticket o de producto en el mismo ticket (aunque sea anterior al del dev) que ya resuelve ese punto.
- **Por qué:** en AGSVK-5474 (2026-11-03) se rechazó por "comentario obligatorio" aunque el dev había escrito que la junta lo sacó; pasó a Aprobado. En AGSVK-5586 (18/11/2026) se rechazó por "Olvidé mi contraseña" ignorando que el autor del ticket (producto) había comentado que el reseteo en sitios cancelados/suspendidos no afecta; pasó a Aprobado.
- **Cómo aplicar:** antes del veredicto, leer las secciones "Pendiente de confirmar" del dev **y** los comentarios de producto, cruzarlos, y agregar una sección **"Alcance revisado"** en el comentario de resultados.

## C4. "Pendiente de confirmar" del dev no es acuerdo

- **Qué:** si el dev excluye **por su cuenta** algo que un CA pide y lo deja "pendiente de confirmar" (sin junta ni acuerdo con producto), el CA sigue vigente: si no se cumple, ❌ con pasos y esperado.
- **Por qué:** en AGSVK-5615 (18/11/2026) se aprobó con observaciones porque el dev dijo que las altas de ingresos no se registraban en la bitácora ("pendiente de confirmar"), pero el CA1 pedía el identificador también en «Nuevo». Esteban pidió rechazarlo.
- **Cómo aplicar:** solo un acuerdo documentado (C3) recorta alcance. Excepciones: [C6](#c6-falta-de-prueba-automatizada-no-bloquea) y [C10](#c10-secretos-fuera-del-código-con-rotación-pendiente).

## C5. Ticket sin descripción ni criterios

- **Qué:** si el ticket solo trae título y comentario del dev, se juzga por el **objetivo evidente** del título, no por cada detalle que el dev mencionó. Escenarios forzados (bloquear el servidor, mocks, timeouts) que fallen van como observación con prioridad, no como rechazo.
- **Por qué:** en AGSVK-5791 (01/12/2026) se rechazó porque los fallos de red salían como `unknown`; el ticket solo era para registrar errores que no son de conexión. Pasó a ✅ con observaciones.

## C6. Falta de prueba automatizada no bloquea

- **Qué:** si el único criterio que falla es "agregar prueba e2e / test de jest" y el comportamiento se verificó en vivo, ✅ con observación Baja.
- **Por qué:** en AGSVK-5836 (27/11/2026) se marcó ❌ por faltar el e2e (CA2); Esteban: si solo falta el test, se aprueba.
- **Cómo aplicar:** excepción a C4 **solo** para CAs de pruebas automatizadas; los CAs de comportamiento siguen siendo bloqueantes.

## C7. Bug del backend en un ticket de front

- **Qué:** si el ticket es de front (Angular) y el front cumple (p. ej. bloquea el caso), un defecto que solo se ve llamando a la API o que es responsabilidad de Nest **no** cuenta para el veredicto del ticket de front.
- **Por qué:** en AGSVK-5492 (17/11/2026, importar egresos) se rechazó por un "todo o nada" roto en Nest; el front lo filtraba bien.
- **Cómo aplicar:** separar en el reporte qué es del front y qué del back. Antes de crear un bug nuevo, **buscar el ticket del back de la misma épica** (suele estar asignado al líder de QA): si el hallazgo viola un CA de ese ticket, va como resultado de QA ahí. Contexto de la épica en [control de egresos](../30-dominios/control-egresos/README.md).

## C8. Correos: formato y diseño

**C8a. Correo mal formateado = ❌ por UI/UX.** Si el ticket genera o cambia el texto de un correo (aunque sea interno, como las alertas de Monato) y se lee mal (párrafo largo centrado que mezcla datos e instrucciones) y se puede arreglar en el código del ticket, el veredicto es ❌ por UI/UX del correo, no una observación Baja.
- **Por qué:** en AGSVK-5843 (MON-9b, 30/11/2026) se propuso como observación baja y Esteban lo cambió a rechazo después de ver el correo.
- **Cómo aplicar:** capturar el HTML real con un Mailgun falso (sin enviar, ver [seguridad](seguridad-y-restricciones.md#s6-correos-y-notificaciones)), revisar cómo se ve, ubicar la función que arma el texto y adjuntar un **prototipo probado** sobre la misma plantilla: alineado a la izquierda, título, tabla de datos y "Qué hacer" en viñetas. **Sin contenedores dentro de la tarjeta de la plantilla** (ni borde, ni fondo, ni franja de color): ahí solo tablas o texto.
- **Matiz (AGSVK-5860, 04/12/2026):** si el ticket solo cambia la plantilla de fuera o inserta un dato y el texto mal formateado viene de tickets anteriores, queda como **observación con propuesta adjunta** (HTML + PNG), no ❌. Si el defecto es solo de la plantilla compartida y el ticket no la toca, preguntar antes de rechazar.

**C8b. Correos en celular: manda el diseño, no la redacción literal del CA.** En el rediseño de correos con tablas (aviso de cobro AGSVK-5542/5737), el criterio de celular se valida como **sin scroll horizontal y ajustado a la pantalla**. Aunque el CA diga "cada concepto como bloque apilado", los diseños del diseñador eran solo tabla, y una tabla de ancho fijo que el cliente de correo encoge (Gmail Android) es válida. Letra chica a 320 dp = observación.
- **Por qué:** el 27/11/2026 se rechazó AGSVK-5737 por no apilar; Esteban aclaró que el diseño es solo tabla y que lo que importa es que no haya scroll horizontal. Pasó a ✅.
- **Cómo aplicar:** comparar contra el diseño antes que contra la redacción literal del CA. Probar en Gmail Android del emulador a 392 y 320 dp: si deslizar de lado cambia de conversación, no hay scroll horizontal ([estrategia móvil](../50-estrategias-prueba/mobile/README.md)). ‹pending-validation: la fuente dice que "probablemente" aplica igual al estado de cuenta, AGSVK-5543›

## C9. Revisión humana pendiente

- **Qué:** los casos visuales van marcados **⚠️ Requiere revisión humana** con la lista concreta de qué mirar y contra qué. Mientras la persona no lo revise, no se da ✅ a esa parte ni se recomienda pasar a *Por liberar*.
- **Cuándo se quita:** cuando el operador confirma que ya revisó lo visual (p. ej. "ya lo waché"), se quita la ⚠️ y el veredicto queda ✅.
- Fuente: `revision-humana-si-hay-front.md`, `adjuntar-evidencia-jira-chrome.md`. Regla completa en [P9](principios.md#p9-lo-que-una-persona-ve-requiere-revisión-humana).

## C10. Secretos fuera del código con rotación pendiente

- **Qué:** en tickets de secretos en el código, si el código ya no los tiene y los módulos funcionan, el veredicto es **✅ código / ⏸ rotaciones**, no ❌.
- **Por qué:** en AGSVK-5620 (04/12/2026) se rechazó por AC-4 porque un secreto del CRM seguía vigente; Esteban lo cuestionó ("ya no están en el código"). La rotación es un paso operativo fuera del PR (servidores, paneles de terceros, otros repos; rotar el del CRM exige cambiarlo a la vez en el `.env` de crm-nest y en PHP).
- **Cómo aplicar:** tabla de pendientes (qué, responsable, cómo se valida) para que el ticket no se cierre sin rotar. Probar que "el secreto anterior sigue sirviendo" sí vale como evidencia del pendiente. Si el dev pegó secretos en un canal de chat, listarlo como pendiente de re-rotación, **sin valores** ([S9](seguridad-y-restricciones.md#s9-secretos-y-credenciales)).

## C11. Tipo de ticket: Error solo si está en producción

- **Qué:** al levantar un ticket en Jira, el tipo **Error** solo se usa si el problema ya está en producción (webapp.vivook.com). Si la pantalla o flujo afectado solo existe en test (test.vivook.com / api-test, sin liberar), se crea como **Tarea**, aunque el comportamiento esté mal. Es regla general.
- **Por qué:** el 01/12/2026 se creó AGSVK-5877 (delimitador CSV según el separador decimal) como Error; la pantalla de importación solo estaba en test. Esteban lo cambió a Tarea.
- **Cómo aplicar:** antes de elegir el tipo, confirmar si lo afectado ya está en webapp.vivook.com. Que el legacy PHP tenga el mismo comportamiento **no** lo vuelve Error del ticket nuevo ([regresion-y-legacy](regresion-y-legacy.md)).

## C12. Lo que no es observación

| Situación | Por qué no | Fuente |
|---|---|---|
| El cambio no está en `master` durante QA | El PR a `master` va después de aprobar en test | `flujo-test-antes-de-master.md` |
| CRM ya en `main` antes de QA | `main` = crm3 | `reglas-qa.md` |
| App móvil sin PR o rama atrás de `master` | Liberaciones de mobile distintas | `reglas-qa.md` |
| Nest más estricto que legacy para cerrar un bug | Es mitigación | [L2](regresion-y-legacy.md#l2-migraciones-replican-el-legacy) |
| Definición que no cuadra entre ticket, código y otro ticket | Pregunta para producto | [P7](principios.md#p7-una-definición-que-no-cuadra-no-es--del-dev) |

## C13. ¿Un fallo aquí cambia el veredicto de este ticket?

Antes de numerar un caso, pregúntalo. Si la respuesta es no, el caso va a **Regresión** u **Observación**, no a la tabla de casos del ticket; si otro ticket lo declara fuera de alcance, se respeta (y no se convierte en un caso que escribe). En AGSVK-5190 un plan automático numeró como casos propios la atribución de otro ticket, el reagendado que DEM-4 declaraba fuera de alcance y un marcado manual en el CRM de producción. ‹documented · qa-review-text/mejoras-auto-qa-AGSVK-5190.md §5 · 2026-10-31›

## C14. No inventar nombres de tablas, pantallas ni eventos

Un nombre tomado de un comentario con errores de dedo no se usa como hecho: se verifica contra el código o contra revisiones previas; si no se puede, `<pendiente: …>`. El comentario del dev es una pista, no la especificación, cuando el código dice otra cosa. ‹documented · qa-review-text/mejoras-auto-qa-AGSVK-5190.md §2 y §7 · 2026-10-31›

## Criterio de salida

- **Aprobado (→ Por liberar):** pasan los casos de lo reportado; si hay revisión humana, solo después de que la persona la haga.
- **Rechazado:** falla lo reportado o un CA vigente (C4), regresión contra legacy o brecha de seguridad ([L2](regresion-y-legacy.md#l2-migraciones-replican-el-legacy)), correo mal formateado arreglable en el ticket (C8a).
- **Pendiente:** casos que envían correos/notificaciones a terceros, rotaciones, acciones que esperan autorización.
