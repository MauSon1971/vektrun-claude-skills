---
name: plan-user-stories
description: "Subagent · Genera user stories accionables desde PRD + UX research. Formato Como/Quiero/Para + criterios de aceptación. Priorizadas MoSCoW. Trigger words: 'user stories', 'plan-user-stories', 'historias usuario'."
---

# plan-user-stories — User Stories

## Objetivo
Transformar features PRD en historias implementables con criterios claros. Output: `_TEMP/plan_<slug>/user-stories.md`.

## Input requerido
- `prd.md` (features MoSCoW)
- `ux-research.md` (JTBD + insights)

## Formato por historia

```
US-<NNN> · <título>
Como <persona>
Quiero <acción/capacidad>
Para <outcome/valor>

Prioridad: Must | Should | Could | Won't
Effort: XS(1h) | S(4h) | M(1d) | L(3d) | XL(1w+)
JTBD relacionado: [[JTBD-X]]

Criterios de aceptación:
- [ ] <criterio 1 verificable>
- [ ] <criterio 2>
- [ ] <criterio N>

Notas técnicas: <si aplica>
```

## Estructura output

### Section 1 · MVP (Must)
Todas las US Must, orden por dependencia

### Section 2 · V1.1+ (Should)
Post-MVP

### Section 3 · Nice-to-have (Could)
Backlog

### Section 4 · No haremos (Won't)
Explícito · protege scope

## Reglas
- **Cada historia = 1 outcome** · si tiene "y" en el título, split
- **Criterios verificables** (medibles, no subjetivos)
- **Effort estimado** obligatorio (para forecasting)
- **Personas del PRD** · no inventar nuevas aquí

## Ejemplo bien formado

```
US-007 · Login con Google OAuth
Como usuario nuevo
Quiero registrarme con Google
Para no memorizar otra password

Prioridad: Must
Effort: S(4h)
JTBD relacionado: [[JTBD-2 · Onboarding sin fricción]]

Criterios:
- [ ] Botón "Continue with Google" visible en /login
- [ ] Callback URL /auth/google/callback validado en Keycloak
- [ ] Usuario nuevo tiene fila users con provider=google
- [ ] Usuario existente vinculado por email hace login sin duplicar
- [ ] Error si Google API 5xx → mensaje amigable + fallback email/password
```

## Antipatrones
- No historias sin criterios ("mejorar UX" ≠ historia)
- No historias que son épicas (>1d effort · split en sub-historias)
- No omitir prioridad · fuerza decisión Mauri

## Ver también
- [[plan-prd]]
- [[plan-ui-design]] · consume estas historias
- [[plan-master-blueprint]]
