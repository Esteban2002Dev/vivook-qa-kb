---
id: qa-seguridad-y-restricciones
title: Seguridad de datos y operaciones restringidas durante QA
category: qa-rule
domain: null
projects: []
tags: [seguridad, produccion, operaciones-prohibidas, datos-de-prueba, notificaciones, secretos]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
    note: sección "Seguridad de datos (qué no hacer al probar)"
  - type: memory
    reference: mem-qa-review/cfdi-test-sin-sandbox.md
  - type: memory
    reference: mem-qa-review/monato-sin-acciones-destructivas.md
  - type: memory
    reference: mem-qa-review/panel-staff-canal-whatsapp.md
  - type: memory
    reference: mem-qa-review/no-usar-daniel-maximiliano-ramirez.md
    note: descrita de forma genérica; detalle en restricted/reglas-datos.md
  - type: memory
    reference: mem-qa-review/qa-sin-correos-ni-notificaciones.md
  - type: memory
    reference: mem-qa-review/qa-avisos-solo-a-esteban.md
  - type: memory
    reference: mem-qa-review/rotacion-secretos-pendiente-no-rechaza.md
  - type: memory
    reference: mem-qa-review/probar-en-ambiente-real-si-menos-15-min.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: BD del preview = producción, prefijo de datos de prueba, credenciales fuera de specs
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
    note: credenciales, cuenta dedicada, documentos compartidos, publicar afuera
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/protocolos.md
    note: script de envío masivo manda correos reales
  - type: repo-doc
    reference: repo-vivook-qa-docs/PLAYBOOK.md
    note: advertencia de envío real en Bola de Nieve
documented_at: 2026-12-03
verified_at: null
confidence: documented
status: conflict
sensitivity: internal
related: [qa-principios, qa-flujo-de-qa, qa-preferencias-del-operador, qa-criterios-y-veredictos]
---

# Seguridad de datos y operaciones restringidas

**Premisa:** no hay ambiente aislado. La base de test (test.vivook.com / api-test) y la de los previews de PR **es la de producción**: cualquier escritura es real y la pueden ver residentes. CRM (crm3) y el panel del canal de WhatsApp también son producción. Ver [ambientes](../10-plataforma/ambientes.md) y [entornos autorizados](../60-datos-qa/entornos-autorizados.md).

## Resumen de operaciones

| Operación | Regla | Sección |
|---|---|---|
| Escribir datos de prueba | Solo en el condo de QA autorizado y con nombre identificable | S1 |
| Timbrar o cancelar CFDI | Solo lo indispensable; preferir casos fallidos y código | S2 |
| CRM (crm3) | Solo oportunidades de QA; nada destructivo | S3 |
| Crons, backfills, endpoints masivos | No correr si no se pueden acotar a un registro de prueba | S4 |
| Pagos, compras (Stripe, timbres) | Los hace la persona, nunca el plan ni el agente | S5 |
| Enviar correos / notificaciones | No enviar; casos que envían = ⏸; captura local sin envío sí | S6 |
| Monato | Nada de bajas, cancelaciones ni borrados | S7 |
| Panel del staff del canal de WhatsApp | Solo lectura; cambios con OK previo | S8 |
| Secretos que aparezcan | Decir archivo y línea, nunca el valor | S9 |
| Datos de personas excluidas | No usar | S10 |
| Borrar datos de prueba | Decisión humana, nunca automática | S1 |
| Publicar afuera (Jira, canales) | Ver contradicción X1 | Contradicciones |
| Documentos compartidos en vivo | Descargar y parsear; no editar navegando | S11 |

## S1. Datos de prueba: dónde y cómo

- **Qué:** probar solo en el condo de QA (ver [entornos autorizados](../60-datos-qa/entornos-autorizados.md)) y con nombres que se identifiquen como prueba. En cada caso que escribe, el plan dice **qué se crea, dónde y quién lo ve**.
- **Borrado:** no hay borrado automático; borrar es una decisión humana.
- **Por qué:** lo que se escribe es visible para residentes reales.
- **Fuente:** `reglas-qa.md`; `repo-vivook-qa-docs/CLAUDE.md` (Convenciones). Prefijo: ver contradicción X2.

## S2. CFDI: no hay sandbox de timbrado

- **Qué:** en test.vivook.com cada timbre es un CFDI real ante el SAT y gasta timbres reales (confirmado por el operador el 2026-10-27). Timbrar o cancelar es irreversible y tiene efecto fiscal.
- **Cómo aplicar:** antes de timbrar, confirmar qué y cuántos. Lo que no se puede provocar en test (timeout, servicio caído, concurrencia exacta) se valida con los tests unitarios del PR y leyendo el diff; los casos negativos, en un condo **sin timbres** (confirmar antes que el emisor siga sin timbres); masivos solo si el condo no tiene pendientes o por código; **a lo más un** timbrado exitoso y sobre una factura que de todos modos había que timbrar. Compras de timbres: la persona.
- Detalle de dominio y condos: [facturación CFDI](../30-dominios/facturacion-cfdi/README.md).
- **Fuente:** `cfdi-test-sin-sandbox.md` (2026-10-27), `reglas-qa.md`.

## S3. CRM es producción

- **Qué:** `crm-nest`/`crm-angular` no tienen ambiente de test: `main` = crm3. Solo oportunidades de QA; borrar oportunidades se valida por código o BD.
- Detalle: [proyecto CRM](../20-proyectos/crm/README.md). Fuente: `reglas-qa.md`.

## S4. Nada masivo que no se pueda acotar

- **Qué:** no correr crons, backfills ni endpoints masivos que no se puedan acotar a un registro de prueba. El criterio de "probar en el ambiente desplegado si tarda ≤ 15 min" ([flujo](flujo-de-qa.md#dónde-se-prueba)) es para **esperar** crons, no para dispararlos.
- Los scripts de generación de datos a escala del framework de QA incluyen uno que **envía estados de cuenta masivos con correos reales a residentes reales**; antes de correrlo hay que tener claro a qué condominio apunta (en la práctica, cae en S6). Herramienta: [playwright-web](../50-estrategias-prueba/playwright-web/README.md).
- **Fuente:** `reglas-qa.md`; `repo-vivook-qa-docs/docs/protocolos.md`; `repo-vivook-qa-docs/PLAYBOOK.md`.

## S5. Pagos y compras

Pagos y compras (Stripe, timbres) los hace la persona, no el plan ni el agente. Fuente: `reglas-qa.md`, `cfdi-test-sin-sandbox.md`.

## S6. Correos y notificaciones

- **Qué:** durante QA no mandar correos ni notificaciones (recibos, alertas, "Enviar recibos de pago", push, WhatsApp). Si un caso consiste en enviar algo, se marca **⏸ pendiente** y se reporta así. Capturar localmente con un Mailgun falso que no envía nada **sí** vale para verificar contenido.
- **Matiz posterior (2026-12-03):** las notificaciones que **solo** le llegan al operador (su usuario/número de QA) sí se pueden correr, también de noche; las que llegan a cualquier otra persona quedan ⏸ y se retoman a las 6:00 (ver [preferencias](preferencias-del-operador.md#avisos-solo-al-operador) y contradicción X3).
- **Cómo aplicar:** antes de ejecutar un caso, revisar si dispara correo o notificación real y **a quién** le llega (p. ej. viviendas cuyo único residente es el operador).
- **Fuente:** `qa-sin-correos-ni-notificaciones.md` (2026-11-13, a mitad del QA de AGSVK-5564 / MON-9); `qa-avisos-solo-a-esteban.md` (2026-12-03, AGSVK-5642).

## S7. Monato: nada destructivo

- **Qué:** en cualquier prueba de Monato no ejecutar acciones que den de baja, cancelen, borren o destruyan (CLABEs, condominios, cuentas, pagos, alertas). Si un caso lo requiere o parece delicado, avisar al operador y esperar.
- **Cómo aplicar:** preferir GET y simulaciones locales. Detalle en [proyecto Monato](../20-proyectos/monato/README.md).
- **Fuente:** `monato-sin-acciones-destructivas.md` (pedido el 2026-12-01 durante AGSVK-5862).

## S8. Panel del staff del canal de WhatsApp

- **Qué:** el panel del staff (`asistente.vivook.com/staff`, «Gestor de WhatsApp») es producción y varios condominios lo usan en la prueba piloto; si se mueve la configuración, rehacerla en Meta es muy laborioso.
- **Reglas:**

| Regla | Detalle |
|---|---|
| Solo lectura por omisión | Pedir autorización **antes** de cualquier cambio (incluso encender/apagar un módulo) y decir qué se va a cambiar |
| Nunca destructivo | No borrar, suspender ni cancelar nada |
| Condos tocables | Solo Chapultepec (11597), Maqcondo y Residencia Flamingos (226033); Las Nuevas Vegas solo si el operador lo dice |
| Cómo leer sin tocar | `GET /condos` (trae `modulos` de cada condominio) y `GET /condos/:id/events` (bitácora), con la sesión ya iniciada por el operador en el navegador (el token vive en `localStorage.vw_token` de esa pestaña; nunca copiar su valor a documentos) |

- **Por qué:** lo pidió el 02/12/2026 en AGSVK-5849 (K11) tras una indicación de producto que pedía mucho cuidado.
- Detalle del canal: [proyecto Aria](../20-proyectos/aria/README.md).
- **Fuente:** `panel-staff-canal-whatsapp.md`.

## S9. Secretos y credenciales

- **Secretos encontrados** en código o logs: se le dicen a la persona en la respuesta (archivo y línea, **sin el valor**), nunca se copian al plan ni a Jira. Si un dev pega secretos en un canal de chat, se lista como pendiente de re-rotación sin valores ([C10](criterios-y-veredictos.md#c10-secretos-fuera-del-código-con-rotación-pendiente)).
- **Credenciales de pruebas:** nunca en un spec; van en archivos ignorados por git y en CI como secreto. El riesgo a cuidar sin excepción es la **exposición**: que las credenciales vivan en un secreto del entorno y nunca sean visibles ni copiables desde la interfaz que use la persona.
- **Identidad:** existe una cuenta de QA dedicada con permisos de administrador para el condo de pruebas principal; usarla en CI. Correr la suite con la cuenta personal de alguien deja cada escritura en producción a su nombre.
- **Fuente:** `reglas-qa.md`; `repo-vivook-qa-docs/CLAUDE.md`; `repo-vivook-qa-docs/docs/practicas-de-trabajo.md`; `rotacion-secretos-pendiente-no-rechaza.md`.

## S10. Personas excluidas de las pruebas

- **Qué:** existe al menos una persona real (residente de un condominio de pruebas) con la que **no** se hace ninguna acción: no usar su vivienda, sus pagos ni sus datos, ni como dato de prueba, ni en consultas. Incluye un ingreso por transferencia del que esa persona es ordenante.
- **Por qué:** lo pidió el operador el 2026-11-11, después de un QA (AGSVK-5562) en el que se usaron esa vivienda y ese pago (solo lectura, sin notificaciones).
- **Cómo aplicar:** si los datos de prueba que propone el dev (p. ej. en Monato) apuntan a esa persona, avisar al operador y pedir otros datos antes de tocar nada. Identificadores: ‹dato restringido: ver restricted/reglas-datos.md›.
- **Fuente:** `no-usar-daniel-maximiliano-ramirez.md` (2026-11-12).

## S11. Documentos compartidos en vivo

- **Qué:** para extraer datos de una hoja compartida, descargarla y parsearla (`openpyxl`, `pandas`), no navegarla con clics. El navegador en vivo sirve para explorar estructura, no para transcribir.
- **Por qué:** Google Sheets se renderiza en canvas; un clic cayó en A1 y sobrescribió el título de un módulo en un documento del equipo (autoguardado; se recuperó con Ctrl+Z por suerte).
- **Fuente:** `repo-vivook-qa-docs/docs/practicas-de-trabajo.md`.

## Contradicciones

| # | Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|---|
| X1 | "Publicar hacia afuera requiere aprobación explícita": nunca comentar en Jira sin que una persona lo apruebe (`repo-vivook-qa-docs/docs/practicas-de-trabajo.md`, 2026-10-22) | Publicar el plan en Jira y ejecutar sin pedir confirmación (`mem-qa-review/flujo-link-ticket-jira.md`, 2026-11-09) | Instrucción posterior y explícita del operador para sus sesiones | pendiente (también en [flujo](flujo-de-qa.md#contradicciones)) |
| X2 | Prefijo de datos de prueba `[PRUEBA QA]` (`repo-vivook-qa-docs/CLAUDE.md`, 2026-10-22) | Nombres tipo `QA AGSVK-XXXX …` (`skill-plan-de-pruebas-vivook/referencia/reglas-qa.md`, 2026-12-01) | Uno es convención del framework automatizado; el otro de QA manual por ticket | pendiente |
| X3 | No mandar correos ni notificaciones, "aunque sea a alias de QA" (`qa-sin-correos-ni-notificaciones.md`, 2026-11-13) | Las notificaciones que solo le llegan al operador sí se pueden correr; a terceros, ⏸ hasta las 6:00 (`qa-avisos-solo-a-esteban.md`, 2026-12-03) | Evolución: la segunda es posterior y más específica; no está claro si cubre correos a alias de QA | pendiente |
| X4 | No construir guardarraíles a nivel de acción (listas de operaciones prohibidas); el alcance de la cuenta y el condo de pruebas ya delimitan lo seguro (`practicas-de-trabajo.md`, 2026-10-22) | Listas explícitas de acciones prohibidas para el agente (Monato, panel del canal, CFDI, notificaciones; memorias de nov–dic 2026) | La primera habla del diseño de herramientas que operan la plataforma; las segundas son reglas de conducta del agente en QA manual con cuentas de alto alcance | pendiente |
