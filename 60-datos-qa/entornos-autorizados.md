---
id: data-entornos-autorizados
title: Entornos y condominios autorizados para QA
category: qa-data
projects: [web-angular, legacy-php-mithril, backend-node, backend-nest, mobile, crm]
tags: [datos-qa, condominios-de-prueba, autorizacion, restricciones, produccion]
sources:
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/cuentas-qa.md
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/plataforma.md
  - type: memory
    reference: mem-qa-review/condo-oaxaca-city-test.md
  - type: memory
    reference: mem-qa-review/condos-prueba-admins-externos.md
  - type: memory
    reference: mem-qa-review/residencial-toluca-condo-en-prueba.md
  - type: memory
    reference: mem-qa-review/syscom-chapultepec-edge.md
  - type: memory
    reference: mem-qa-review/cfdi-test-sin-sandbox.md
  - type: memory
    reference: mem-qa-review/crm-sin-ambiente-test.md
  - type: memory
    reference: mem-qa-review/condo-status-letras.md
  - type: memory
    reference: mem-qa-review/no-usar-daniel-maximiliano-ramirez.md
  - type: memory
    reference: mem-qa-review/php-legacy-sin-ambiente-test.md
  - type: repo-doc
    reference: repo-vivook-qa-docs/CLAUDE.md
documented_at: 2026-11-27
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [plat-ambientes, data-fixtures-publicables]
---

# Entornos y condominios autorizados para QA

No hay BD de pruebas aislada (ver [../10-plataforma/ambientes.md](../10-plataforma/ambientes.md)): **la autorización se da por condominio, no por ambiente.** Las reglas generales de qué acciones requieren OK (correos, notificaciones a terceros, acciones irreversibles) están en [../00-reglas-qa/seguridad-y-restricciones.md](../00-reglas-qa/seguridad-y-restricciones.md); aquí va el inventario de dónde se puede hacer qué.

## Por ambiente

| Ambiente | QA puede | Condición |
|---|---|---|
| `test.vivook.com` + `api-test` | Leer y escribir | Solo en condos de QA de la tabla de abajo; lo que pase por Node escribe en prod |
| `webapp.vivook.com` (Angular, Mithril, PHP) | Leer; escribir solo en condos de QA | Es producción. PHP solo existe aquí: probar PHP en condos de QA, abriéndolo directo en `webapp.vivook.com` (no en `test.vivook.com`, que cierra la sesión) |
| `api-nst` (Nest prod) | No se usa para QA | El agente tiene bloqueado llamarlo |
| Preview de PR | Igual que producción | BD de producción |
| crm3 / CRM legacy | Solo oportunidades registradas como de QA; nada destructivo (borrar opps se valida por BD/código) | Lista de exclusión en `QA REVIEW/AGSVK-5154 Marketing Northstar/_comun/datos-qa-a-excluir.md` |
| CRM legacy "Editar Condominio" | Cambiar `CondoStatus` **solo** de Oaxaca city test (autorizado desde el 26/11/2026) y del condo "Residencia QA - No llamar" | Regresar Oaxaca a `S` al terminar; `D` exige "Motivo de la pérdida" |
| App móvil | Builds release apuntan a Nest prod | Ver [../10-plataforma/ambientes.md](../10-plataforma/ambientes.md) |
| Timbrado CFDI | Solo lo necesario | Sin sandbox; ver abajo |

## Por condominio

| Condo | CondoId | Nivel | Para qué | Restricciones |
|---|---|---|---|---|
| **Oaxaca city test** | 234363 | **Escritura libre** (condo principal de QA) | Casi todas las pruebas que escriben: altas, solicitudes, correos, adeudos, pagos, egresos | "Prueba todo en Oaxaca city, no pasa nada ahí" (Esteban, AGSVK-5444, 06/11/2026). Los correos de admin llegan solo al líder de QA. `del-user` y otras bajas lógicas no se revierten |
| Residencia QA - No llamar | 234824 | Escritura (condo de QA en prueba `P`) | Casos de estatus y login | Su admin de prueba quedó inactivo (`UserEstatus = I`) y no hay endpoint para reactivarlo |
| Las Nuevas Vegas | 229212 | **Escritura con cuidado** | Condo de referencia de la suite; "sección de otro condo"; CFDI sin timbres (un fallo no timbra) | ~27 administradores, muchos con correos externos: un correo "a todos los admins" les llega a todos (pasó en AGSVK-5593 al guardar "Mi perfil"). Preferir 234363 para cualquier cosa que envíe |
| Condo Barbosa | 1138 | Escritura con cuidado | Datos de prueba de la API Nest; Monato | 16 administradores con correos externos; excepción propia en la redirección PHP → Mithril de estados de cuenta |
| Residencial Toluca | 226425 | Escritura muy restringida | Único condo en prueba (`P`) con periodo vigente (1587 días al 24/11/2026); CFDI con timbres reales | **Un fallo timbra de verdad.** Sus facturas son de demo y deben verse legítimas. No usar el CFDI AUT-9 (receptor persona real) |
| RESIDENCIA FLAMINGOS | 226033 | Lectura / login | Cambio de condominio `P ↔ S` con una cuenta que tiene ambos | — |
| CHAPULTEPEC | 11597 | Escritura con OK previo | Único condo de test con Syscom activo; API Nest | Asignar/editar RFID escribe en GoCheck y no se revierte: avisar y pedir OK antes |
| Hogsmeade | 223385 | Lectura salvo indicación | Monato, STP | Contiene vivienda y pagos de una persona real que **no se usan bajo ninguna circunstancia** (‹dato restringido: ver restricted/plataforma-datos.md›). Si el dev propone esos datos, avisar y pedir otros |
| Maqcondo | 10567 | Según ticket | Monato / Nest | Ver [../20-proyectos/monato/README.md](../20-proyectos/monato/README.md); nada destructivo en Monato |
| Condos de clientes | — | **Solo lectura** | Comparar comportamiento | Nunca escribir; para aislamiento usar dos condos de QA |

La columna "Nivel" de 234363, 229212, 1138, 226425 y 11597 sale de indicaciones explícitas en las fuentes; la de 234824, 226033, 223385 y 10567 es una deducción a partir del uso registrado ‹inferred›: confirmar antes de escribir ahí.

Casos de aislamiento entre condos ("otro condo no ve ni toca"): usar **dos condos de esta lista**, nunca datos de un cliente. Si la acción escribe (timbrar, pagar, borrar), el condo "ajeno" debe ser uno donde un fallo no tenga efecto real, p. ej. el admin de 234363 intentando timbrar un CFDI de 229212 (sin timbres) ‹historical · cuentas-qa.md›.

## CFDI

- Sin sandbox: cada timbre en test es real ante el SAT y gasta timbres (Esteban, 27/10/2026: "solo timbra lo necesario").
- Antes de timbrar, confirmar qué y cuántos; preferir casos fallidos y revisar el resto en código. Comprar timbres (Stripe) lo hace la persona.
- 229212: emisor con 0 timbres al 29/10/2026 y sin ningún CFDI timbrado → sirve para casos que deben fallar.
- 226425: emisor con 2317 timbres al 29/10/2026 → cualquier intento exitoso es real.
- Datos de cada CFDI de prueba: [fixtures-publicables.md](fixtures-publicables.md#facturación-cfdi). Reglas del dominio: [../30-dominios/facturacion-cfdi/README.md](../30-dominios/facturacion-cfdi/README.md).

## Personas y datos que no se tocan

Hay datos de personas reales que el líder de QA pidió no usar en ninguna prueba, consulta ni como dato de ejemplo (decisión del 11/11/2026). El detalle (nombre, vivienda, pago) está en ‹dato restringido: ver restricted/plataforma-datos.md›. Regla: si los datos de prueba que propone un dev apuntan a esa persona, avisar y pedir otros antes de tocar nada.

## Navegador por condo (preferencia del operador)

Las Nuevas Vegas se queda en Brave; cualquier otro condo se abre en Edge (12/11/2026). Las demás preferencias de herramientas están en [../00-reglas-qa/preferencias-del-operador.md](../00-reglas-qa/preferencias-del-operador.md).
