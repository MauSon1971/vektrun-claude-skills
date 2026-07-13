---
name: add-emails
description: "Añade sistema emails transaccionales: Resend (default) + React Email (templates JSX). Alternativas: SendGrid, Postmark. Templates: welcome, reset-password, receipt, notification. Trigger words: 'add-emails', 'resend', 'emails transaccionales', 'react-email'."
---

# add-emails — Emails transaccionales

## Objetivo
Sistema emails con templates React Email + envío via Resend (o alternativa) + tracking.

## Precondición
- Dominio configurado con DNS access (para SPF/DKIM/DMARC)
- Auth instalado si templates dependen de user data

## Pipeline

### 1. Deps
- `resend` + `@react-email/components` + `@react-email/render`

### 2. DNS setup (documentar comandos)
- SPF: `v=spf1 include:_spf.resend.com ~all`
- DKIM: registros CNAME de Resend dashboard
- DMARC: `v=DMARC1; p=quarantine; rua=mailto:reports@dominio.com`

### 3. Templates React Email
- `emails/welcome.tsx`
- `emails/reset-password.tsx`
- `emails/receipt.tsx` (Stripe integration)
- `emails/notification.tsx` (generic)

### 4. Server endpoint
- `POST /api/emails/send` interno
- Rate limit 100/hour/user

### 5. Preview local
- `email-dev` server para preview templates en navegador

### 6. Métricas
- Track `sent`, `delivered`, `bounced`, `complained` en DB
- Webhooks Resend para status updates

### 7. Testing
- Smoke test: enviar a Mauri email test
- Verify SPF/DKIM en mail-tester.com (score >8/10)

## Antipatrones
- No emails desde cliente (siempre server)
- No HTML custom sin React Email · consistencia dolorosa
- No batch emails de marketing por este canal · usar herramienta dedicada
- No forget unsubscribe link (compliance)

## Ver también
- [[add-login]] · welcome email post-registro
- [[add-payments]] · receipt email
- [[plan-security-audit]]
