---
id: dom-control-egresos
title: Control de Egresos (reglas, endpoints y comportamiento legacy vs Nest)
category: domain
domain: control-egresos
projects: [backend-nest, web-angular, legacy-php-mithril, backend-node]
tags: [egresos, contabilidad, migracion, permisos, fecha-de-cierre, proveedores]
sources:
  - type: memory
    reference: mem-qa-review/control-egresos-nest-qa.md
    note: resumen por ticket de la épica 4458 hasta el 03/12/2026
  - type: qa-review
    reference: qa-review-text/conocimiento-control-egresos-nest.md
    note: guía de QA de la épica (endpoints, códigos, recetas)
  - type: qa-review
    reference: qa-review-text/tecnico-AGSVK-5489-vs-legacy-20261112.md
    note: comparación del formulario Angular contra EgresoNuevo.php
  - type: skill
    reference: skill-plan-de-pruebas-vivook/referencia/dominio.md
    note: sección Control de Egresos (09/11/2026) y permisos por grupo
documented_at: 2026-12-03
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [dom-cuentas-por-pagar, dom-control-egresos-impresos, dom-control-egresos-importacion, dom-control-ingresos, epic-agsvk-4458-control-egresos]
---

# Control de Egresos

Registro de los gastos del condominio (movimientos con `Naturaleza='E'`). Se está migrando del PHP legacy (`vivook-php/Accounting/*`) a Nest (`vivook-nest-api`, módulo `src/reportes/control-egresos`) y Angular (`/condominio/control-egresos`). Historia de la migración: [épica 4458](../../40-epicas/agsvk-4458-control-egresos.md).

Todo lo de este documento es `historical`: se observó en QA entre el 09/11 y el 03/12/2026 contra `testing/backend` y `testing/frontend`. Un PR más nuevo manda sobre esto.

Archivos de este dominio:

- Este README: entidades, permisos, reglas de alta/edición/borrado, endpoints principales, diferencias con legacy.
- [impresos-y-exportables.md](impresos-y-exportables.md): cheques, pólizas y Excel (egresos y CxP).
- [importacion-csv.md](importacion-csv.md): importar egresos/CxP/pagos por CSV (lector compartido).
- Cuentas por pagar (CxP), que crean egresos al pagarse: [../cuentas-por-pagar/README.md](../cuentas-por-pagar/README.md).

## Entidades

| Entidad | Dónde vive | Notas |
|---|---|---|
| Egreso | tabla `movimientos`, `Naturaleza='E'`, `Estatus` N (sin confirmar) / Y (confirmado) | `IdMovimiento`; en el grid legacy aparece un código cifrado, no el id |
| Marca de egreso | `SeleccionarAux`, Tipo `'E'` | Por usuario y condominio. Vigentes: ayer y hoy (como el grid). El legacy confirmaba/borraba solo las de hoy (diferencia aceptada) |
| Proveedor | tabla de proveedores, columna `latin1_swedish_ci` con bytes UTF-8 | Servicio compartido `src/shared/proveedores` (egresos y CxP) |
| Adjuntos | `vimages` / `vfiles` + S3 (`Pictures/<hash>.ext` y miniatura `Pictures/tn/tn.<hash>.ext`) | Ver [Adjuntos](#adjuntos) |
| Historial | `historial_operaciones`, sección `Egresos` (`Nuevo`, `Editar`, `Borrar`) | Se lee con `GET /api/--bitacora-mov/get/:CondoId/:inicio/:fin` |
| Fecha de cierre | `condo.FechaCierre` | Ver [Fecha de cierre](#fecha-de-cierre-fecha-de-corte) |

## Permisos

Permiso por grupo de administradores, función `Egresos` en `priv_permisos` (regla general de niveles 0–3: [roles y permisos](../../10-plataforma/roles-y-permisos.md)):

| Nivel | Qué permite en Egresos |
|---|---|
| 1 | Leer (listado, catálogos, detalle) |
| 2 | Alta y marcar/desmarcar |
| 3 | Editar, confirmar/desconfirmar, borrar (individual y masivo) |

- Sin token → 401. Falta de nivel → 403 con `EGRESOS_SIN_PERMISO_MARCAR` / `_CONFIRMAR` / `_BORRAR`.
- `CondoId` y `UserId` salen del token; un `CondoId` en el body → 400 ("property CondoId should not exist"). Egreso de otro condominio o un ingreso → 404 `EGRESOS_NO_ENCONTRADO`.
- Decisión del líder de QA (23/11/2026, ticket 5767): "Confirmar/Borrar marcados" siempre visibles para nivel 3 (`@if (puedeTodo())`) es aceptable; no rechazar por eso.
- Nest valida el permiso con `NivelPermisoService` (desde 5695, épica 4493).

## Endpoints (Nest)

Base `api-test.vivook.com/api/--reportes/control-egresos`, JWT de admin. Swagger en `api-test…/api-json`.

| Método y ruta | Nivel | Comportamiento observado |
|---|---|---|
| `GET /catalogos` | ≥ 1 | Bancos/cajas (sin `Ba-PayPal`, usan `IdCuenta`), formas de pago, presupuestos EgOrd/EgExt, fondos. Desde 5850 (03/12) también `proveedores[]` |
| `GET /` | ≥ 1 | Listado con `fechaInicio`, `fechaFin`, `tamano`, `pagina`, filtros. Campos `Id`, `Fecha`, `FormaPago` (texto), `vieneDeCxP`, `marcado` (minúscula), `totalMarcados` (5694). No acepta `anyo`/`mes`; `historico` es solo del front (Nest → 400) |
| `GET /:id` | ≥ 1 | `IdProveedor`, `Proveedor`, `vieneDeCxP`, `IdCxP`, `editable`, `motivoNoEditable` (`confirmado`/`paypal`/`stp`) |
| `POST /` | ≥ 2 | Alta |
| `PUT /:id` | ≥ 3 | Edición parcial: campo ausente se conserva; `null`/`""` borran Referencia y Comentarios; `{}` → 200 sin cambios ni historial |
| `PUT /:id/estatus {confirmado}` | ≥ 3 | 409 `EGRESOS_CONCILIADO` / `EGRESOS_FECHA_CIERRE` |
| `POST|DELETE /:id/marca` | ≥ 2 | Idempotente; 404 si no es egreso del condominio |
| `POST /marcas/filtro?<filtros>` | ≥ 2 | Marca todo lo que cumple el filtro → `{total, marcados}`; máx. 2,000 (`EGRESOS_DEMASIADOS`) |
| `DELETE /marcas` | ≥ 2 | Quita **todas** las marcas del usuario → `{desmarcados}` |
| `POST /marcados/confirmar` | ≥ 3 | `{confirmados, rechazados}`; los rechazados siguen marcados |
| `DELETE /:id` | ≥ 3 | `{borrados, rechazados}`; 404/409 |
| `POST /marcados/borrar` | ≥ 3 | Borra los posibles y reporta el resto; máx. 2,000 |
| `GET /excel`, `GET /proveedores`, `POST /impresos/...` | — | Ver [impresos-y-exportables.md](impresos-y-exportables.md) |
| `POST /api/--egresos/importar?soloValidar=` | — | Ver [importacion-csv.md](importacion-csv.md) |

Filtro de estatus (5661, 27/11/2026): `estatus=todos|confirmados|sinConfirmar` aplica a listado, Excel y `POST /marcas/filtro`; `soloConfirmados=true` junto con otro estatus → 400 `EGRESOS_ESTATUS_CONTRADICTORIO`.

## Reglas de negocio

### Alta y edición

Se evalúan sobre lo guardado + lo enviado:

- **Referencia** obligatoria si `FormaDePago` ≠ `EF` (sin importar mayúsculas); se evalúa antes que el catálogo (`"ZZ"` sin referencia responde por referencia). En el catálogo SAT de México no existe `EF`, así que "01 Efectivo" y "03" también exigen referencia (igual que el legacy). `FormaDePago` se guarda tal como llega (`"ef"` queda en minúsculas).
- **FechaMov ≥ `condo.FechaCierre`** (sin cierre o `0000-00-00` no restringe). En edición también se valida la fecha **guardada**: un egreso de periodo cerrado no se edita aunque la fecha nueva esté abierta. El PHP solo valida la fecha nueva (`EgresoNuevo_events.php:435-442`); Nest es más estricto a propósito.
- **Importe** ≥ 0, máx. 2 decimales, ≤ 999,999,999,999.99.
- Cuenta PayPal → 400 en alta, 409 en edición. Confirmado o trío STP → 409.
- Egreso pagado desde CxP (`pagoscxp`): cambiar el importe → 409 `EGRESOS_IMPORTE_CXP`; mismo importe u otros campos → 200.
- Límites de campo (paridad con legacy): Concepto 50, Referencia 75, Comentarios 255, Proveedor 70.
- Formas de pago por país (5627, PR nest #825, 27/11/2026): Nest ofrece y acepta solo las del país del condominio; México = 21 claves SAT en el orden del legacy (`ORDER BY idValue`). El legacy filtra con `CodigoDePais = 52` si `CondoCountry='mx'`, si no `IS NULL`. Nest lee el país de la base en cada llamada; Angular lo guarda en `VVK_DATA` hasta recargar.
- Códigos de error estables: `EGRESOS_FECHA_CIERRE`, `EGRESOS_REFERENCIA_REQUERIDA`, `EGRESOS_CUENTA_INVALIDA`, `EGRESOS_PROVEEDOR_*`, `EGRESOS_CONFIRMADO`, `EGRESOS_NO_ENCONTRADO`, `EGRESOS_CUENTA_PAYPAL`, `EGRESOS_STP`, `EGRESOS_CONCILIADO`. Los de class-validator no traen `code`.

### Borrado y confirmación

- **No se borra:** conciliado (`EGRESOS_CONCILIADO`), confirmado (`EGRESOS_CONFIRMADO`), anterior a `FechaCierre` (`EGRESOS_FECHA_CIERRE`), cuenta `Ba-PayPal`, trío STP. Mismas reglas en individual y masivo (decisión de producto).
- **No se confirma ni desconfirma:** conciliado o anterior al cierre. Confirmar no deja historial (igual que `ConfirmarAjax_events.php`, no es bug).
- Borrar ocurre en una transacción: `pagoscxp` (reabre el saldo de la CxP), `vimages`/`vfiles`, marcas, movimiento, historial `Borrar`. S3 se borra **después** del commit; si falla, el objeto queda huérfano y solo se registra en el log.
- Observación baja (5483): en el borrado masivo, la marca de un egreso que ya no existe se queda y se reporta `no_encontrado` en cada corrida. El legacy borra todas las marcas del usuario al terminar.
- Cheques/póliza de marcados desmarcan lo impreso (5766, 20/11/2026): un egreso marcado 120 ms después de lanzar la impresión ya queda fuera del lote.

### Proveedores

- `proveedorNuevo` normaliza (NFC, trim, colapsa espacios) y busca en latin1 (PHP) y UTF-8 (Nest); reusa por minúsculas/espacios y los guardados desde el PHP.
- **Duplica si cambia la mayúscula de una letra acentuada** ("Jardinería"/"JARDINERÍA") por la intercalación `latin1_swedish_ci` con bytes UTF-8. El PHP también duplica (y además por espacios de más): comportamiento legacy.
- 5674 (PR #724, 18/11/2026): `GET /control-egresos/proveedores` agrupa con `toLocaleLowerCase`, pero `resolverOCrear` solo ignora caja ASCII → con ñ/Ú en otra caja duplica (observación). En importación CxP con PR #800 (26/11) `Ñandú`/`ñandú` ya crea uno solo.
- El `INSERT` no fija `Mostrar`; `findById` no filtra `Mostrar`. Un 400 de validación no deja proveedor huérfano (transacción).
- No hay endpoint para borrar proveedores: los proveedores QA se quedan (lista en [datos de prueba](../../60-datos-qa/fixtures-publicables.md)).

### Fecha de cierre (Fecha de corte)

- Se configura en Panel admin → Datos financieros → "Fecha de corte" (`/condominio/panel-del-administrador/datos-financieros`). Guardar manda `POST api-vvk…/--financiero/datos-financieros/:CondoId` con **todo** el formulario (y un `DELETE configuration/payments/delete`); vaciar el campo manda `FechaCierre: null`.
- **Bug de pantalla (fuera de alcance, abierto al 09/11/2026):** muestra la fecha un día antes (`new Date('2026-11-05')` en UTC → "4/11/2026"); guardar sin tocarla recorre el cierre.
- En sesión se lee en `localStorage.VVK_DATA.condo.FechaCierre`.
- El DELETE de egresos valida el cierre: quitar la fecha de corte antes de limpiar datos de QA.

### Conciliación

`--financiero/egreso/:id/editar` y `POST --financiero/update-egreso` (conciliación, Node) no aplican las reglas nuevas: siguen editando egresos confirmados y **borran el texto `Proveedor` si no se envía** (comportamiento previo).

## Adjuntos

- `GET|POST /api/--reportes/adjuntos/:tipo/:id`, `DELETE …/:clase/:idAdjunto` (5484, ✅ 2026-11).
- Límite 8 MB y 34 extensiones (paridad con plupload del PHP). El PHP en alta sube a un id temporal; Angular sube después del POST y reintenta sin duplicar.
- Nest solo borra la imagen original en S3, no la miniatura `tn/` (observación; el legacy no borra nada en S3).
- Borrar un egreso con adjunto dio 500 el 09/11 (trigger `vimages_BEFORE_DELETE` rechaza `BlogId 0`); corregido en PR #647 (v0.157.1).
- Pago parcial de CxP en `CxPPago.php` liga los adjuntos de la CxP al egreso de pago (compartidos).

## Legacy vs Nest/Angular (diferencias conocidas)

| Tema | Legacy PHP | Nest / Angular | Estado según fuente |
|---|---|---|---|
| Historial | Solo editar/borrar | Alta, edición y borrado | Mejora |
| Validación de cierre | Solo fecha nueva | Fecha nueva y guardada | Intencional |
| Formas de pago | Filtradas por país | Filtradas desde 5627 (back) y front `delPais` (5489, 18/11) | Orden ❌ en front al 18/11 (PHP sin ORDER BY: 99 primero; Nest `ORDER BY delPais DESC, ValueBound`) |
| Proveedor | Select de proveedores + "Agregar proveedor" | Texto libre con alta al vuelo | ❌ 5489 (12/11): sin búsqueda, sin `*`, no validado |
| Guardar sin cambios | Sin efecto | `construirBody` colapsa espacios y reasigna proveedor con espacios dobles (T1, Alta) | ❌ 5489 técnico 12/11 |
| Borrar proveedor en edición | "El campo Proveedor es necesario" | 200 y conserva el anterior (T2) | ❌ 5489 técnico 12/11 |
| Contabilidad Oorden (`ContabilidadTipo='O'`) | Formulario distinto con API de Oorden (`EgresoNuevo_events.php:536,788`) | No se revisa (T4) | Abierto al 12/11 |
| Moneda | Símbolo del condominio | `$` fijo | ⚠️ |
| Presupuesto | Etiqueta con grupo EgOrd/EgExtr | Solo descripción | ⚠️ baja |
| Egreso de CxP | Aviso + liga "Editar CxP"; importe editable | Importe bloqueado; aviso sin liga | ⚠️ (liga reportada) |
| Fecha por defecto | Del servidor | Del navegador (`moment()`) | Observación |
| Codificación | latin1 | Nest prepara latin1; acentos se ven bien en el PHP | ✅ |

## Escenarios QA útiles

- Probar los cuatro niveles de permiso por API (403 donde no aplica), no solo que el front oculte botones.
- Egreso en periodo cerrado: mover `FechaMov` de un egreso QA al pasado (PUT) en vez de poner un cierre que bloquee todo el condominio.
- Egreso conciliado: importar un estado de cuenta con `POST /api/--conciliacion/<IdCuenta>/importar` con el mismo importe (la IA concilia sola). Limpiar con `DELETE /--conciliacion/<IdCuenta>/conciliar` y `DELETE /--conciliacion/<IdCuenta>` (borra **todas** las importaciones del rango; revisar antes con `get-conciliados`).
- Egreso que viene de CxP: crear la CxP con "Agregar y crear egreso" en `CxPNuevo.php` (Comentarios obligatorio en el PHP).
- Proveedor con espacios dobles y acentos en distinta caja; guardar sin cambios.
- Formas de pago con un condominio de otro país (ver [ambientes](../../10-plataforma/ambientes.md): el líder de QA cambia el país de 234363 y lo regresa).
- Varias páginas/volumen: crear egresos QA en un mes vacío (p. ej. dic 2026 o ene 2028) y limpiarlos con `POST /marcas/filtro` + `POST /marcados/borrar` (revisar `totalMarcados` antes: borra todas las marcas del usuario).
- Regresión de Ingresos: `src/reportes/confirmar-movimientos`, `borrar-movimientos` y `seleccionar-aux` son compartidos con Control de Ingresos (`Naturaleza='I'`).

## Riesgos

- test.vivook.com escribe en la base de producción: todo dato QA se nombra `QA AGSVK-NNNN <caso>` y se limpia al final (ver [seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
- `DELETE /marcas` y `POST /marcados/borrar` actúan sobre **todas** las marcas del usuario, incluidas las de otros meses o de otros QA: guardar y restaurar.
- Datos que no son de QA en los condominios de prueba (formatos de cheque, egresos de otros usuarios, 105 egresos dejados a propósito en 229212): ver [datos de prueba](../../60-datos-qa/fixtures-publicables.md); no borrarlos sin que lo pida el líder de QA.
- Navegar a una ruta Angular inexistente cierra la sesión y borra `localStorage` ([web Angular](../../20-proyectos/web-angular/README.md)).

## Hallazgos abiertos (según la fuente)

| Hallazgo | Estado | Fecha | Fuente |
|---|---|---|---|
| El filtro global de excepciones de Nest descarta `campo` (y une class-validator con "; "): el front no puede marcar el campo con error | Abierto (observación) | 09/11–27/11/2026 | conocimiento-control-egresos-nest.md |
| Fecha de corte se muestra un día antes en Datos financieros | Abierto, fuera de alcance | 09/11/2026 | dominio.md |
| 5489: orden de formas de pago distinto al legacy; T1/T2/T4 | ❌ al 18/11/2026 | 12–18/11/2026 | control-egresos-nest-qa.md |
| 5490/5491: "Imprimir cheque" sin formatos, liga CxP como `<p>`, póliza/cheques habilitados sin marcas, 3 clics = 3 POST | ❌ al 12/11/2026 | 12/11/2026 | control-egresos-nest-qa.md |
| Miniatura `tn/` de S3 no se borra | Observación | 10/11/2026 | conocimiento-control-egresos-nest.md |
| Proveedor duplicado por caja no ASCII | Observación | 18/11/2026 | control-egresos-nest-qa.md |
