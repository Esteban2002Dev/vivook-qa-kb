---
id: inbox-historial-5450-5599
title: Conocimiento durable encontrado en los planes y resultados de AGSVK-5450 a 5599
category: inbox
projects: [backend-nest, web-angular, legacy-php-mithril, backend-node, mobile, monato, crm, marketing-seo]
tags: [historial-qa, pendiente-de-validacion, agsvk-5450-5599, reglas, trampas]
sources:
  - type: qa-review
    reference: qa-review-text/ (planes y resultados de AGSVK-5450 a 5599; lista en docs/migration/parts/historial-b.md)
    note: cada afirmación lleva su archivo abreviado y su fecha
documented_at: 2026-11-30
verified_at: null
confidence: historical
status: requires-validation
sensitivity: internal
related: [epic-registro-5450-5599]
---

# Conocimiento durable de AGSVK-5450 a 5599 (pendiente de integrar a las capas)

Material extraído de los planes y resultados de QA de noviembre de 2026. No repite los planes. Nada de esto se ha comprobado de nuevo: son comportamientos observados en `testing/backend`, `testing/frontend` o en local en la fecha indicada y pueden haber cambiado.

## Cómo leer las marcas

`‹confianza · fuente · fecha›`. La confianza es `verified-test` cuando el resultado documenta la prueba con su evidencia (ids, respuestas, cifras) y `historical` en el resto. La fuente usa códigos cortos, todos dentro de `qa-review-text/` del respaldo:

| Código | Archivo |
|---|---|
| R5450, R5451, R5470, R5482, R5483, R5484, R5485, R5516 … | `resultados-AGSVK-<n>-<fecha>.md` (la fecha está en el nombre; ver el registro de tickets) |
| R5486 / R5486rt | `resultados-AGSVK-5486-20261112.md` / `resultados-AGSVK-5486-retest-20261113.md` |
| R5488 | `resultados-AGSVK-5488-5491-20261112.md` |
| R5501 / R5501rt | `resultados-AGSVK-5501-20261124.md` / `resultados-AGSVK-5501-20261126.md` |
| R5586a | `resultados-AGSVK-5586-retest-20261126.md`, R5586b `…-retest2-20261126.md`, E5586 `evidencia-AGSVK-5586/*` |
| E5459 | `evidencia-AGSVK-5459/resultados-AGSVK-5459-20261130.md` |
| P`n` | `plan-pruebas-AGSVK-<n>-…md` correspondiente |

## 1. Plataforma y prácticas de prueba transversales

### Ambiente y datos
- La BD de api-test es la de producción: todo lo creado por QA lleva el prefijo `QA AGSVK-<n>` y se limpia con los propios endpoints de la API. ‹historical · P5451 · 2026-10-30›
- La BD caída no se puede provocar en api-test; se valida por diff y pruebas unitarias, o con Nest local y una precarga que hace fallar el driver (`ECONNREFUSED`, `PROTOCOL_CONNECTION_LOST`) y cuenta cuántas veces llega cada sentencia. ‹verified-test · E5459 · 2026-11-30›
- Condo de pruebas principal de este periodo: Oaxaca city test (234363). Condo ajeno para aislamiento: Las Nuevas Vegas (229212). Para 403 por permiso suele no haber usuario con nivel 0, 1 o 2 en 234363 (un solo admin): se cubre por código y unitarias, y queda anotado como "por código". ‹historical · R5494, R5495, R5496, R5497 · 2026-11-10 a 2026-11-11›
- `maxaptos` de 234363: el plan de 5451 lo da como 10 (2026-10-30) y R5516 como 600 (2026-11-23, "confirmado en el CRM legacy"). Contradicción registrada, ver el apartado de contradicciones. ‹historical›
- Para periodos aislados se usó diciembre de 2026 (mes sin movimientos en 234363) para CxP y egresos QA. ‹historical · P5497, P5499 · 2026-11-11 y 2026-11-19›
- Cambiar la "fecha de corte" (`FechaCierre`) temporalmente desde Datos financieros sirve para probar reglas de cierre; hay que dejarla en vacío al terminar y verificarlo con una edición de un egreso viejo. ‹verified-test · R5482 · 2026-11-09›
- Con sesión PHP inactiva, `Accounting/CxPGridExcel.php` devolvió el mensaje de error con el SQL a la vista y la pestaña se fue a signin (problema del legacy, no del ticket). ‹historical · R5499 · 2026-11-19›

### Cómo se compararon archivos
- Excel: se descargó desde la página con el JWT, se descomprimió en el navegador y se comparó celda por celda contra todas las páginas del listado; también se abrió en Excel real (COM) para confirmar tipos numéricos. ‹verified-test · R5485, R5499 · 2026-11-12 y 2026-11-19›
- PDF de cheques: se extrajeron las coordenadas de cada texto (pdf.js o content streams) de los PDFs de Nest y del legacy y se compararon en mm. ‹verified-test · R5486 · 2026-11-12›
- Errores del front se provocaron parcheando `XMLHttpRequest` en la página (500, 409, 401, red caída, latencia). ‹verified-test · R5488, R5503 · 2026-11-12 y 2026-11-26›
- Ancho 320 px se probó con un iframe del mismo origen. ‹historical · R5488 · 2026-11-12›

### Trampas generales
- Navegar a una ruta inexistente de Angular (`/condominio/control-cxp/x`) cerró la sesión. ‹historical · R5503 · 2026-11-26›
- Nest devuelve a veces 200 con `{ success:false, error }` en endpoints de facturación (`timbrar`, `changeXML`) en `testing/backend` (comportamiento de AGSVK-5447); en test se compara el `error`, no el código HTTP. ‹historical · P5450 · 2026-11-09›
- El filtro global de excepciones de Nest solo deja `statusCode, timestamp, path, method, message, code`: el `campo` que arma el servicio no llega al cliente. Afecta a los 400 de egresos y CxP. ‹verified-test · R5482, R5495 · 2026-11-09 y 2026-11-10›
- Errores de multer ("Too many files", "Unexpected field", "File too large") salen en inglés y sin `code`, también en importaciones. ‹verified-test · R5484, R5492, R5501 · 2026-11-10 a 2026-11-24›
- Los mensajes de validación de class-validator se apilan: un obligatorio faltante devuelve todos los mensajes de sus reglas juntos. ‹verified-test · R5482, R5495, R5497 · 2026-11-09 a 2026-11-11›
- Swagger de varios endpoints nuevos no documenta 401 ni 503 (egresos, CxP, adjuntos). ‹historical · R5484, R5495, R5496, R5497 · 2026-11-10 y 2026-11-11›
- CORS no expone `Content-Disposition`: el front no puede leer el nombre de archivo de las descargas. ‹verified-test · R5485 · 2026-11-12›
- `TextDecoder('windows-1252')` en el Node de api-test decodificaba como ISO-8859-1 (0x80 a 0x9F quedaban como controles C1); se corrigió con tabla propia (PR #800). Conviene revisar la versión de Node de test y producción. ‹verified-test · R5501, R5501rt · 2026-11-24 y 2026-11-26›

## 2. Resiliencia de BD (503) y repositorios Nest

- Patrón de la serie 5451/5470/5459: `query()`/`execute()` devuelven `[]`/0 con la BD caída y el código lo leía como "no existe". Los repositorios migrados usan `queryOrThrow`, `executeOrThrow`, `withTransactionOrThrow`, `executeWithValuesOrThrow` y responden 503 `No se pudo consultar la base de datos…`. Una sola definición de conexión perdida (`isConnectionError`, por `code` y, sin `code`, por texto; ya no usa `fatal`). ‹verified-test · R5451, R5470, E5459 · 2026-10-30 a 2026-11-30›
- Bitácora, último acceso y permisos/reportes por defecto van por `executeBestEffort`: si falla solo eso, la operación principal responde bien y queda un log. ‹verified-test · E5459 · 2026-11-30›
- Existe una guardia (`escrituras-por-query.guard.spec.ts`) que falla si alguien mete una escritura por `this.query()`. Excepción: `PassesMigrationRepository`. ‹verified-test · E5459 · 2026-11-30›
- Huecos conocidos de 5459: `quickUpdateStatus` de tareas usa `execute()` y con BD caída responde 500, no 503; `setMovimiento` deja un `.catch(console.error)` en el `CALL spAplicarIngresoCondicional` (el ingreso queda sin aplicar y responde éxito si la conexión cae justo ahí); `saveSchedules` de amenidades guarda horas vacías en fechas especiales porque el DTO rechaza `hora_inicio`/`hora_fin` en la raíz. ‹verified-test · E5459 · 2026-11-30›
- `cambiarPermisosMasivo` envuelve cualquier error en 500 (un 503 de `findUserIdsInCondo` sale como 500). ‹historical · R5470 · 2026-11-04›
- `addVivienda` conserva `INSERT_FAILED` (500), que con `executeOrThrow` casi no se alcanza. ‹historical · R5470 · 2026-11-04›
- `add-empleado` individual tardó 20 a 50 s y el xlsx de 3 empleados menos de 1 s con el mismo `spNuevoEmpleado`; el alta individual manda `vCargaId: ''` y el xlsx `null`. No se comparó con legacy. Acepta correos mal formados. ‹verified-test · R5451 · 2026-10-30›

## 3. Directorio y residentes

Dominio sugerido: `30-dominios/residentes/`.

- Reglas observadas en 5451 (secciones): crear sección 200; duplicado (igual, minúsculas, espacios al final) 409; borrar con viviendas 409 `Esta sección tiene viviendas asignadas…`; sección de otro condo 404 `La sección no existe en este condominio`. La plantilla de edición masiva deja `UserPassword` vacío. ‹verified-test · R5451 · 2026-10-30›
- Autorregistro: `tempUser/<condo>` con la solicitud de otro condo da 403 `La solicitud es de otro condominio…`; solicitud inexistente o ya atendida 404 `Esta solicitud ya fue atendida anteriormente.`. Para crear una solicitud de prueba se usó `verify` (legacy) más `request-access` (api-test). ‹verified-test · R5451 · 2026-10-31›
- Vehículos: update o borrado de uno inexistente o de otra vivienda 404 `El vehículo no existe en esta vivienda`. ‹verified-test · R5451 · 2026-10-30›
- Vivienda/usuarios (5470): `get/apartment/<id>` 200 sin campos de contraseña; id inexistente 404 `La vivienda no existe en este condominio`; `del-user` de usuario ajeno 404 `El usuario no pertenece al condominio o ya fue dado de baja`; sin token 401; id no numérico 400. ‹verified-test · R5470 · 2026-11-04›
- Directorio por rol del token (5518): `get/all` toma el rol del token y la vista no admin solo trae viviendas visibles (`visibilidad = 1`) con lista de campos permitidos; `get/residents` y `get/all-permisos` solo admin (403 a los demás); `findResidentsByCondoId` arregla `UserId` NULL en residentes sin perfil. Solo hay plan, sin resultados. ‹historical · P5518 · 2026-11-05›
- Importación CSV de viviendas (5516, PR #756): transacción en Nest con orden de locks condo, sección `FOR SHARE`, vivienda, usuario; ya no usa `psNuevoUsuario`. Con borrado concurrente de la sección: o la fila falla con `No se pudo dar de alta el contacto: su sección se borró durante la importación`, o el borrado responde 409, o el borrado gana antes y se crea una sección nueva. Dos importaciones simultáneas con la misma sección nueva dejan una sola sección. Truncados: sección 75, vivienda 50, nombre 75, teléfono 80; coordenadas a 5 decimales. ‹verified-test · R5516 · 2026-11-23›
- La clave de contacto principal distingue mayúsculas en la sección (viene de AGSVK-5341, el código dice replicar al legacy): "QA 5516 A" y "qa 5516 a" dejan dos contactos principales de la misma vivienda. ‹verified-test · R5516 · 2026-11-23›
- Las pantallas del directorio seguían en Mithril llamando al legacy al 2026-10-30 y no se encontró consumidor de los endpoints de 5470 en `vivook-angular` (clon local del 31/08). ‹historical · P5451, P5470 · 2026-10-30 y 2026-11-02›

## 4. Facturación (CFDI)

Dominio sugerido: `30-dominios/facturacion-cfdi/`.

- Errores no-axios al timbrar: se registran con factura, condominio y stack y responden 500 `Ocurrió un error inesperado al timbrar. Intenta de nuevo en unos minutos.`; el motivo de panel-cfdi se sanea (espacios y saltos a un espacio, máximo 500 caracteres con `…`, vacío = genérico). La respuesta puede llegar a 518 caracteres (el tope aplica antes del prefijo `Error al timbrar: `). ‹verified-test · R5450 · 2026-11-09›
- "Factura sin XML": `El xml es requerido.` en `timbrar/:cfdi_id` y `changeXML`; CFDI inexistente o de otro condo en `changeXML`: `No existe la factura.`. No hay CFDI sin XML alcanzable desde la UI porque el legacy siempre inserta `cfdis` con XML (`Factura.js:1170, 1697`): CA3 solo por código y tests. ‹verified-test · R5450 · 2026-11-09›
- Un emisor sin timbres (229212) devolvió `Cannot read property 'id' of undefined` de panel-cfdi al timbrar; Nest lo reenvía igual que el legacy (observación baja). ‹verified-test · R5450 · 2026-11-09›

## 5. Control de Egresos (épica 4458)

Dominio sugerido: `30-dominios/control-egresos/`. Endpoints bajo `/api/--reportes/control-egresos` (listado `GET`, `/catalogos`, `/excel`, alta `POST`, `PUT /{id}`, `GET /{id}`, `/marcados/borrar`, `/marcas`, `/{id}/marca`), adjuntos bajo `/api/--reportes/adjuntos/:tipo/:id` y póliza/cheque bajo `/api/--reportes/impresos`.

### Listado, catálogos y Excel (5481, 5485)
- Listado: mes en curso por omisión, paginación 100/200/500, orden de 9 columnas con desempate por Id, `total` y `sumaImporte` con el mismo WHERE; `CondoId`/`UserId` en el query dan 400 `property … should not exist`; `identificador` (IdHex) reemplaza los demás filtros por paridad con el legacy (pregunta abierta para producto). Solo hay plan de 5481, sin resultados. ‹historical · P5481 · 2026-11-09›
- Excel: mismas filas, suma y orden que el listado (19 = 19 en la prueba), fecha e importe numéricos, 13 encabezados igual al legacy; `pagina` o `tamano` en `/excel` dan 400; permiso Egresos ≥ 1; tope de 50 000 renglones por unitarias. ‹verified-test · R5485 · 2026-11-12›
- Paridad con legacy: la etiqueta "Mostrando información de N egresos" del PHP no cuadra con su grid con "solo confirmados" o identificador (bug del legacy que Nest corrige); el legacy exporta la fecha como texto y Nest como número. ‹historical · P5481, R5485 · 2026-11-09 y 2026-11-12›

### Alta y edición (5482)
- Reglas: fecha anterior al cierre 400 `EGRESOS_FECHA_CIERRE` (el día del cierre pasa); referencia obligatoria si la forma de pago no es EF; importe ≥ 0 con 2 decimales; sin cuenta PayPal; confirmado 409 `EGRESOS_CONFIRMADO`; importe de un egreso que viene de CxP 409 `EGRESOS_IMPORTE_CXP`. `PUT {}` 200 sin historial. Historial: un `Nuevo` por alta y un `Editar` por edición en `--bitacora-mov`. ‹verified-test · R5482 · 2026-11-09›
- En edición se valida también la fecha guardada: un egreso en periodo cerrado no se puede editar ni mover (más estricto que el PHP, que solo valida la fecha nueva, `EgresoNuevo_events.php:435-442`). ‹verified-test · R5482 · 2026-11-09›
- Proveedor al vuelo: se reutiliza por nombre normalizado en espacios y mayúsculas sin acento; **el duplicado por mayúscula acentuada ocurre también en el legacy** (columna latin1 con bytes UTF-8; `src/shared/proveedores/proveedores.repository.ts:94-104`) y afecta igual a CxP. Dos altas simultáneas pueden duplicar el proveedor (sin índice único). ‹verified-test · R5482 · 2026-11-09›
- Otros: la forma de pago se guarda como llega (`ef` en minúsculas); `update-egreso` de conciliación borra el texto `Proveedor` si no se envía y no pasa por las reglas nuevas; Datos financieros (Angular, `datos-financieros.component.ts:166`) muestra la fecha de corte un día antes por interpretar en UTC y puede recorrer el cierre si se guarda sin tocarla. ‹verified-test · R5482 · 2026-11-09›

### Acciones: marcar, confirmar, borrar (5483, rechazado)
- Bug bloqueante: `DELETE /control-egresos/{id}` de un egreso con adjunto respondió 500 y no lo borró (individual y masivo; en el masivo un solo egreso con adjunto tira todo el lote); el re-test del 10/11 (`testing/backend` en `318da1c`) siguió en 500. Las pruebas unitarias no lo detectaron porque simulan la BD. ‹verified-test · R5483 · 2026-11-10›
- Reglas: marcas vigentes = ayer y hoy (el legacy solo hoy); confirmar un conciliado 409 `EGRESOS_CONCILIADO` (el legacy no lo bloqueaba); confirmar/desconfirmar no deja historial (igual que el legacy); borrar deja bitácora `Borrar` con `IdMovimientos`; borrar el egreso de pago de una CxP reabre el saldo. Marca huérfana de un egreso borrado desde el PHP se queda y aparece en `rechazados` como `no_encontrado` en cada borrado masivo. ‹verified-test · R5483 · 2026-11-09›
- Un ingreso del mismo condo da 404 al marcar, confirmar o borrar por estos endpoints; `DELETE /control-egresos/marcas` no toca las marcas de ingresos (`seleccionar-aux` Tipo I). ‹verified-test · R5483 · 2026-11-09›

### Adjuntos S3 (5484)
- Límite 8 MB (8 388 608 B exactos se rechazan con 400 `ADJUNTOS_ARCHIVO_GRANDE` por el `fileSize` de multer; 8 388 607 B pasa); extensión fuera de lista 400 `ADJUNTOS_EXTENSION_NO_PERMITIDA` (`.PDF` en mayúsculas pasa); `.txt` renombrado a `.jpg` se guarda como archivo (paridad con `finfo_file` del legacy); JPEG dañado 400 `ADJUNTOS_IMAGEN_INVALIDA`; foto con EXIF se endereza; nombre truncado a 100 caracteres; acentos descargan sin acento. Rutas S3: `Attach/<condo-xid>/Pictures/<sha1>.<ext>` con miniatura `Pictures/tn/tn.<sha1>.<ext>` y `Files/`. ‹verified-test · R5484 · 2026-11-10›
- Egreso o CxP no editable (confirmado, aprobada, con pagos) 409 `ADJUNTOS_NO_EDITABLE`; borrar un adjunto compartido entre egreso y CxP solo lo desliga del egreso. Las miniaturas `tn/` se quedan en S3 al borrar el dueño completo (egreso o CxP), no al borrar el adjunto. ‹verified-test · R5484, R5495 · 2026-11-10›
- Aviso para el front: el `.txt` como `.jpg` no da 400 (la tabla del dev lo decía). ‹historical · R5484 · 2026-11-10›

### PDF de póliza y cheques (5486)
- Posiciones del cheque iguales al legacy con 0.00 mm (individual, calibración/muestra, masivo) usando un formato real del condo; la póliza de marcados borra solo las marcas del usuario y del tipo (E o XP); id de otro condo 404 `IMPRESOS_MOVIMIENTO_NO_ENCONTRADO`, formato ajeno 404 `IMPRESOS_FORMATO_NO_ENCONTRADO`. ‹verified-test · R5486, R5486rt · 2026-11-12 y 2026-11-13›
- Importe con letra: `src/financiero/numero-a-letras.ts` (compartido con recibos, avisos de cobro y Pinpeo) ponía siempre `DE` tras millones y `DÓLARE` para USD; el re-test (PR #698) lo resolvió en una función propia del módulo (`numero-en-letras.ts`) con centavos `NN/100`. Desviaciones aceptadas frente al legacy: `UN PESO` por `UNO PESOS`, `MIL UN` por `MIL UNO`, `DE` solo en millones exactos, sin doble espacio. Los defectos del archivo compartido siguen pendientes en ticket aparte. ‹verified-test · R5486, R5486rt · 2026-11-12 y 2026-11-13›
- El cheque `tipo: egreso` imprime cualquier movimiento del condo (falta `Naturaleza = 'E'` en `findMovimientosParaCheque`; el legacy hace lo mismo). El `M.N` del importe con letra depende de `CondoCountry` del condo: cambió entre el 13/11 y el 19/11 por configuración, no por código. ‹verified-test · R5486, R5500 · 2026-11-12 y 2026-11-19›
- La hoja de muestra desplegada en api-test no coincide con el código mezclado (texto de `DOSCIENTOS CINCUENTA`): conviene revisar qué build estaba arriba. ‹historical · R5486rt · 2026-11-13›

### Angular (5488 a 5491)
- Listado ✅: filtros se conservan en la URL (`anyo`, `mes`, ids, `pagina`, `tamano`); rango inicio > fin "El inicio debe ser anterior al fin"; clip con "N adjuntos"; permisos por nivel (1 solo lectura, 2 Nuevo/Importar/marcar, 3 Editar/confirmar/borrar) y guard de ruta Egresos ≥ 1. ‹verified-test · R5488 · 2026-11-12›
- Rechazos: proveedor es texto libre (no hay autocomplete ni endpoint de proveedores en Nest) pero el backend lo exige; "Imprimir cheque" aparece aunque `formatos-cheque` devuelva `[]`; póliza y cheques no se deshabilitan sin marcas; 3 clics rápidos = 3 `POST /impresos/poliza`; la liga a la CxP es un `<p>`. ‹verified-test · R5488 · 2026-11-12›
- Trampas de front: vivook-angular#1406 (abierto) duplica el Excel ya mergeado y rompe compilación al mezclarlo; los errores del Excel llegan como Blob y se muestra el genérico; forma de pago muestra dos "Efectivo" (01 SAT y EF; solo EF exime referencia, paridad con legacy); la casilla de encabezado marca hasta 2000 y al quitarla borra todas las marcas del usuario. ‹verified-test · R5488 · 2026-11-12›

### Importación de egresos (5492)
- Archivo: `ARCHIVO_REQUERIDO`, `ARCHIVO_NO_CSV` (`.CSV` en mayúsculas pasa), `CSV_MAL_FORMADO`, `SIN_FILAS`, 2000 filas OK y 2001 `DEMASIADAS_FILAS`, más de 1 MB 413, separador equivocado `ENCABEZADO_INVALIDO`; UTF-8 con y sin BOM, Windows-1252, CRLF/LF/CR. ‹verified-test · R5492, E5492 · 2026-11-17›
- Bug de backend (ticket aparte): sin `soloValidar`, Nest inserta las filas válidas aunque otras traigan error (el front lo filtra). El encabezado solo se valida con ≥ 10 columnas (sin encabezado se pierde la primera fila); ID de proveedor inexistente crea un proveedor con ese número como nombre; `100,5` en condo de punto decimal se guarda como 1005 (igual que el legacy); dos POST simultáneos duplican; se aceptan fórmulas `=`/`+`/`@` (riesgo de CSV injection al exportar). ‹verified-test · R5492 · 2026-11-17›
- No cubierto: condominio con coma decimal (`;`), por no haber condo de prueba así. ‹historical · R5492 · 2026-11-17›

## 6. Cuentas por pagar (épica 5480)

Dominio sugerido: `30-dominios/cuentas-por-pagar/`. Endpoints bajo `/api/--reportes/control-cxp` (listado, `/catalogos`, `/excel`, `POST /`, `GET/PUT/DELETE /:idCxP`, `PUT /:idCxP/estatus`, `PUT /estatus`, `POST/DELETE /:idCxP/marca`, `POST /marcas/filtro`, `DELETE /marcas`, `POST /:idCxP/pagos`, `POST /con-pago`, `/importar`, `/importar/plantilla`).

- Listado: `dias` al vencimiento (10 = "Pagar en 10 días", 0 = "Pagar hoy", −5 = "Retraso de 5 días"); `pagado` y `saldo` redondeados a centavos; `sumaSaldo`, `sumaImporte` y `total` con el mismo WHERE que el listado; forma de pago sí filtra (el PHP no); texto `%` y `_` literales; periodo inválido `CXP_PERIODO_INCOMPLETO`/`_INVERTIDO`/`_FUERA_DE_RANGO`. Diferencias aceptadas con el PHP: `sumaSaldo` no coincide con su encabezado (suma importe bruto y exige fondo), el clip de adjuntos nunca sale en el PHP (`0 as Imagenes`), CxP con Estatus NULL no salen en ninguno. ‹verified-test · R5494 · 2026-11-10›
- Alta/edición/borrado (5495): obligatorios 400; aprobada 409 `CXP_APROBADA`; con pagos 409 `CXP_CON_PAGOS`; `ProximoRecurrente` con fin de mes (31/01+1 = 28/02, 29/02 en bisiesto, +2, +3, +6, +12); recurrencias válidas 0/1/2/3/6/12; cierre se valida en alta y edición pero **no en el borrado** (el legacy no validaba nada, decisión del PO). Borrar la CxP solo borra sus adjuntos (en el PHP, `CxPNuevo.php` ejecuta `DELETE FROM vimages/vfiles WHERE IdEgreso=<IdCxP>`: bug legacy que puede borrar adjuntos de egresos ajenos, por eso no se borró desde el PHP). ‹verified-test · R5494, R5495 · 2026-11-10›
- Aprobación (5496): el masivo (`PUT /estatus`) afecta exactamente el filtro en todas las páginas, respeta el banco (el legacy lo ignoraba), deja aprobadas las que tienen pagos (`omitidasConPagos`), tope de 2000 (`CXP_DEMASIADAS`); `DELETE /marcas` quita todas las marcas XP del usuario en el condo, no solo las del periodo; aprobar no revisa la fecha de cierre (como el legacy); `cxp-en-transito` suma las aprobadas sin pago. ‹verified-test · R5496 · 2026-11-11›
- Pagos (5497): exige CxP aprobada (`CXP_NO_APROBADA`), no excede el saldo (`CXP_PAGO_EXCEDE_SALDO`); tres pagos paralelos por el saldo: solo uno pasa; "Agregar y crear egreso" usa la cuenta del pago y hace rollback de la CxP si falla el egreso; el egreso sale con `vieneDeCxP: true`; permisos CxP ≥ 2 (pago) y ≥ 3 (con-pago). Con varios pagos parciales los adjuntos se ligan solo al último egreso (paridad con legacy; falta confirmación de producto). Adjuntos solo se suben antes de aprobar. ‹verified-test · R5497 · 2026-11-11›
- Excel (5499): 14 columnas (las 10 del legacy más Vencimiento, Días, Identificador, Pagado y renglón Total), nombre de archivo `<condo-xid>-CxP.xlsx`, tope 10 000, `pagina`/`tamano` dan 400; CxP con importe 0: legacy "No pagada", Nest "Pagada". ‹verified-test · R5499 · 2026-11-19›
- Póliza y cheques (5500): folio hex del Id, póliza de marcadas ordenada por Referencia y fecha (el legacy por id), cheque con las mismas posiciones; imprimir una póliza individual no toca las marcas (el legacy las borraba). ‹verified-test · R5500 · 2026-11-19›
- Importación (5501): plantilla `CxPMasivo.csv` con BOM y 11 columnas con catálogos tras `###`, sin cuenta de pasarelas (`Ba-PayPal`); todo-o-nada con errores `fila`/`campo`/código, respondiendo 200 con `insertados: 0` (el comentario del dev decía 400); `PROVEEDOR_NO_EXISTE` para ID ajeno; `CXP_IMPORTAR_SIN_PERMISO` con CxP < 2; límites 2000 filas y 1 MB; proveedor nuevo con Ñ/acentos en otra caja se creaba duplicado al guardar y se corrigió en el re-test. ‹verified-test · R5501, R5501rt · 2026-11-24 y 2026-11-26›
- Cron de recurrentes (5502, PR #707): diario 01:00 CDMX, solo con `NODE_ENV=production` y `CXP_RECURRENTES_CRON_HABILITADO=true` (apagado en testing a propósito); ventana de 31 días hacia atrás, solo condominios Suscritos o Prueba vigente, copia `FormaPago` y `Exportado=0`, marca la original `Ejecutado='y'`, una copia por corrida. La salida del arnés local (base MariaDB desechable) muestra 22 PASS y 0 fallas, pero no hay resultados formales. ‹historical · P5502, E5502 · 2026-11-13›
- Angular (5503, parte técnica): errores con "Reintentar", respuestas fuera de orden descartadas, 401 no manejado por el interceptor (se queda en la pantalla), URL editada a mano con valores por omisión, doble clic en Aprobar = 1 PUT, selector de periodo a 320 px cortado; histórico termina el 31/dic del año en curso. ‹verified-test · R5503 · 2026-11-26›

## 7. Monato (segundo riel SPEI, épica 5283)

Dominio sugerido: `30-dominios/pagos/` (o `monato-spei` si se crea). Datos de prueba: condominios de Monato en pruebas Maqcondo 10567 y Condo Barbosa 1138; Hogsmeade 223385 tiene STP.

- Ambientes: `nest-monato` no está dado de alta en ningún servidor al 2026-11-11; en api-test `/api/monato/health` y `/webhooks/money-in` dan 404. La prueba completa se hace con `nest-monato` local de `testing/backend` contra una MariaDB 10.4 desechable (estructura copiada de producción con `SHOW CREATE TABLE`, `sql_mode ''`), Fincore simulado por HTTPS y Mailgun falso. ‹historical · R5560, R5563, R5565 · 2026-11-10 a 2026-11-24›
- Variables: `nest-api` de `testing/backend` no arranca sin `MONATO_BASE_URL` (https), `MONATO_CLIENT_ID`, `MONATO_API_KEY` y `MONATO_CLIENT_SECRET`; hay que agregarlas al `.env` de producción antes de desplegar MON-3. ‹verified-test · R5560 · 2026-11-10›
- Cliente Fincore (5569): token con caché y renovación 2 min antes de vencer; `expires_at` en UTC-6; llave de idempotencia de Money Out como UUID v5 del cuerpo; reintentos solo en GET y en POST con llave; 401/403 renuevan una vez; máximo 10 llamadas simultáneas; un 401/403 sin header `x-amzn-ErrorType` se clasifica `UNEXPECTED` y no renueva. Regresión en api-test bloqueada por infraestructura ese día. ‹verified-test · R5569 · 2026-11-09›
- Webhook (5560): token en header (sin token o incorrecto 401); `id_msg` repetido repite la respuesta original; MONEY_IN a CLABE inexistente 422 `CLABE inexistente`, cancelada 422 `CLABE cancelada`, bloqueada/suspendida 201; fallo de procesamiento reprocesado por cron (3 intentos y `fallido` con alerta `evento_fallido`); BD caída 503 siempre (nunca 422); logs con CLABE enmascarada. `/health` responde 200 aunque la BD esté caída. ‹verified-test · R5560 · 2026-11-10›
- Enrutamiento por proveedor (5561): condominio STP igual que antes; condominio Monato muestra la CLABE vigente de `monato_clabes`; nunca se muestra la de otro proveedor; `assertCanActivateMonato` rechaza con 409 si STP está activo (probado en Hogsmeade y en un condo de Chapultepec); `hello` coherente (`stpActive`, `speiProvider`). Hallazgo: `GET /api/--financiero/payment-methods/:AptId` solo consulta STP y con Monato devuelve `speiClabe: null` (la usa la API pública de Aria para decirle al residente cómo pagar). ‹verified-test · R5561 · 2026-11-10›
- Observaciones preexistentes de node en producción descubiertas en 5561: `send-edo-cta/v2/:AptId` agrega un correo personal ajeno a Vivook a los destinatarios (commit del 2025-12-19; prioridad alta de privacidad; el valor se omite aquí), se cae con `adminEmail: []`, se cae con `pdf-generator/estado-cuenta/:AptId` sin `data`, y "Enviar/Imprimir estado de cuenta → Generar archivo" en Mithril da 500 porque manda `aptIds` y node espera `ApartmentsId`. ‹verified-test · R5561 · 2026-11-10›
- Saldo y alertas (5563): consulta cada 30 min el `availableBalance` en Fincore, resta retransferencias `pendiente`/`enviando` y guarda en `monato_saldos`; alertas `saldo_bajo` y `saldo_error` (una alerta hasta recuperarse, un correo por apertura y uno por cierre); `alcanzaPara` rechaza montos no válidos; con Fincore sin respuesta la corrida tarda ~90 s (3 intentos de 30 s); el correo usa la plantilla de residentes (trae pie de Stripe/App). Observación: la cuenta del cliente resta todas las pendientes, también las de condominios con BU propia (doble descuento; depende de P17). ‹verified-test · R5563 · 2026-11-11›
- Money In (5564): crea el ingreso `Pago Monato: {tracking_key}` (`Transferencia Monato:` si es `INT_CREDIT`), lo aplica con `spAplicarIngresoCondicional` (igual que STP), una vez por transacción aunque lleguen 4 avisos; recibo por correo a residentes activos y copia a admins según `EnvioEdos` y `sendReciptAdmins`; `transaction_date` solo en formato `YYYY-MM-DD HH:MM:SS` (ISO deja `fecha_transaccion` NULL y `FechaMov` = día de proceso); `SPEI_CREDIT` con monto inválido recibe 201 y luego falla; las alertas de saldo bajo por condominio llegan agrupadas en un solo correo. ‹verified-test · R5564 · 2026-11-13›
- MON-11 (5566): pantallas con CLABE ahora piden `speiProvider = 'MONATO'` además de `stpActive`; con Monato "Cuentas CLABE referenciadas" solo ofrece el PDF y `stp-onboarding` redirige a `pagos/stp`; el CRM gana el menú "Monato" de solo lectura (lista y detalle, 404 si el condo no es de Monato, 401 sin token). Con STP y una vivienda sin CLABE, el recuadro "Cuenta CLABE" de Angular dejó de salir (cambio de comportamiento menor). Se probó local con una precarga que bloquea toda escritura. ‹verified-test · R5566 · 2026-11-19›
- Cuenta destino (5571): CLABE de 18 dígitos con dígito verificador y banco por `BIM` en el catálogo de Fincore (`GET /v1/banks`), registrada como instrumento `RECEIVER`; la anterior pasa al historial (`reemplazado_by`, `reemplazado_at`), misma CLABE reactiva su fila, titular el que conserva Monato. Observación media: la ruta `PUT /api/--crm/monato/condominios/:condoId/cuenta-destino` de crm-nest #44 solo pide sesión del CRM (sin rol). Pruebas en api-test con token de servicio del CRM. ‹verified-test · R5571 · 2026-11-11›
- Retransferencia (5573, 5565): `MonatoEnviosService` envía con llave de idempotencia estable (misma llave y cuerpo tras corte de red = una transacción en Fincore); descripción recortada a 40 sin acentos; saldo insuficiente no envía y reintenta a +300 s; 5 envíos sin confirmar abren `retransferencia_envio_incierto`; llave de 20 h por vencer abre alerta; filtros `SOLO`/`EXCLUIR` de condominios en configuración. 500 `10-E5000` se trata como incierto (no paga doble). El cron de recuperación no usa el filtro de MON-15 (liquidó una retransferencia de un condominio fuera del filtro; reportado en MON-15). ‹verified-test · R5573, R5565 · 2026-11-25 y 2026-11-24›

## 8. Login y estatus de cuenta (5586)

Dominio sugerido: `30-dominios/accesos/` (o `autenticacion-login`).

- Con contraseña correcta, `POST /api/v2/auth/login` con `accountStatusMessages: true` regresa en `condos[].error` la llave `Condominio cancelado`, `Apartamento inactivo` o `Usuario inactivo` (+ ` / Admin`); suspendido regresa `Supendido / Pago / Admin` (con esa ortografía). Orden Condominio, Vivienda, Usuario. Contraseña incorrecta siempre 401 `Usuario / Contraseña incorrecta.`. ‹verified-test · E5586, R5586a, R5586b · 2026-11-18 a 2026-11-26›
- Reglas acordadas en QA el 2026-11-19 y 26/11: con varios condominios, los `C` (cancelado) y `D` (Lost) se ocultan de la respuesta y del token; con un solo condominio (o todos bloqueados) debe salir el modal del estatus, no "contraseña incorrecta"; `allCondosCancelled: true` produce un aviso con la lista. Pendiente de cierre: con un único condominio en `D` (y con dos en `D`) sigue saliendo 401 genérico porque `findUsersByCredentials` filtra `D` en la consulta antes de saber si hay otro condominio; si producto decide que se quede así, debe escribirse en el ticket. ‹verified-test · R5586a, R5586b · 2026-11-26›
- La app (APK de release) apunta a Nest de producción (`api-nst`), que tiene el hotfix #733 pero no #747; los casos de condominio cancelado en la app quedan ⏸ hasta tener un build contra api-test o #747 en producción. La app muestra primero el selector y el modal al elegir (la web abre el modal directo). ‹verified-test · R5586b · 2026-11-26›
- "Olvidé mi contraseña" quedó fuera del alcance por acuerdo en comentarios del ticket (el reseteo en sitios cancelados o suspendidos también cambia la contraseña y no afecta porque el estatus bloquea el acceso). Un admin con vivienda inactiva ve un modal no definido en el ticket (pregunta abierta para producto). Modal "Condominio cancelado" contacta por `mailto` al área de pagos, igual que suspendido y prueba. ‹historical · E5586 · 2026-11-18›
- Un condominio que se bloquea con el selector abierto deja la pantalla cargando sin mensaje (el `login-condo` sí responde 401). ‹historical · E5586 · 2026-11-18›

## 9. Sitio de marketing (vivook-web)

Proyecto sugerido: `20-proyectos/marketing-seo/`. El sitio no tiene ambiente de test: se prueba en producción sin enviar formularios. ‹historical · P5532, P5538 · 2026-11-09›

- El botón flotante de `/demo` es el de WhatsApp (misma liga del Home); no hay Intercom en el sitio. En móvil/tablet (≤ 900 px) el botón se oculta mientras hay un formulario a pantalla completa por una regla de `landing-movil.js`. ‹verified-test · R5532 · 2026-11-09›
- Sello de reCAPTCHA (PR #137): en móvil queda encima del formulario a pantalla completa (`z-index` 201 contra 190). Observación media registrada en Jira el 2026-11-09. ‹verified-test · R5532, R5538 · 2026-11-09›
- Hashes de `/demo`: `#pruebagratis` y `#agendardemo` abren la pestaña; sin hash o hash desconocido abre "Prueba gratis" y se quita el `#`; el cambio de pestaña usa `history.replaceState`; se conservan los `?utm_…`; la atribución vive en la cookie `vvk_attr` y en `location.search`; GA4 manda `cta_click` con `placement=deep_link`. Escribir en "Agendar demo" dispara `demo_form_start` sin crear lead. Las ramas usan el typo `ASGVK-` (no salen buscando AGSVK). ‹verified-test · R5538, R5532 · 2026-11-09›

## 10. Otros hallazgos de plan sin resultados (solo plan)

- Syscom/RFID (5584, solo CSS): las celdas NFC/RFID salían de la fila por la regla global `.h-full { min-height: 100vh }`; el fix usa `h-[100%]` en `add-clave`, `add-clave-vehiculo` y `add-code` y `minmax(0,1.5fr)` en la tabla agrupada; la regla global se dejó sin tocar (~29 plantillas la usan). En producción el condominio con Syscom es CHAPULTEPEC (11597). ‹historical · P5584 · 2026-11-12›
- Correos de Node (5593, PR #1975 de vivook2020-node): marco nuevo (port de `email.template.ts` de Nest) solo para 7 condominios (11597, 223385, 226100, 1138, 230020, 229212, 226033); el resto recibe el HTML viejo; avisos de cobranza (`v2/send-avi-cbo-cobranza`, `v3/send-avi-cbo-gral`, `v2/send-avi-cbo/:AptId`) y el cron `paymentAdvice` salen a propósito con el diseño viejo (`useLegacyTemplate: true`); colores por variante: residente verde, admin azul, Vivook naranja; `api-vvk` es el mismo en test y producción. Solo hay plan. ‹historical · P5593 · 2026-11-11›

## Contradicciones

| Tema | Versión A | Versión B | Estado |
|---|---|---|---|
| `maxaptos` de Oaxaca city test (234363) | 10 (P5451, 2026-10-30; P5516, 2026-11-23, "revisar `viviendas/count`") | 600, confirmado en el CRM legacy (R5516, 2026-11-23) | pendiente (posible cambio de plan entre fechas) |
| Formato de importe en la hoja de muestra del cheque | Código del PR: `(DOSCIENTOS CINCUENTA 00/100 MN)` | api-test desplegado: `DOSCIENTOS CINCUENTA PESOS 00/100` (R5486rt, 2026-11-13; R5500, 2026-11-19) | pendiente: build desplegado distinto del código |
| Resultado de 5586 | ✅ con observaciones (E5586, 2026-11-18) | ❌ (retest 19/11 y 26/11) | explicado: cambios posteriores (#736, #747) y una regla acordada el 19/11; el último veredicto es ❌ |
| Orden de póliza de marcadas de CxP | El comentario del PR dice "igual que el legacy" | El legacy no ordena y Nest ordena por Referencia y fecha (R5500) | pendiente: documentación del PR inexacta |

## Datos sensibles omitidos

Correos personales y de usuarios de QA que aparecen en las fuentes, CLABEs (incluidas las falsas de prueba), tokens y JWT mencionados en los planes, nombres de residentes de prueba y de desarrolladores: no se copiaron. En su lugar se usa el rol (dev de Nest, admin QA, residente de prueba).
