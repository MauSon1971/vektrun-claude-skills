---
name: lanzamiento
description: "Go-to-Market completo: pre-launch (waitlist, teasers), launch day (Product Hunt/HN, email blast, social), post-launch (retention, referrals, feedback loop). Estrategia adaptada al segmento. Trigger words: 'lanzamiento', 'launch', 'go to market', 'GTM', 'ir a mercado'."
---

# lanzamiento — Go-to-Market completo

## Objetivo
Estrategia y ejecución de lanzamiento cubriendo 3 fases: pre / launch day / post-launch. Output: `_TEMP/lanzamiento_<slug>/gtm-plan.md`.

## Precondición
- Producto en producción (post `graduate`)
- Landing page live (skill `landing`)
- Métricas de baseline capturables

## 3 fases

### FASE 1 · Pre-launch (4-8 semanas antes)

**Objetivos:**
- Construir waitlist (target 100-1000 según segmento)
- Validar mensaje con early adopters
- Preparar assets para launch day

**Actividades:**
- Landing con formulario waitlist + email confirmation
- Content marketing: 3-5 posts educativos alrededor del problema
- Outreach personalizado a 20-50 potential users
- Beta cerrado con 10-20 usuarios
- Refinar copy basado en feedback beta
- Preparar assets:
  - Product Hunt: gallery + tagline + first comment
  - Twitter thread + LinkedIn post
  - Email a waitlist
  - Screenshots + demo video (30-60s)

### FASE 2 · Launch day

**Canales prioritarios (elegir 2-3):**

**Product Hunt** (B2C SaaS, dev tools)
- Ship a 12:00 AM Pacific
- Hunter con audience (no yourself si tienes 0 followers)
- First comment substancial (por qué construiste esto)
- Reply a TODOS los comments primeras 8h

**Hacker News** (dev tools, technical B2B)
- "Show HN: <nombre> - <one-liner>"
- Post a 8-11am Pacific weekday
- Preparar para 100+ questions técnicas

**Twitter/X thread** (broad awareness)
- Hook fuerte primera línea
- 5-10 tweets con screenshots/GIFs
- CTA claro al final

**LinkedIn** (B2B enterprise)
- Post personal (no company page)
- Foto/screenshots
- Etiquetar 3-5 relevant

**Email blast a waitlist** (siempre)
- Sender: fundador nombre real
- Subject line testeado A/B con 2 versiones
- Ofrecer código descuento first 100

**No priorizar:**
- Facebook groups (spam friendly)
- Reddit (a menos que sea r/específico donde eres regular)

### FASE 3 · Post-launch (semanas 1-8)

**Semana 1:**
- Responder TODO feedback rápido (< 4h)
- Fix bugs críticos same-day
- Recopilar testimonials de first users
- Metric: activation rate, day-1 retention

**Semana 2-4:**
- Content dedicado a segmentos que reaccionaron
- Case study con top user
- Referral program básico
- Metric: day-7/day-30 retention

**Semana 5-8:**
- Iteración basada en feedback (feature más pedida)
- Partnerships con complementary tools
- SEO content (long-tail keywords descubiertos)
- Metric: MRR growth, CAC:LTV

## Estructura output

`_TEMP/lanzamiento_<slug>/gtm-plan.md`:

```markdown
# GTM Plan · <producto>

## Segmento target primario
## Canales elegidos + rationale
## Timeline (Gantt)
## Asset checklist
## Metrics para trackear
## Playbook launch day (hora por hora)
## Follow-up cadence
## Riesgos y mitigaciones
```

## Regla de oro

**Elegir ≤ 3 canales y hacerlos EXCELLENT** en vez de 10 canales mediocres.

## Antipatrones
- Launch sin waitlist · nadie escucha
- Ship a 5pm friday · nadie ve
- No prepararse para feedback negativo · defensiveness kills momentum
- Overpromise en launch → underdeliver semana 2

## Ver también
- [[landing]] · fuente de waitlist
- [[roi]] · trackear MRR/CAC post-launch
- [[metas]] · OKRs Q post-launch
- [[project-forge-methodology-integration]]
