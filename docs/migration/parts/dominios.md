---
id: meta-migracion-parte-dominios
title: Reporte de migración de la parte dominios
category: meta
projects: []
tags: [migracion, dominios, epicas]
sources:
  - type: decision
    reference: docs/migration/brief-migracion.md
    note: brief común (2026-12-06)
documented_at: 2026-12-06
verified_at: null
confidence: documented
status: current
sensitivity: internal
---

# Parte dominios

## Trazabilidad

| Fuente (<source_id>/<ruta>) | Destino(s) | Acción | Notas |
|---|---|---|---|
| mem-qa-review/control-egresos-nest-qa.md | 30-dominios/control-egresos/README.md, impresos-y-exportables.md, importacion-csv.md; 30-dominios/cuentas-por-pagar/README.md; 30-dominios/control-ingresos/README.md (5615); 40-epicas/agsvk-4458-control-egresos.md; agsvk-4493-importaciones.md | consolidada | Recetas de navegador (parches XHR, lectura de PDF/xlsx, bloqueos del MCP, clon por HTTPS, jest) se resumen como enlaces a 50-estrategias; IDs de datos QA remitidos a 60-datos-qa (parte plataforma) |
| mem-qa-review/captura-pagos-4494-qa.md | 30-dominios/pagos/README.md; control-ingresos; importacion-csv.md; 40-epicas/agsvk-4494-captura-pagos.md; agsvk-4493-importaciones.md | consolidada | Recomendación de navegador (Edge) y sesiones → regla de plataforma, no se repite |
| mem-qa-review/pagos-masivos-4491-qa.md | 30-dominios/pagos/README.md; 40-epicas/agsvk-4491-pagos-masivos.md | migrada | |
| mem-qa-review/aviso-cobro-volumen-5872.md | 30-dominios/pagos/README.md (Aviso de cobro) | migrada | ID de condominio real → restricted |
| mem-qa-review/cfdi-sin-xml-no-reproducible.md | 30-dominios/facturacion-cfdi/README.md | migrada | Nombre del condominio del CFDI omitido |
| mem-qa-review/cfdi-test-sin-sandbox.md | 30-dominios/facturacion-cfdi/README.md | migrada | RFC del emisor omitido |
| mem-qa-review/configuracion-visitas-sin-datos.md | 30-dominios/accesos/README.md | migrada | |
| mem-qa-review/configurar-reportes-5830.md | 30-dominios/panel-de-control/README.md | migrada | |
| mem-qa-review/personal-tareas-5833.md | 30-dominios/tickets-incidencias/README.md | migrada | Receta de mutantes → 50-estrategias (no se repite) |
| mem-qa-review/panel-de-control-5619.md | 30-dominios/panel-de-control/README.md | migrada | Receta de Node local sin escrituras → 50-estrategias/api (no se repite) |
| mem-qa-review/recorridos-supervisor-qa.md | 30-dominios/supervisor-recorridos/README.md | migrada | Detalles de emulador → 50-estrategias/mobile |
| mem-qa-review/tickets-nest-seguridad-5262.md | 30-dominios/tickets-incidencias/README.md; residentes/README.md; condominios-estatus/README.md | consolidada | Correo de usuario de prueba excluido |
| mem-qa-review/aria-accesos-5628-qa.md | 30-dominios/accesos/README.md; 40-epicas/agsvk-5628-aria-accesos.md | consolidada | IDs de residentes/vigilantes de prueba y respaldos de emulador remitidos a 60-datos-qa; correo de vigilante excluido |
| mem-qa-review/nexpass-epica-5657-qa.md | 30-dominios/accesos/nexpass-syscom-hikvision.md; 40-epicas/agsvk-5657-nexpass.md | consolidada | Nombres de reporter/dev → roles |
| mem-qa-review/monato-epica-5283-qa.md | 30-dominios/pagos/spei-stp-monato.md; control-ingresos; 40-epicas/agsvk-5283-monato.md | consolidada | Rutas de scratchpad con secretos, login del CRM, idUser, vivienda excluida → restricted o excluidos; arneses locales → 50-estrategias/api |
| mem-qa-review/correo-duplicado-permitido.md | 30-dominios/residentes/README.md | migrada | |
| mem-qa-review/directorio-angular-ruta-y-7798.md | 30-dominios/residentes/README.md | migrada | Enlace `login-redirect` con `antkn` omitido (credencial de sesión en URL) |
| mem-qa-review/syscom-chapultepec-edge.md | 30-dominios/accesos/nexpass-syscom-hikvision.md | migrada | Preferencia de navegador → plataforma |
| mem-qa-review/otp-whatsapp-verificacion-qa.md | 30-dominios/prospectos-registro/README.md; 40-epicas/agsvk-5531-verificacion-telefono.md | migrada | Teléfonos → restricted (solo referencia) |
| mem-qa-review/condo-status-letras.md | 30-dominios/condominios-estatus/README.md | migrada | URL del CRM con IdOppty omitida (remitida a 60-datos-qa) |
| mem-qa-review/vivook-agents-local-evals.md | 30-dominios/asistente-aria/README.md; 40-epicas/agsvk-4607-aria-whatsapp-residentes.md | consolidada | Montaje técnico → 20-proyectos/aria y 50-estrategias; teléfonos excluidos |
| mem-qa-review/seo-northstar-qa-herramientas.md | 40-epicas/agsvk-5922-seo-northstar.md | migrada | Sin dominio propio (es proyecto marketing-seo) |
| skill-plan-de-pruebas-vivook/referencia/dominio.md | control-egresos, control-ingresos, facturacion-cfdi, accesos, residentes, tickets; 40-epicas/agsvk-4607 | consolidada | Secciones Comunicación, Onboarding y CRM sin material nuevo: quedan en el skill / otras partes |
| repo-vivook-qa-docs/docs/hallazgos-abiertos.md | panel-de-control, pagos, control-ingresos, accesos (QR, pases con foto, Syscom), tickets-incidencias, residentes, supervisor-recorridos | consolidada | Hallazgo "Rendimiento userdevices" no es de dominio → no migrado (pertenece a estrategias/CI) |
| qa-review-text/conocimiento-control-egresos-nest.md | control-egresos, cuentas-por-pagar, impresos, 40-epicas/agsvk-4458 | consolidada | |
| qa-review-text/tecnico-AGSVK-5489-vs-legacy-20261112.md | control-egresos/README.md (tabla legacy vs Nest); 40-epicas/agsvk-4458 | consolidada | |
| qa-review-text/borrador-ticket-permisos-edicion-masiva-excel.md | residentes/README.md; 40-epicas/agsvk-4485-directorio.md | consolidada | |
| qa-review-text/K3-AGSVK-5638-borrador.md | accesos/README.md; 40-epicas/agsvk-5628 | consolidada | Terminaciones de teléfonos omitidas |
| qa-review-text/AGSVK-5234-comentario-tickets.md | tickets-incidencias/README.md | migrada | |
| qa-review-text/AGSVK-5565-salida-local.txt | pagos/spei-stp-monato.md (tabla de estados) | consolidada | Importes y IDs de la base desechable no se copian |
| qa-review-text/qa-AGSVK-5341-ids.md | residentes/README.md | consolidada | SQL de borrado no se copia (borrador no ejecutado) |
| qa-review-pdf/Control de ingresos - Feedback detallado.pdf | control-ingresos/README.md | migrada | Leído (10 páginas) |
| qa-review-pdf/Tickets al admin Feedback.pdf | tickets-incidencias/README.md | migrada | Leído (5 páginas) |
| qa-review-pdf/Aria/Reporte QA ARIA (WhatsApp Residentes).pdf | asistente-aria/README.md; 40-epicas/agsvk-4607 | migrada | Leído (6 páginas); nombres en capturas omitidos |
| qa-review-pdf/poliza-cxp/poliza-nest.pdf | control-egresos/impresos-y-exportables.md | migrada | Leído (8 páginas); números de cuenta de prueba omitidos |

## Contradicciones

| A | B | Estado |
|---|---|---|
| mem-qa-review/control-egresos-nest-qa.md (5500, 19/11/2026): "Oaxaca ya no imprime `M.N`" | qa-review-pdf/poliza-cxp/poliza-nest.pdf (30/11/2026): póliza imprime `PESOS 00/100 M.N` con `RD$` | pendiente; registrada en impresos-y-exportables.md (`status: conflict`) |
| condo-status-letras: regla del 19/11 incluía `D` en el modal | Regla del 26/11 la reemplaza | resuelta por la propia fuente (la nueva sustituye); se documenta solo la vigente con mención |

## Datos sensibles excluidos (tipo de dato y fuente, nunca el valor)

- Teléfonos personales y de oficina: otp-whatsapp-verificacion-qa.md, vivook-agents-local-evals.md, aria-accesos-5628-qa.md, K3-AGSVK-5638-borrador.md, PDF de Aria.
- Correos personales/corporativos de usuarios de prueba y vigilantes: tickets-nest-seguridad-5262.md, aria-accesos-5628-qa.md.
- Login de usuario del CRM, idUser y rutas a archivos con secretos (secreto del CRM, `.env`): monato-epica-5283-qa.md.
- Nombre de persona real excluida y su vivienda/pago: monato-epica-5283-qa.md (referencia en restricted).
- ID de condominio real de cliente: aviso-cobro-volumen-5872.md (restricted).
- Terminación de CLABE: monato-epica-5283-qa.md (restricted).
- RFC del emisor: cfdi-test-sin-sandbox.md.
- Parámetro `antkn` de sesión en URL: directorio-angular-ruta-y-7798.md.
- Nombres de colegas (dev, producto, QA) sustituidos por rol.
- Saldo de una vivienda de evaluación de Aria: vivook-agents-local-evals.md.

## Pendientes de validación

- Estado actual de los hallazgos del reporte de Aria (13/10/2026) y del feedback de Control de Ingresos (05/10/2026).
- Re-test de 5662 tras desbloqueo por 5661; front 5489/5490/5491/5504/5850 en ❌ al cierre de la fuente.
- Registros de 5341 en Oaxaca: si se borraron y si `maxaptos` volvió a 10.
- Si el borrador de bug de edición masiva (4485) se publicó.
- Contradicción M.N de impresos.
- Pendientes de Monato en servidor/staging (ver épica 5283).

## Decisión sobre carpetas de dominio

Creadas (con material de las fuentes asignadas): facturacion-cfdi, control-egresos (3 archivos), control-ingresos, cuentas-por-pagar, accesos (2 archivos), pagos (2 archivos; Monato/STP como `pagos/spei-stp-monato.md` en vez de dominio `monato-spei`), residentes, condominios-estatus (cubre parte de `autenticacion-login`), tickets-incidencias (absorbe `personal-y-tareas`), panel-de-control (absorbe configurar-reportes), supervisor-recorridos, asistente-aria (equivale al `aria` propuesto), prospectos-registro.

No creadas (sin material propio en mis fuentes; quedan como candidatas en inbox de plataforma/historial): bancos-conciliacion, presupuesto, estados-de-cuenta, morosidad, comunicacion-avisos, visitas (fusionado en accesos), reportes (fusionado en panel-de-control), onboarding-trial, marketing-atribucion (cubierto por 40-epicas/5154 y 20-proyectos/marketing-seo), crm-oportunidades, sesion-y-seguridad-app, correos-notificaciones. La parte historial y plataforma las listan con fuente.

## Documentos creados (id → archivo)

| id | Archivo |
|---|---|
| dom-control-egresos | 30-dominios/control-egresos/README.md |
| dom-control-egresos-impresos | 30-dominios/control-egresos/impresos-y-exportables.md |
| dom-control-egresos-importacion | 30-dominios/control-egresos/importacion-csv.md |
| dom-cuentas-por-pagar | 30-dominios/cuentas-por-pagar/README.md |
| dom-control-ingresos | 30-dominios/control-ingresos/README.md |
| dom-pagos | 30-dominios/pagos/README.md |
| dom-pagos-spei-stp-monato | 30-dominios/pagos/spei-stp-monato.md |
| dom-facturacion-cfdi | 30-dominios/facturacion-cfdi/README.md |
| dom-accesos | 30-dominios/accesos/README.md |
| dom-accesos-nexpass | 30-dominios/accesos/nexpass-syscom-hikvision.md |
| dom-residentes | 30-dominios/residentes/README.md |
| dom-condominios-estatus | 30-dominios/condominios-estatus/README.md |
| dom-tickets-incidencias | 30-dominios/tickets-incidencias/README.md |
| dom-panel-de-control | 30-dominios/panel-de-control/README.md |
| dom-supervisor-recorridos | 30-dominios/supervisor-recorridos/README.md |
| dom-asistente-aria | 30-dominios/asistente-aria/README.md |
| dom-prospectos-registro | 30-dominios/prospectos-registro/README.md |
| epic-agsvk-4458-control-egresos | 40-epicas/agsvk-4458-control-egresos.md |
| epic-agsvk-4485-directorio | 40-epicas/agsvk-4485-directorio.md |
| epic-agsvk-4491-pagos-masivos | 40-epicas/agsvk-4491-pagos-masivos.md |
| epic-agsvk-4493-importaciones | 40-epicas/agsvk-4493-importaciones.md |
| epic-agsvk-4494-captura-pagos | 40-epicas/agsvk-4494-captura-pagos.md |
| epic-agsvk-4607-aria-whatsapp-residentes | 40-epicas/agsvk-4607-aria-whatsapp-residentes.md |
| epic-agsvk-5283-monato | 40-epicas/agsvk-5283-monato.md |
| epic-agsvk-5531-verificacion-telefono | 40-epicas/agsvk-5531-verificacion-telefono.md |
| epic-agsvk-5628-aria-accesos | 40-epicas/agsvk-5628-aria-accesos.md |
| epic-agsvk-5657-nexpass | 40-epicas/agsvk-5657-nexpass.md |
| epic-agsvk-5922-seo-northstar | 40-epicas/agsvk-5922-seo-northstar.md |

Restringido (no versionado): restricted/dominios-datos.md.
