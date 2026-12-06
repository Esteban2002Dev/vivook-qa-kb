---
id: meta-brief-migracion
title: Brief común para los agentes de migración (2026-12-06)
category: meta
projects: []
tags: [migracion, proceso]
sources:
  - type: decision
    reference: prompt de construcción vivook-qa-kb (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Brief común de migración

Este brief es el que recibió cada agente que migró una parte del conocimiento. Se conserva para que la migración sea reproducible.

## Rutas

- Repo: `C:\Users\luich\Documents\_Work\vivook_work\Development\Repositories\vivook-qa-kb` (en adelante `R`).
- Respaldo de fuentes (solo lectura): `C:\Users\luich\Documents\_Work\vivook_work\_respaldos\vivook-qa-kb-fuentes-20261206\files\<source_id>\<ruta relativa>`.
- Manifiesto con SHA-256 y fechas de modificación: `...\_respaldos\vivook-qa-kb-fuentes-20261206\source-manifest.json` (sirve para `documented_at`: usa `modified` cuando la fuente no trae fecha propia).
- La referencia de una fuente en el frontmatter es `<source_id>/<ruta relativa>`, p. ej. `mem-qa-review/cfdi-test-sin-sandbox.md`.

## Reglas duras

1. Leer primero `R/docs/conventions.md` y `R/schemas/knowledge-entry.schema.json` y cumplirlos.
2. Solo leer archivos locales del respaldo. Nada de red, Jira, GitHub, Notion, navegador, APIs de Vivook, git commit ni comandos que toquen repos de Vivook o producción. No modificar originales ni el respaldo.
3. Escribir **solo** los archivos destino asignados a tu parte, más `R/docs/migration/parts/<tu-parte>.md`, opcionalmente `R/inbox/pendientes-de-validacion/<tu-parte>-*.md` y, si hace falta, `R/restricted/<tu-parte>-datos.md` (local, no versionado).
4. No copiar memorias literalmente: transformarlas. No perder información útil: cada dato concreto (endpoint, regla, ID de prueba, trampa, decisión con fecha) debe quedar en algún destino o en una exclusión justificada.
5. Confianza: casi todo lo que viene de memorias es `historical` (o `documented` cuando es una decisión o instrucción de Esteban/producto). `verified-test` solo con ruta de evidencia existente; `verified-code` solo con repo + archivo/PR. Nunca inventar fechas.
6. Sensibles: nunca escribir tokens, JWT, contraseñas, API keys, recovery codes, correos reales, teléfonos, nombres de residentes o clientes reales, datos bancarios, montos de pagos reales ligados a personas. Sustituir y registrarlo en tu parte (tipo de dato, nunca el valor).
7. Contradicciones: registrar ambas versiones con fuente y fecha; no resolverlas en silencio.
8. Enlaces internos con rutas relativas a archivos del mapa de destinos de abajo (aunque los escriba otro agente).

## Mapa de destinos (quién escribe qué)

| Parte | Escribe |
|---|---|
| `reglas` | `00-reglas-qa/`: `principios.md`, `flujo-de-qa.md`, `criterios-y-veredictos.md`, `seguridad-y-restricciones.md`, `regresion-y-legacy.md`, `evidencias-y-reportes.md`, `preferencias-del-operador.md` |
| `plataforma` | `10-plataforma/`: `arquitectura-general.md`, `ambientes.md`, `servicios-e-integraciones.md`, `roles-y-permisos.md`, `glosario.md`; `60-datos-qa/`: `entornos-autorizados.md`, `fixtures-publicables.md` |
| `proyectos` | `20-proyectos/<p>/README.md` para `web-angular`, `legacy-php-mithril`, `backend-node`, `backend-nest`, `mobile`, `aria`, `monato`, `crm`, `marketing-seo` (archivos extra dentro de la carpeta si hacen falta); `40-epicas/agsvk-5154-marketing-northstar.md` |
| `estrategias` | `50-estrategias-prueba/<x>/README.md` para `api`, `playwright-web`, `mobile`, `code-review`, `manual` |
| `dominios` | `30-dominios/<d>/README.md` (al menos `facturacion-cfdi`, `control-egresos`, `control-ingresos`, `cuentas-por-pagar`, `accesos`, `pagos`, `residentes`; crea otros si el material lo pide y lístalos); `40-epicas/<agsvk-NNNN-slug>.md` para las épicas con material (4458, 4491, 4494, 5283, 5628, 5657, 5922, …) excepto 5154 |
| `historial-a/b/c` | `40-epicas/registro-de-tickets/<rango>.md` (bitácora de tickets revisados: ticket, tema, fechas, veredicto según la fuente, dominio, proyecto, archivos fuente) y `inbox/pendientes-de-validacion/historial-<rango>.md` (conocimiento durable encontrado en los planes/resultados que aún no está en las capas, agrupado por dominio/proyecto, con fuente) |

## Formato de `docs/migration/parts/<parte>.md`

```markdown
# Parte <parte>
## Trazabilidad
| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
(Acción: migrada | consolidada | excluida | pendiente)
## Contradicciones
## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)
## Pendientes de validación
## Documentos creados (id → archivo)
```

Devuelve al final un resumen de ≤ 250 palabras: archivos escritos, número de fuentes procesadas, contradicciones, exclusiones sensibles y pendientes.
