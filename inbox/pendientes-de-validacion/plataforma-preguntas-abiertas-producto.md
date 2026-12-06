---
id: inbox-plataforma-preguntas-abiertas-producto
title: Preguntas abiertas para producto de la ingeniería de requerimientos (12/11/2026), por dominio
category: inbox
projects: []
tags: [preguntas-abiertas, producto, ingenieria-de-requerimientos, riesgos]
sources:
  - type: qa-review
    reference: qa-review-text/Ingenieria de requerimientos/preguntas-abiertas.md
documented_at: 2026-11-12
verified_at: null
confidence: pending-validation
status: requires-validation
sensitivity: internal
related: [plat-arquitectura-general, plat-roles-y-permisos]
---

# Preguntas abiertas para producto (por dominio)

Acumuladas por módulo durante la ingeniería de requerimientos y pendientes de respuesta al 12/11/2026. Criterio vigente: lo que hace Angular es lo actual; si solo existe en PHP/Mithril, manda el legacy. Cada bloque debería absorberse en el README del dominio indicado (sección de huecos o pendientes). Lo transversal (topología y permisos) ya está en [../../10-plataforma/arquitectura-general.md](../../10-plataforma/arquitectura-general.md) y [../../10-plataforma/roles-y-permisos.md](../../10-plataforma/roles-y-permisos.md).

## EGR → [control-egresos](../../30-dominios/control-egresos/README.md)

1. Angular abre la edición en PHP con `?IdMovimiento=<id>` sin cifrar, pero el PHP lee `Movimiento` cifrado: ¿funciona o es defecto?
2. Nest valida cierre y conciliación al confirmar/borrar y el PHP no: ¿ese endurecimiento es la regla oficial?
3. Las marcas del grid PHP valen solo el día: ¿deben expirar en Nest/Angular?
4. Cheques masivos y aviso de egreso sin equivalente en Angular/Nest: ¿se migran?
5. La importación CSV no exige referencia por forma de pago ni da de alta el proveedor: ¿se iguala al alta individual (AGSVK-5487)?

## ADE → [control-ingresos](../../30-dominios/control-ingresos/README.md) (adeudos y cuotas)

1. Bajar el importe de un adeudo ya aplicado: el legacy ajusta o borra aplicaciones y Nest lo rechaza (RN-ADE-012). ¿Regla vigente?
2. Factor, consumo medido, CSV, monto diferente, recargos masivos y lotes solo en PHP: ¿se migran o se retiran?
3. Adeudos recurrentes: PHP guarda una fecha fija (2020-11-07) y Nest calcula la recurrencia. ¿Quién ejecuta la generación periódica?
4. Fondo y clasificación presupuestal solo los exige el modal Angular, no el backend: ¿debe exigirlos Nest?
5. Angular aplica descuentos por Node (`aplicar-descuento`): ¿se migra y se unifica el mensaje de sobrepago?

## CXP → [cuentas-por-pagar](../../30-dominios/cuentas-por-pagar/README.md)

1. Solo se calcula `ProximoRecurrente`; nada genera las CxP recurrentes.
2. Pagar una CxP usa el permiso Egresos (no CxP) y "Pagar gasto" aparece aunque no esté aprobada.
3. CxPGeneraMasivos crea egresos al abrir la pantalla, sin confirmación, aprobación ni forma de pago.
4. ReporteLiquidacionCxP calcula abonos a cargos y no está en el menú: ¿vigente o de Ingresos?
5. Borrar una CxP elimina adjuntos por `IdEgreso`; la desaprobación masiva no revisa pagos: ¿bug o paridad?

## ING → [control-ingresos](../../30-dominios/control-ingresos/README.md) y [pagos](../../30-dominios/pagos/README.md)

1. ¿Siguen en uso Payment/PayPal/OXXO (PHP) y PagosRecurrentes? (marcados obsoletos por inferencia)
2. ¿Quién registra el ingreso de un pago Stripe por SPEI u OXXO? El webhook no está en los repos revisados.
3. El borrado masivo del listado PHP no revalida en servidor estatus confirmado ni permiso.
4. ¿Angular debe tener listado de ingresos con confirmar, aplicar y borrar por lote como el PHP?
5. Los webhooks de STP no muestran autenticación en código (posible riesgo de seguridad).

## BAN → bancos y conciliación (sin carpeta de dominio asignada; candidato a `30-dominios/bancos-conciliacion`)

1. Alta/edición/baja de bancos en Angular solo exige sesión; PHP exige permiso Bancos y cajas nivel 2/3.
2. ¿Traspaso atómico, con validación en servidor de origen distinto, saldo y destino?
3. Angular/Node permiten cuentas duplicadas y PHP no.
4. ¿El servidor debe validar que una combinación N:M cuadre en 0.00 y que los movimientos sigan pendientes?
5. ¿Qué pantalla Angular reemplaza eliminar traspaso, cheques, importación de estado de viviendas y cuentas administrativas?
- Riesgo: saldo inicial y monto de traspaso se guardan como entero en PHP/Node (posible pérdida de centavos).

## PRE → presupuesto y fondos (candidato a dominio propio)

1. Angular no tiene captura del presupuesto anual.
2. Fórmula y signo de "Diferencia" en Presupuesto vs Real (el PHP suma Saldo, no Importe).
3. Traspaso entre fondos: PHP trunca decimales y exige comentario; Angular acepta decimales, comentario vacío y hace dos POST sin transacción.
4. ¿Se bloquea borrar/reasignar un concepto con movimientos? (en PHP el bloqueo está comentado)
5. Transferir movimientos entre conceptos mueve ingresos y egresos juntos; faltan niveles de permiso de Reclasificación, Transferir y Clave SAT.
- Riesgos: Node no valida que los fondos del traspaso sean del condo; el init de presupuesto en Nest no coteja `condoId` con el JWT.

## EDC → estados de cuenta y avisos (candidato a dominio propio; relacionado con [control-ingresos](../../30-dominios/control-ingresos/README.md))

1. `EnvioEdos`: PHP usa P (solo principal), Nest/Angular T (todos). ¿Se confirma T?
2. ¿Se mantiene la excepción del condo 1138 en la redirección PHP → Mithril?
3. El masivo Angular no captura Asunto ni Comentarios y Mithril sí: ¿regresión?
4. Aviso de cobro, saldar centavos y masivo van de Angular a Node: ¿cuándo migran?
5. ¿"Mostrar estado de cuenta del condominio a" (T, X, M), `ComprobantePago` y DisableAdmin aplican igual en Angular, Mithril y app?
6. `avisos-pago` de Nest sigue con `EnvioEdos = P` mientras el estado de cuenta usa T.
7. Pago con tarjeta, domiciliación, reembolso Pinpeo y expediente solo existen en Mithril para el residente.
8. PHP filtraba movimientos por conceptos del usuario (`user_conceptos`); no se ve en Angular.
9. Vigencia y seguridad de los enlaces públicos de aviso de cobro, aviso de pago y estado de cuenta (posible exposición de datos).

## MOR → morosidad y convenios (candidato a dominio propio)

1. ¿Qué permiso se necesita para ver morosos y administrar convenios? El backend solo exige JWT.
2. ¿Quién pasa un convenio a Atrasado, Completado o Vencido?
3. ¿Fórmula del porcentaje de morosidad?
4. Adjunto del convenio: Angular 1 PDF de 5 MB; backend 20 archivos de 12 MB.
5. Inactivar está deshabilitado en la UI aunque el backend acepta estatus I.
- Riesgo: el PHP guarda los umbrales concatenando el parámetro en el UPDATE (solo `is_numeric`).

## FAC → [facturacion-cfdi](../../30-dominios/facturacion-cfdi/README.md)

1. `cfdis/cancelar` no filtra por condominio (Nest ni legacy): con un CFDI ajeno devuelve 201 y la URL que cancela ante el SAT (AGSVK-5447).
2. Niveles HIGH/ALL solo en la UI.
3. Sin timbres el error es técnico ("Cannot read property 'id' of undefined").
4. ImportarFacturas.ccp y loadFacturas/updateFacturas usan una llave fija en código por query string: ¿se migran o se dan de baja?
5. Por validar: unicidad de RFC y nombre de clientes, alcance de "exentos de IVA", precio y comisión de timbres, aislamiento de "Mis facturas" entre viviendas.

## SUS → suscripción y onboarding ([marketing-seo](../../20-proyectos/marketing-seo/README.md) / pagos)

1. ¿Un condo recién creado debe iniciar el onboarding en 1 de 5 porque el admin cuenta como contacto? (F-5 de AGSVK-5082)
2. ¿Qué pasa con CondoStatus y el trial al pagar o vencer? Webhooks de Stripe no auditados.
3. `/checkout-response` sin `sid` muestra éxito sin verificar el pago.
4. ¿Registro y planes equivalentes en vivook-web, PHP o Mithril? ¿Quién origina el handoff del sitio público?
5. Avisos obsoletos (UpdateNotice, PreviousVersionNotice); contraste del CTA "Contratar Vivook" (4.24:1); eventos PostHog fuera de master (#1254 cerrado).

## REP → reportes financieros y contabilidad

1. Resumen financiero, Cobranza (mensual y anual) y Control de cobranza sin versión Angular.
2. ¿Balance general e Ingresos por usuarios (PHP) obsoletos? Sin enlace; el OnValidate de Ingresos por usuarios siempre falla.
3. Póliza de un egreso sin cuenta contable de banco queda sin partidas; ¿bloquear borrar lotes de pólizas exportados?
4. Presupuestos y Morosos saltan a PHP salvo en `testCondos`: ¿cuándo se retira?
5. Bitácora y Verificación de correo: ¿permiso propio? Control de ingresos en Mithril no valida permiso al aplicar/confirmar/eliminar.
6. "Reporte Global" apunta a `CondoAdmin/General.php`, que no está en el repo de PHP.

## CFG → configuración del condominio

1. La fecha de corte se muestra un día antes en Datos financieros (RNF-DAT-004).
2. Datos generales y página pública no exigen administrador; el borrado de recordatorios de pago toma `CondoId` del body y su UPDATE concatena JSON (RN-CFG-006/030).
3. Configurar reportes no envía Bancos/Fondos al ocultarlos.
4. No se revalida que la URL directa del condo sea única; Angular usa vivook.com y Mithril sitio-priv.com con VivookPublicity = N.
5. El arranque del condo (asistente PHP, carga inicial Mithril, migración contable) sin equivalente en Angular.

## ACC → [accesos](../../30-dominios/accesos/README.md)

1. `bitacora-residentes` y `pases-vigentes` no declaran permiso en la ruta Angular.
2. `maxInvitados` es 2 por defecto pero la app de eventos exige más de 2.
3. Rangos distintos: 2 días (bitácora web), 30 (bitácora web de residentes), 31 (app).
4. ¿Dispositivos (`/dispositivos`, Firestore) es de control de accesos y con qué permiso?
5. ¿Cuándo se retiran la bitácora anterior y el backend Node de accesos?
- Sin documentar: Syscom/Hikvision, accesos rápidos con QR, póster/boletín PDF, endpoints de vehicle, pinpeo y legacy-access-control.

## COM → comunicación (candidato a dominio propio)

1. Fijar deshabilitado en Ver publicación aunque el endpoint existe (máximo 3 fijadas).
2. ¿Documentos, Teléfonos, Cosas perdidas y Compra-venta-renta tienen reglas propias?
3. ¿Existe la publicación de Morosos como sección?
4. Alcance de las notificaciones al aprobar una publicación (campo Envío, push, correo).
5. ¿Blog_maint.php sigue en uso?

## PAQ / SEG → paquetería y recorridos ([accesos](../../30-dominios/accesos/README.md))

1. ¿Qué proceso envía los recordatorios de paquetes (FrecuenciaRecordatorios) y a quién?
2. APIs de paquetería, recorridos y activos no validan módulo activo (ControlPaquetesActive, RecorridosActive, MantenimientosActive) ni rol.
3. `/recorridos-supervisor` no declara permiso.
4. ¿Se migran a Nest `complete/*` y `create/activity` de recorridos? ¿Control de activos en Angular?
5. Foto y firma de entrega de paquete solo las exige la app; ¿diferencia entre estatus bodega y resguardo?

## ENC / RES → encuestas y reservaciones

1. `answer-poll` v2 no valida en servidor cierre, voto duplicado ni audiencia (X/T/A/C); el v1 sí.
2. Encuestas tipo T (un contacto por vivienda): sin validación encontrada.
3. `nopermitirmorosos` de la instalación no se aplica en Nest ni Angular.
4. Alta y edición de instalaciones solo en Mithril.
5. Participantes, respuestas y fijar de encuestas siguen en Node; ¿solo el admin crea encuestas?

## SOL / NOT → solicitudes, tareas y notificaciones

1. Angular crea tickets (`new-task`) y sube adjuntos por Node, con la ruta Nest comentada: ¿backend vigente? (contradicción registrada en [../../10-plataforma/servicios-e-integraciones.md](../../10-plataforma/servicios-e-integraciones.md#contradicciones))
2. ¿Qué permiso gobierna el Listado de tickets de control gerencial y las Estadísticas por empleado?
3. La app solo exige título no vacío; Angular pide 3 a 70 caracteres.
4. En el tablero la tarjeta se mueve sin esperar al API y no se revierte si falla.
5. Filas con Producción = No en "Triggers de Correo"; límite de 5 comunicados/hora de WhatsApp en memoria de una instancia.

## DIR → [residentes](../../30-dominios/residentes/README.md)

1. Directorio Angular solo en `testing/frontend`; en master sigue Mithril y el enlace "Validar" apunta a Mithril (AGSVK-5353).
2. ¿`showphone` oculta el teléfono a los vecinos?
3. ¿Se mantiene el flujo del condo 7798 (viviendas = clientes, sin invitación)?
4. Proveedores, Vehicular y Miembros del comité (Mithril) sin versión Angular.
5. El rechazo de solicitudes legacy (GET en api-vvk, AutologinRouter) tiene el secreto del token en el código: ¿se rota y se apaga?
- Sin documentar: páginas PHP de contactos/viviendas.

## USR / EMP → usuarios, roles, sesión y empleados

1. Bloqueo tras más de 5 intentos fallidos solo en PHP; la web revela si un correo existe al recuperar contraseña (la app no, con límite 429).
2. El legacy compara y guarda contraseñas en texto plano; no se verificó si Nest aplica hash; `Login_events.php` inserta la contraseña tecleada en la tabla `gack` (riesgo alto).
3. `/api/--permisos/v1` solo exige sesión; nivel Datos generales 3 en el cliente.
4. ¿Un admin puede estar en varios grupos? La UI solo ofrece admins sin grupo; Nest toma el mayor nivel.
5. Turnos, departamentos, asistencias, vacaciones, incapacidades y prestaciones sin superficie vigente.
- No encontrado: `/api/v1/auth/password-recovery/request` (lo usa la app) no está en los clones de Nest ni Node.
