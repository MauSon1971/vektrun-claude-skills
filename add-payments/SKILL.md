---
name: add-payments
description: "Añade pagos a un proyecto: Stripe (default global) o Polar.sh (open source, EU friendly). Webhooks + suscripciones + one-time + refunds. Sin secrets en NEXT_PUBLIC_*. Trigger words: 'add-payments', 'stripe', 'polar', 'añadir pagos', 'payments'."
---

# add-payments — Pagos Stripe/Polar

## Objetivo
Instalar pagos end-to-end con separación estricta client (public key) / server (secret key).

## Precondición
- Auth ya instalado (skill `add-login`)
- Decidido: Stripe (default) o Polar.sh
- `pre_npm_install_guard.py` activo

## Pipeline

### 1. Deps
- Stripe: `stripe` (server) + `@stripe/stripe-js` (client)
- Polar: `@polar-sh/sdk`

### 2. Env vars
```bash
STRIPE_SECRET_KEY=sk_live_...      # server only
NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=pk_live_...  # client OK
STRIPE_WEBHOOK_SECRET=whsec_...    # server only
```

**Regla Karpathy:** Stripe secret NUNCA en `NEXT_PUBLIC_*`. `pre_bash_secret_guard.py` bloquea acceso al `.env` en chat.

### 3. Server endpoints
- `POST /api/payments/checkout` → crear session Stripe
- `POST /api/payments/webhook` → validar firma + update DB
- `GET /api/payments/subscription` → estado usuario actual
- `POST /api/payments/portal` → billing portal (Stripe Customer Portal)

### 4. DB schema
- `subscriptions`: user_id, stripe_customer_id, stripe_subscription_id, status, current_period_end
- `payments`: id, user_id, amount, currency, status, stripe_payment_intent_id

### 5. UI
- `/pricing` con planes
- `/billing` con estado + botón "Manage"
- Success/cancel URLs configuradas

### 6. Webhooks
- Verificar `stripe.webhooks.constructEvent()` con signing secret
- Idempotencia: registrar `event.id` procesados
- Retry logic si DB update falla

### 7. Tests
- Stripe test mode primero
- Webhooks con Stripe CLI `stripe listen`
- Refunds path

## Antipatrones
- No skip webhook signature check
- No procesar mismo `event.id` 2x
- No pricing en frontend hardcoded · viene de Stripe API

## Ver también
- [[add-login]] · dependencia previa
- [[roi]] · usa datos payments para MRR
- [[plan-security-audit]]
