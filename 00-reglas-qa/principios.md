---
id: qa-principios
title: Principios de QA en Vivook
category: qa-rule
domain: null
projects: []
tags: [principios, metodo, bug-vs-esperado, alcance, cobertura]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/reglas-qa.md
    note: reglas 2 a 10 (qué es bug, revisión humana, CSV/Excel)
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
    note: método para decidir si algo es bug (reglas 1-6), trampa de la superficie real, ACs de contrato
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/protocolos.md
    note: ruido del escáner de endpoints y ACs que verifican contrato
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/por-que-existe.md
    note: por qué la ejecución contra el legacy y el rol equivocado encuentran lo que el code review no ve
  - type: repo-doc
    reference: repo-vivook-qa-docs/docs/practicas-de-trabajo.md
    note: reportar estado real, buscar antes de implementar, captura anotada
  - type: memory
    reference: mem-qa-review/replicar-bug-natural-no-forzado.md
  - type: memory
    reference: mem-qa-review/excel-csv-validar-formato.md
  - type: memory
    reference: mem-qa-review/revision-humana-si-hay-front.md
documented_at: 2026-12-01
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [qa-criterios-y-veredictos, qa-regresion-y-legacy, qa-seguridad-y-restricciones, qa-flujo-de-qa, qa-evidencias-y-reportes]
---

# Principios de QA en Vivook

Reglas transversales para decidir **qué probar** y **si algo es bug**. Salieron de revisiones reales que se reportaron mal; cuando un caso choca con una de ellas, gana la regla. Los veredictos (✅/❌/⏸) se detallan en [criterios-y-veredictos.md](criterios-y-veredictos.md); la comparación con legacy en [regresion-y-legacy.md](regresion-y-legacy.md); lo que no se debe tocar en [seguridad-y-restricciones.md](seguridad-y-restricciones.md).

## Mapa rápido

| # | Principio | Detalle |
|---|---|---|
| P1 | Confirmar qué superficie es "producción" antes de comparar | abajo |
| P2 | No limitarse al CA literal al **probar** (sí al **decidir el veredicto**) | abajo y [criterios](criterios-y-veredictos.md#c1-el-veredicto-se-decide-solo-por-lo-que-reporta-el-ticket) |
| P3 | Editable ≠ requerido | abajo |
| P4 | Priorizar lo que se alcanza desde la UI | abajo |
| P5 | Matrices, no un caso | abajo |
| P6 | Verificar lo "visual" antes de reportarlo | abajo |
| P7 | Una definición que no cuadra es pregunta para producto, no ❌ del dev | abajo |
| P8 | Contrastar contra legacy antes de llamarlo regresión | [regresion-y-legacy.md](regresion-y-legacy.md) |
| P9 | Lo que una persona ve requiere revisión humana | abajo |
| P10 | Todo CSV/Excel se valida en Excel real | abajo |
| P11 | "Replicar" un bug = que ocurra solo | abajo |
| P12 | Recorrer con el rol equivocado | abajo |
| P13 | Los ACs automatizados verifican contrato y estructura, no texto | abajo |
| P14 | Un diff de escáner con `{length,sample,type}` es ruido | abajo |
| P15 | Reportar estado real, no visión | abajo |
| P16 | Buscar antes de implementar; captura anotada manda | abajo |

## P1. Confirmar qué superficie es "producción"

- **Qué:** Vivook convive en tres superficies (Angular, Mithril, PHP) y dos backends (ver [arquitectura-general](../10-plataforma/arquitectura-general.md)). Que una pantalla exista en Angular no significa que el menú la abra: la ruta real puede seguir en Mithril, con otro backend y otros datos.
- **Por qué:** se auditó un facelift de Estado de Cuenta una sesión entera contra la pantalla Angular cuando la enlazada en el menú era la Mithril; hubo que rehacerlo.
- **Cómo aplicar:** antes de comparar contra "producción", abrir la pantalla **desde el menú** y anotar la URL y el backend que responde. Para qué superficie es la referencia vigente, ver [regresion-y-legacy.md](regresion-y-legacy.md#l3-angular-es-la-referencia-actual).
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` (la trampa más cara), `skill-plan-de-pruebas-vivook/referencia/reglas-qa.md` regla 7.

## P2. No limitarse al CA literal al probar

- **Qué:** si el CA dice "abre el formulario con los datos correctos", igual se prueba Guardar. Lo que cualquier usuario haría en esa pantalla entra al plan. "No forma parte de esta migración" se lee como "no verifiques que apunte a Nest", no como "no verifiques que funcione".
- **Por qué:** un CA que pide probar X no dice "no pruebes Y" cuando Y es el uso normal de la pantalla.
- **Cómo aplicar:** el plan cubre el flujo natural de la pantalla tocada y su regresión directa. Lo que se encuentre **fuera** de lo que el ticket reporta no bloquea: va como observación con prioridad (ver [C1](criterios-y-veredictos.md#c1-el-veredicto-se-decide-solo-por-lo-que-reporta-el-ticket)). ‹inferred: la conciliación entre "probar más allá del CA" y "veredicto solo por lo reportado" es lectura conjunta de ambas fuentes›
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` método regla 2; `reglas-qa.md` regla 2.

## P3. Editable ≠ requerido

- **Qué:** son dos preguntas distintas: ¿bloquea el envío? (`aria-required`) y ¿debería poder tocarse? (`aria-disabled` o que ni exista en el DOM).
- **Por qué:** un campo puede pasar "no es requerido" y aun así ser falla de paridad porque en el legacy ni se renderiza.
- **Cómo aplicar:** en formularios, un caso para requerido y otro para editable/visible, comparando con el legacy cuando es migración.
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` método regla 3; `reglas-qa.md` regla 3.

## P4. Priorizar lo que se alcanza desde la UI

- **Qué:** un estado roto que solo se logra forzando la API (saltándose pasos que el front siempre encadena) se reporta, pero con menos prioridad que algo que cualquiera encuentra usando el formulario.
- **Cómo aplicar:** en la tabla de observaciones, lo alcanzable solo por API va como prioridad Media (ver escala en [C2](criterios-y-veredictos.md#c2-observaciones-con-prioridad)).
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` método regla 4; `reglas-qa.md` regla 4; `mem-qa-review/alcance-qa-solo-lo-reportado.md`.

## P5. Matrices, no un caso

- **Qué:** formas de pago, fechas, montos con y sin centavos, comas, valores límite. Un caso feliz no es cobertura.
- **Cómo aplicar:** cada campo de dinero/fecha/catálogo del cambio se prueba con su matriz; en endpoints, un caso por filtro y combinación (ver [estrategia de API](../50-estrategias-prueba/api/README.md)).
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` método regla 5; `reglas-qa.md` regla 5; `skill-test-plan/SKILL.md` (exhaustivo por endpoint).

## P6. Verificar lo "visual" antes de reportarlo

- **Qué:** símbolo de moneda, textos e idioma pueden ser configuración del condominio, no bugs. Un dataset de una fila no prueba que un filtro esté roto.
- **Cómo aplicar:** revisar la configuración del condo (p. ej. Datos financieros) y probar con más de un registro antes de reportar.
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` método regla 6; `reglas-qa.md` regla 6.

## P7. Una definición que no cuadra no es ❌ del dev

- **Qué:** si el ticket, el código y otro ticket dicen cosas distintas, es una **pregunta para producto**, no un rechazo.
- **Cómo aplicar:** va a "Preguntas abiertas" del plan con el dato que la origina.
- **Fuente:** `reglas-qa.md` regla 8; plantilla en `skill-plan-de-pruebas-vivook/referencia/plantilla-plan.md`.

## P9. Lo que una persona ve requiere revisión humana

- **Qué:** si el ticket produce algo visible requiere revisión de una persona, no solo de IA, **aunque diga "solo backend"** o tenga etiqueta `backend`/`api`. Cuenta la **salida**, no el repo: pantallas (Angular, Mithril, PHP, app móvil), PDF e impresos (pólizas, cheques, recibos, avisos de cobro, estados de cuenta), plantillas y exportables CSV/Excel, correos HTML, plantillas de WhatsApp/push con formato y cualquier endpoint que genere un archivo para descargar o imprimir.
- **Reparto:** la IA verifica datos, textos, cálculos, posiciones medidas y paridad de campos. La persona da el veredicto de cómo se ve: maquetación, márgenes, ancho de hoja, alineación, jerarquía, responsive, cómo abre en Excel o imprime.
- **Por qué:** el 30/11/2026 se colaron AGSVK-5486/5500, tickets "de Nest" que generaban el PDF de la póliza: se aprobaron por datos, folio e importe con letra, pero nadie miró la hoja; el recuadro del cheque no ocupaba el ancho y los márgenes no eran los del legacy (se reportó después en AGSVK-5851). Esteban pidió que sea regla general.
- **Cómo aplicar:** ver el paso 0 del [flujo](flujo-de-qa.md#paso-0-avisar-si-requiere-revisión-humana), el estado ⚠️ en [criterios](criterios-y-veredictos.md#c9-revisión-humana-pendiente) y el formato en [evidencias](evidencias-y-reportes.md).
- **Fuente:** `mem-qa-review/revision-humana-si-hay-front.md` (2026-11-30); `reglas-qa.md` regla 9.

## P10. Todo CSV/Excel se valida en Excel real

- **Qué:** en cada ticket que descargue o importe un CSV/Excel (plantillas, exportables) se valida el **formato**, no solo el contenido, en **los dos** separadores decimales del condominio (Panel admin › Datos financieros; se cambia temporalmente y se regresa).
- **Casos obligatorios del plan:**

| Caso | Qué revisar | Antecedente |
|---|---|---|
| Doble clic en Excel es-MX (separador de lista `,`) | ¿Separa columnas? Con el condo en coma decimal el archivo sale con `;` y abre todo en la columna A | AGSVK-5877 |
| Celdas cortadas | Textos con coma (cuenta tipo "Banco - 2,000.00", comentarios) no se parten en dos celdas | — |
| Acentos y ñ | BOM UTF-8; la línea `sep=;` rompe los acentos | — |
| Ceros a la izquierda y números largos | Forma de pago `03` → Excel la deja en `3` y el importador la rechaza; Id y cuentas largas en notación científica; fechas `dd/mm/aaaa` que no se inviertan | AGSVK-5876 |
| Ida y vuelta | Abrir, capturar, guardar como "CSV UTF-8" e importar ese archivo con `soloValidar`; Excel guarda con **su** separador, no el del condo; si el importador lo rechaza, se reporta | — |
| Espacio para capturar | La plantilla no estorba la captura (p. ej. catálogos debajo del encabezado dejando una sola fila) | AGSVK-5850 |

- **Por qué:** el 01/12/2026 las plantillas de CxP y pagos abrían en una sola columna con el condo de pruebas de Oaxaca en coma decimal; se creyó que eran los catálogos y era el delimitador (AGSVK-5702/5850/5876/5877). Esteban pidió revisarlo en cada Excel.
- **Cómo aplicar:** por COM (PowerShell `Excel.Application`) se puede abrir, leer celdas y `SaveAs(..., 62)` (CSV UTF-8) para dejar evidencia; la revisión visual final sigue siendo humana (P9). Dominios afectados: [cuentas por pagar](../30-dominios/cuentas-por-pagar/README.md), [pagos](../30-dominios/pagos/README.md).
- **Fuente:** `mem-qa-review/excel-csv-validar-formato.md` (2026-12-01); `reglas-qa.md` regla 10.

## P11. "Replicar" un bug = que ocurra solo

- **Qué:** cuando se pide "tratar de replicar" un bug intermitente o dependiente del dispositivo, la pregunta es si ocurre **por sí solo** en condiciones reales (p. ej. que Android mate el proceso por falta de RAM). Forzar la causa (`adb shell am kill`, "No conservar actividades") solo confirma el mecanismo; no es "replicado".
- **Por qué:** en AGSVK-5293 (09/11/2026) se reportó "reproducible" por haber forzado el kill y se abrió una pregunta de producto sobre guardar borradores; Esteban aclaró que eso no era lo que se quería probar y que, si no se replica de forma natural, basta el logger que agregó el dev (`low_end_device`).
- **Cómo aplicar:** en el resultado, separar "se replicó de forma natural: sí/no" de "mecanismo confirmado forzándolo"; si no se replica de forma natural, ese es el resultado principal. No convertir efectos colaterales (pérdida de datos posterior) en CA ni en pregunta de producto si el ticket no pidió ese fix. Estrategia móvil en [50-estrategias-prueba/mobile](../50-estrategias-prueba/mobile/README.md).
- **Fuente:** `mem-qa-review/replicar-bug-natural-no-forzado.md` (2026-11-09).

## P12. Recorrer con el rol equivocado

- **Qué:** recorrer módulos con un perfil que no debería entrar (vigilante, residente) es una clase de defecto que ninguna revisión habitual busca.
- **Por qué:** así aparecieron fallas de autorización (panel del administrador alcanzable por URL directa con perfiles sin permiso y respuesta 200 del backend, credenciales de hardware en respuestas del API, envío masivo sin confirmación). El detalle de esos hallazgos vive en [roles-y-permisos](../10-plataforma/roles-y-permisos.md). ‹historical · repo-vivook-qa-docs/docs/por-que-existe.md · 2026-10-22›
- **Cómo aplicar:** en tickets que tocan permisos o endpoints sensibles, incluir un caso con un rol sin permiso y uno con token de otro condo (aislamiento multi-tenant), como en el bloque "Transversal" de la [estrategia de API](../50-estrategias-prueba/api/README.md).
- **Fuente:** `repo-vivook-qa-docs/docs/por-que-existe.md` §4; `skill-test-plan/template.md` (T1/T2).

## P13. Los ACs automatizados verifican contrato y estructura

- **Qué:** un AC (o spec) que falla porque cambió una etiqueta es un AC mal escrito.
- **Cómo aplicar:** al escribir criterios o specs, afirmar sobre contrato, columnas, `col-id`, estados; no sobre el texto exacto. Esto no aplica a la revisión de textos que el ticket mismo cambia.
- **Fuente:** `repo-vivook-qa-docs/CLAUDE.md` (Convenciones); `repo-vivook-qa-docs/docs/protocolos.md` (NEMESIS).

## P14. Un diff de escáner con `{length,sample,type}` es ruido

- **Qué:** el escáner de endpoints resume como `object:{length,sample,type}` los cuerpos que no logra describir, y eso oscila entre corridas. Un "MODIFICADO" con esa forma en cualquiera de los dos lados **no** es cambio de contrato. Sí valen los `NUEVO` (sobre todo si el host pasa de `api-vvk` a `api-nst`: es una migración) y los `MODIFICADO` que nombran campos concretos.
- **Cómo aplicar:** antes de reportar uno de esos, comparar los cuerpos reales. Herramienta en [playwright-web](../50-estrategias-prueba/playwright-web/README.md).
- **Fuente:** `repo-vivook-qa-docs/docs/protocolos.md` (barrido del 2026-09-11).

## P15. Reportar estado real, no visión

- **Qué:** al preparar material para terceros, separar lo **cerrado y verificado**, lo **construido sin validar** y lo **roadmap sin fecha**. "Fase 1 completada" significa construido, no que funcione en el pipeline de nadie.
- **Por qué:** presentar lo segundo como lo primero cuesta credibilidad.
- **Fuente:** `repo-vivook-qa-docs/docs/practicas-de-trabajo.md`.

## P16. Buscar antes de implementar; la captura anotada manda

- **Buscar antes:** antes de escribir un selector, flujo o script, `grep` en el framework de QA: `test/` es la fuente de selectores validados y `scripts/` la de flujos. Se perdió una sesión reimplementando un borrado masivo de posts que ya existía. No crear un proyecto Playwright paralelo (ver [flujo](flujo-de-qa.md#dónde-vive-el-trabajo)).
- **Captura anotada:** si el feedback visual no converge tras una o dos rondas, pedir una captura con marcas encima; esa referencia manda sobre cualquier medición propia (si dice que dos elementos están desalineados, un `getComputedStyle()` que diga lo contrario significa que se mide la cosa equivocada).
- **Fuente:** `repo-vivook-qa-docs/docs/practicas-de-trabajo.md`; `mem-qa-review-claude/qa-workspace-folder.md`.
