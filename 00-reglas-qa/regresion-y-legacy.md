---
id: qa-regresion-y-legacy
title: Regresión, paridad con legacy y migraciones
category: qa-rule
domain: null
projects: [web-angular, legacy-php-mithril, backend-node, backend-nest]
tags: [legacy, migracion, paridad, regresion, angular]
sources:
  - type: memory
    reference: mem-qa-review/migracion-paridad-legacy.md
  - type: memory
    reference: mem-qa-review/migraciones-replican-legacy.md
  - type: memory
    reference: mem-qa-review/angular-es-la-referencia-actual.md
  - type: memory
    reference: mem-qa-review/error-solo-si-esta-en-produccion.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
    note: regla 1 y su excepción
  - type: skill
    reference: skill-test-plan/SKILL.md
    note: paridad por endpoint y consumidores como regresión obligatoria
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: método regla 1 y trampa de la superficie real
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/por-que-existe.md
    note: lo que se rompe en una migración no lo ve una revisión de código
documented_at: 2026-12-01
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [qa-principios, qa-criterios-y-veredictos]
---

# Regresión, paridad con legacy y migraciones

Vivook migra de PHP/Mithril/`vivook2020-node` a Angular/Nest. El mapa de superficies y backends está en [arquitectura-general](../10-plataforma/arquitectura-general.md) y en los proyectos [legacy-php-mithril](../20-proyectos/legacy-php-mithril/README.md), [backend-node](../20-proyectos/backend-node/README.md), [backend-nest](../20-proyectos/backend-nest/README.md) y [web-angular](../20-proyectos/web-angular/README.md). Aquí solo van las reglas para clasificar hallazgos.

## Árbol de decisión

| Pregunta | Sí | No |
|---|---|---|
| ¿El ticket pide explícitamente corregir ese comportamiento (está en sus CA)? | Dentro de alcance aunque ya existiera en legacy → se evalúa normal (L1, excepción) | Siguiente pregunta |
| ¿El legacy se comporta igual con los mismos datos? | Observación "comportamiento legacy" (o *Fuera de alcance*; ticket de mejora aparte si vale la pena) | Siguiente pregunta |
| ¿Lo nuevo es peor que el legacy (regresión) o abre una brecha de seguridad? | ❌ | Siguiente pregunta |
| ¿Lo nuevo es más estricto para cerrar un bug? | Mitigación (se anota, no es diferencia) | Diferencia sin impacto: bug si es bug real; si no, observación para un siguiente ticket (lo decide QA) |

## L1. Contrastar contra legacy antes de llamarlo regresión

- **Qué:** si el comportamiento ya existía igual en el sistema anterior (Mithril, PHP, `vivook2020-node`), no bloquea el ticket. El criterio de éxito de un PR de migración es **paridad**, no saldar deuda técnica.
- **Por qué:** reportar como regresión un bug heredado genera fricción y resta credibilidad a los hallazgos que sí lo son. Ejemplo: AGSVK-5360 (29/10/2026), al presionar "Autorizado" en una solicitud de acceso al residente no le llegaba notificación; el dev confirmó que nunca se envió, ni en Node legacy ni en Nest. Se marcó fuera de alcance y el ticket pasó a *Por liberar* con el otro fix.
- **Excepción:** si el ticket pide corregir justo ese comportamiento, está dentro del alcance aunque existiera en legacy (ejemplo: AGSVK-5447, doble timbrado; ver [facturación CFDI](../30-dominios/facturacion-cfdi/README.md)).
- **Fuente:** `reglas-qa.md` regla 1; `repo-vivook-qa-docs/CLAUDE.md` método regla 1.

## L2. Migraciones replican el legacy

- **Qué:** el objetivo de una migración es pasar a tecnología nueva **replicando el comportamiento del legacy**, reforzando la seguridad y corrigiendo bugs y brechas. Si un hallazgo se comporta igual en el legacy **no es ❌**, aunque un CA de migración redactado en general parezca pedir otra cosa. Solo es ❌ si es **peor** que el legacy (regresión) o una **brecha**. Lo que Nest hace más estricto para cerrar un bug (p. ej. no editar un egreso de un periodo cerrado) se anota como **mitigación**.
- Si el legacy **no** hace algo (p. ej. confirmar/desconfirmar egreso no deja historial), la versión nueva debe hacer lo mismo; no se pide como cambio, queda como observación.
- **Por qué:** en AGSVK-5482 (09/11/2026) se marcó ❌ el CA3 porque Nest duplicaba un proveedor con mayúscula acentuada ("JARDINERÍA" vs "Jardinería"); al reproducirlo en `EgresoNuevo.php`, el PHP también duplicaba (y además con espacios de más). Esteban: si funcionaba así antes, debe funcionar igual ahora. La regla general la dio el 2026-11-09 al revisar las preguntas abiertas de AGSVK-5483 (Control de Egresos). Detalle del dominio en [control de egresos](../30-dominios/control-egresos/README.md).
- **Cómo aplicar:** ante cualquier falla o diferencia en un ticket de migración, **antes del veredicto** leer el código legacy (`vivook-php`, `vivook2020-node`) y reproducirlo en la pantalla legacy con los mismos datos. Antes de proponer una mejora o pregunta abierta, revisar cómo lo hace el legacy. Si en PHP no hay ambiente de test, ver [ambientes](../10-plataforma/ambientes.md).
- **Fuente:** `migracion-paridad-legacy.md` (2026-11-10), `migraciones-replican-legacy.md` (2026-11-10), `reglas-qa.md` regla 1.

## L3. Angular es la referencia actual

- **Qué:** para definir cómo funciona **hoy** una pantalla, la referencia es Angular en webapp.vivook.com (`vivook-angular`). PHP y Mithril son legacy: sus diferencias se anotan como comportamiento legacy, no como regla vigente. Si una función solo existe en PHP o Mithril, ahí manda el legacy.
- **Relación con L2:** en una migración **hacia** Angular, la paridad se mide contra el legacy; una vez en Angular, Angular es lo actual.
- **Por qué:** Esteban lo indicó el 11/11/2026 al revisar la ingeniería de requerimientos, donde PHP, Mithril y Angular discrepaban (p. ej. a quién se envía el estado de cuenta).
- **Ojo:** primero confirmar qué superficie abre el menú ([P1](principios.md#p1-confirmar-qué-superficie-es-producción)); una pantalla Angular desplegada pero no enlazada no es la vigente.
- **Fuente:** `angular-es-la-referencia-actual.md` (2026-11-12).

## L4. Regresión obligatoria en el plan

- La tabla de regresión del plan cubre las pantallas y flujos vecinos que el cambio toca.
- Si un endpoint migrado **ya** lo consume una pantalla (apunta al backend nuevo), esa pantalla es regresión obligatoria; si ninguna lo consume, se dice que solo se prueba por API.
- Cada endpoint migrado lleva su caso de paridad: mismo request → misma salida y efectos que la ruta legacy.
- **Fuente:** `skill-test-plan/SKILL.md` pasos 5 y 7; `plantilla-plan.md`.

## L5. Por qué importa ejecutar contra el legacy

Lo que se rompe en una migración no se ve en un diff: el código puede estar impecable y aun así perder movimientos de la vista (estado de cuenta que pide el periodo hasta un día antes de fin de mes y omite los del día 31), dejar funciones sin cruzar ("Nuevo descuento" en Mithril sin equivalente en Angular; confirmar/desconfirmar y editar por fila en Control de Ingresos) o dejar un módulo en inglés. Aparecen solo al ejecutar y comparar con lo anterior. ‹historical · repo-vivook-qa-docs/docs/por-que-existe.md · 2026-10-22› Los detalles de dominio están en [control de ingresos](../30-dominios/control-ingresos/README.md).

## L6. Legacy y tipo de ticket

Que el legacy tenga el mismo defecto no convierte en **Error** un ticket nuevo sobre una pantalla que solo está en test: el tipo se decide por si lo afectado ya está en producción ([C11](criterios-y-veredictos.md#c11-tipo-de-ticket-error-solo-si-está-en-producción)).

## Diferencia de nombres (no contradicción)

`reglas-qa.md` manda lo igual-al-legacy a la sección **Fuera de alcance** del plan; las memorias de migración lo llaman **observación "comportamiento legacy"**. Ambas son no bloqueantes; en el comentario de resultados se usa la tabla de observaciones y en el plan la sección Fuera de alcance.
