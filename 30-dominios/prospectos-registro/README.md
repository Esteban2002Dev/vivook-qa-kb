---
id: dom-prospectos-registro
title: Prospectos y registro (formularios del sitio y verificación por WhatsApp)
category: domain
domain: prospectos-registro
projects: [marketing-seo, web-angular, crm]
tags: [prospectos, leads, otp, whatsapp, recaptcha, registro, demo]
sources:
  - type: memory
    reference: mem-qa-review/otp-whatsapp-verificacion-qa.md
    note: verificación del teléfono por WhatsApp, épica 5531 (02/12/2026)
documented_at: 2026-12-02
verified_at: null
confidence: historical
status: current
sensitivity: internal
related: [epic-agsvk-5531-verificacion-telefono]
---

# Prospectos y registro

Formularios por los que un prospecto pide demo o prueba y se crea su cuenta; alimentan oportunidades en el CRM (crm3, producción). Atribución y analítica: [épica 5154](../../40-epicas/agsvk-5154-marketing-northstar.md). Verificación de teléfono: [épica 5531](../../40-epicas/agsvk-5531-verificacion-telefono.md). Todo `historical`.

## Formularios

- Agendar demo (ventana en todas las páginas de vivook.com y tarjeta de `/demo`).
- Prueba gratis de `/demo`.
- Registro en webapp `/2025/sessions/signup` (al que manda "Comenzar gratis" del home).
- `/landing` y landings de Ads redirigen o mandan a `/demo` (`/landing` se da de baja).

## Verificación del teléfono por WhatsApp (OTP)

- Encendida en **producción desde el 25/11/2026** (`VERIFICACION_TELEFONO_MODO='api'` en `vivook-web` script.js; webapp Angular `verificacionTelefonoModo:"api"`). Ya no hay copia de QA: todo QA crea leads/cuentas reales → registrarlos en la lista de datos QA a excluir de la épica 5154.
- **Límite de 10 envíos por hora por IP, contando también los rechazados** (429/403); emulador y PC comparten IP. 5 intentos fallidos bloquean el número 30 minutos.
- Un teléfono que ya existe responde `isNewPerson:false` → no crea lead ni conversión de prueba.
- reCAPTCHA rechaza contextos de navegador automatizado nuevos (403 "No pudimos confirmar que eres una persona"); para celular se usa Chrome real del emulador.
- En crm3 › Leads › Oportunidades se ven las oportunidades; la columna Ejecutivo sale vacía para todas (observación).

Estado: OTP-5 (5612) ✅ 02/12/2026; también OTP-2 (5609), OTP-4 (5611) y 5802 en la épica.

## Riesgos

- Cada prueba crea datos reales en producción y envía WhatsApp reales: solo con números del equipo QA ([seguridad y restricciones](../../00-reglas-qa/seguridad-y-restricciones.md)).
- Los números de prueba autorizados se manejan fuera del repositorio ‹dato restringido: ver restricted/dominios-datos.md›.
