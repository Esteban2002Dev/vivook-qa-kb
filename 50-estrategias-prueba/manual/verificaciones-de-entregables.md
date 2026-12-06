---
id: strat-manual-entregables
title: Verificación de entregables (CSV/Excel, correos HTML, SEO técnico)
category: test-strategy
projects: [web-angular, backend-nest, marketing-seo]
tags: [excel, csv, correos, responsive, seo, indexacion, redirecciones, revision-humana]
sources:
  - type: memory
    reference: mem-qa-review/excel-csv-validar-formato.md
  - type: memory
    reference: mem-qa-review/correos-celular-tabla-sin-scroll.md
  - type: memory
    reference: mem-qa-review/seo-northstar-qa-herramientas.md
  - type: memory
    reference: mem-qa-review/app-beta-play-emulador.md
    note: densidades para Gmail Android
documented_at: 2026-12-04
verified_at: null
confidence: documented
status: current
sensitivity: internal
related: [strat-manual, strat-mobile, strat-playwright-web-tecnicas-navegador]
---

# Verificación de entregables

Cómo revisar lo que sale de la app hacia una persona. Que un entregable visual se lea mal es motivo de rechazo según [criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md); aquí solo el procedimiento.

## CSV y Excel

‹documented · instrucción de la persona operadora del 2026-12-01, mem-qa-review/excel-csv-validar-formato.md›

Motivo: el 01/12/2026 las plantillas de CxP y de pagos abrían en una sola columna con el condominio de prueba Oaxaca en coma decimal; se creyó que eran los catálogos y era el delimitador (AGSVK-5877, 5876, 5850). Desde entonces se revisa el formato en **cada** ticket que descargue o importe un CSV/Excel (plantillas, exportables). Dominio relacionado: [pagos](../../30-dominios/pagos/README.md), [cuentas por pagar](../../30-dominios/cuentas-por-pagar/README.md).

Casos, en los **dos** separadores decimales del condominio (Datos financieros; cambiar temporalmente en un condo de prueba y regresar):

| # | Qué probar | Qué debe pasar |
|---|---|---|
| 1 | Doble clic en Excel es-MX (separador de lista `,`) | Separa columnas. Con coma decimal el archivo sale con `;` y puede abrir todo en la columna A |
| 2 | Textos con coma ("Santander - 2,000.00") | No se parten en dos celdas |
| 3 | Acentos y ñ | Correctos (BOM). `sep=;` rompe los acentos |
| 4 | Ceros a la izquierda, Id largos, fechas dd/mm/aaaa | `03` no se vuelve `3`; Id sin notación científica; fecha legible |
| 5 | Ida y vuelta: guardar desde Excel como "CSV UTF-8" e importar con `soloValidar` | Valida sin errores de formato |
| 6 | Plantilla de captura | Deja espacio para capturar |

Automatización por COM (`Excel.Application`, `SaveAs(..., 62)` = CSV UTF-8). Lectura del contenido de un xlsx descargado en el navegador: [técnicas](../playwright-web/tecnicas-en-navegador.md#excel-generado-en-el-navegador). La revisión visual final la da una persona.

## Correos HTML

‹documented · aclaración de la persona operadora del 2026-11-27, mem-qa-review/correos-celular-tabla-sin-scroll.md›

Rediseño de correos con tablas (aviso de cobro AGSVK-5542/5737; probablemente también estado de cuenta AGSVK-5543): en celular el criterio es **sin scroll horizontal y el correo se ajusta a la pantalla sin salirse**. Los diseños de producto son solo tabla: una tabla de ancho fijo que el cliente encoge (Gmail Android) es válida aunque el CA diga "cada concepto como bloque apilado". Letra chica a 320 dp = observación. Comparar contra el diseño antes que contra la redacción literal del CA. (El 27/11/2026 se rechazó 5737 por no apilar y se corrigió a ✅ tras la aclaración.)

Procedimiento:

1. Generar el correo sin enviarlo a terceros: captura local con Mailgun falso / redirección al alias QA ([QA local](../api/qa-local-node-nest-sin-escribir.md#precargas-node--r-precarga)).
2. Abrir en Gmail Android del emulador con Play ([mobile](../mobile/README.md#correos-en-gmail-android)) a 392 dp y 320 dp (`wm density 440` / `540`; `reset` al terminar).
3. Deslizar horizontalmente: si cambia de conversación, no hay scroll horizontal.
4. Capturas por ancho para la revisión humana.

## SEO técnico

‹historical · mem-qa-review/seo-northstar-qa-herramientas.md · 2026-12-04›

Tickets SEO-1..8 (AGSVK-5931..5938) de la épica AGSVK-5922 "Marketing - Northstar", derivados del documento "SEO Technical Requirements" del 1 de diciembre de 2026. Estado y decisiones de la épica en `40-epicas/` (parte `dominios`) y en [marketing-seo](../../20-proyectos/marketing-seo/README.md).

| Qué verificar | Herramienta |
|---|---|
| ¿Se permite la indexación? Sí/No y cabeceras tal como las ve Googlebot | Prueba de resultados enriquecidos de Google (`search.google.com/test/rich-results?url=...&user_agent=1`), en el navegador integrado sin iniciar sesión → Rastreo → "Ver respuesta HTTP" |
| Respuesta con user-agent de Googlebot | `curl -A "<UA de Googlebot>" -I <url>` |
| Redirecciones (301, cadenas) | httpstatus.io |
| Rastreo desde la Home | Screaming Frog |
| Velocidad | PageSpeed; antes/después con Lighthouse local sobre worktrees del commit base y del merge, con capturas lado a lado ([code-review](../code-review/README.md)) |

Criterios aplicados en la épica (decisión del 2026-12-04): la webapp principal es Angular `/2025` (Mithril/PHP son legacy); lo legacy que redirige a `/2025` cuenta como noindex; el CA de Search Console lo verifica el proveedor externo y no bloquea. Límite: el `.htaccess` de la raíz de www y de la webapp no se despliega desde el repo, así que los cambios ahí dependen de infraestructura.
