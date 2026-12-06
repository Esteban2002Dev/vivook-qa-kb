---
id: dom-control-egresos-impresos
title: Cheques, pólizas y Excel de egresos y CxP
category: domain
domain: control-egresos
projects: [backend-nest, web-angular, legacy-php-mithril]
tags: [egresos, cxp, cheques, poliza, excel, pdf, exportables]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: tickets 5485, 5486, 5499, 5500, 5694, 5766, 5771
  - type: qa-review
    reference: qa-review-text/conocimiento-control-egresos-nest.md
    note: Excel 5485 y tope inicial
  - type: pdf
    reference: qa-review-pdf/poliza-cxp/poliza-nest.pdf
    note: muestra de 8 pólizas de CxP generadas por Nest en Oaxaca (27–30/11/2026)
documented_at: 2026-11-30
verified_at: null
confidence: historical
status: conflict
sensitivity: internal
related: [dom-control-egresos, dom-cuentas-por-pagar]
---

# Cheques, pólizas y Excel (egresos y CxP)

Exportables del módulo de egresos y de cuentas por pagar. Reglas base del módulo: [README](README.md); CxP: [../cuentas-por-pagar/README.md](../cuentas-por-pagar/README.md). Todo es `historical` (QA del 12/11 al 30/11/2026). Las pantallas generan PDF/Excel: requieren revisión humana de lo visual ([criterios y veredictos](../../00-reglas-qa/criterios-y-veredictos.md)).

## Cheques y pólizas

| Acción | Endpoint Nest | Legacy |
|---|---|---|
| Póliza de egresos marcados | `POST /api/--reportes/control-egresos/impresos/poliza {tipo:'egreso'}` → JSON; **borra las marcas** (restaurar con `POST /marcas/filtro`) | Póliza de marcadas sin `ORDER BY` |
| Póliza de una CxP | `POST /impresos/poliza {tipo:'cxp', id}`; no toca marcas | `CxPAvisoPrint.php` (`.doc`, `Movimiento` cifrado tomado del href "Imprimir" del renglón de `CxPGrid`); **borra las XP del usuario aunque sea por id** → comparar cheques antes que pólizas |
| Cheque individual | Nest con formato del condominio | `/Pdf/Cheque.php?Formato&Movimiento=<IdMovimiento>` (0 = muestra) |
| Cheques masivos | Nest; desmarca lo impreso (5766) | `/Pdf/ChequeMasivo.php?Formato&Tipo=E|CxP` (marcas del usuario) |

Reglas observadas:

- Importe en letra con `numero-en-letras.ts` propio del módulo; centavos `NN/100` (5486, ✅ re-test 13/11/2026 con PR #698 v0.187.0). El legacy imprime `M.N)` y `MILLON` sin acento: es paridad, no bug.
- Posiciones de los campos = legacy al 0.00 mm. Formato de cheque se configura en `webapp…/Accounting/Cheques.php` → `Cheques_config.php?Formato=<id>`; x/y solo enteros ("147.5" se guarda 1475).
- Desde 5694 (19/11/2026) el listado expone `totalMarcados` para habilitar póliza/cheques; el front aún no lo usaba ese día (deshabilitados en página 1).
- Doble clic imprime el lote dos veces (observación → ticket de front 5767, ✅ 23/11).

## Excel

| Exportable | Endpoint | Reglas |
|---|---|---|
| Egresos | `GET /control-egresos/excel` con filtros y orden del listado | Sin `pagina`/`tamano` (→ 400). Tope inicial 50,000 (`EGRESOS_EXCEL_DEMASIADOS`), bajado a 10,000 en 5771 (PR #744, 24/11/2026). Nombre `<condo>-Egresos.xlsx`; `exposedHeaders: Content-Disposition` desde 5694 |
| CxP | `GET /control-cxp/excel` | Sin `pagina`/`tamano`; `CondoId` en query → 400 (5499, PR #737, 19/11/2026) |
| Legacy egresos | `webapp…/Accounting/Excel/EgresosGrid.php?FechaInicio=dd/mm/aaaa&FechaFin=…` | Referencia de paridad |
| Legacy CxP | `CxPGridExcel.php` | Sin sesión PHP activa muestra el SQL (observación de seguridad legacy) |

Rendimiento observado (24/11/2026): el Excel de 10,000 egresos bloqueó Node ~0.9 s en api-test. Validación de formato en Excel real: ver [regla de CSV/Excel](../../00-reglas-qa/evidencias-y-reportes.md).

## Muestra de pólizas de CxP (PDF de Nest, 27–30/11/2026)

El archivo `qa-review-pdf/poliza-cxp/poliza-nest.pdf` trae 8 pólizas "POLIZA DE CHEQUE / GASTO" de Oaxaca city (CxP confirmadas y por confirmar). Lo que deja ver:

- Encabezado con nombre y dirección del condominio, número de póliza en hex, recuadro "Copia del Cheque/resumen de Gasto" con proveedor, importe en letra, fecha e importe.
- Campos: Condominio, Concepto + estatus de la CxP, Cuenta, Tipo de pago, Fecha, Fecha de vencimiento, Monto (con letra), Pagado a, Clasificación del gasto, Fondo, Referencia, Descripción, líneas de Nombre/Firma/Fecha.
- "Tipo de pago" puede salir vacío (primera póliza de la muestra) y "Referencia" vacía en varias.
- El símbolo de moneda es el del condominio (`RD$` en esa fecha, cuando Oaxaca tenía otro país configurado) pero el importe en letra sigue diciendo `PESOS 00/100 M.N`.

## Contradicciones

| Afirmación A | Afirmación B | Causa posible | Estado |
|---|---|---|---|
| "Oaxaca ya no imprime `M.N` (CondoCountry ≠ México; legacy igual)" — mem-qa-review/control-egresos-nest-qa.md, ticket 5500, 19/11/2026 | La póliza de Nest del 30/11/2026 (`qa-review-pdf/poliza-cxp/poliza-nest.pdf`) imprime `PESOS 00/100 M.N` con símbolo `RD$` | La afirmación A puede referirse solo a cheques; o el país del condominio cambió entre fechas; o la póliza no aplica la regla del país | pendiente |
