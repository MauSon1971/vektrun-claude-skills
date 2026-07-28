---
name: metas
description: "Genera dashboard OKRs HTML con progress bars por Key Result, timeline de milestones y distinción Outcomes vs Outputs. Inspirado en /metas de THE FORGE. Trigger words: 'metas', 'OKRs', 'objectives key results', 'metas dashboard'."
---

# metas — Dashboard OKRs HTML

## Objetivo
Generar dashboard HTML single-file con OKRs (Objectives + Key Results) del proyecto/producto. Distingue Outcomes (impacto) vs Outputs (entregables) · progress tracking visual.

## Precondición
- OKRs definidos (input Mauri o extraído de Blueprint sección "Success Metrics")
- Cada Objective con 3-5 Key Results medibles
- Estado actual por KR (baseline + target + current)

## Estructura OKRs

### Objective format
```
O1: <Verbo aspiracional + qué cambia + para quién>
Timeframe: Q<N> 2026
Owner: <persona>

Key Results:
  KR1: <métrica cuantitativa>
    baseline: <valor>
    target: <valor>
    current: <valor>
    progress: <auto-calculated %>
  KR2: ...
  KR3: ...
```

Ejemplos:
- **Objective:** "Convertir Cortex Ledger en producto vendible al 3er cliente"
  - KR1: Onboarding <30min end-to-end (baseline: 90min, target: 30min, current: 45min → 60%)
  - KR2: 3 clientes MSN entities validados (0 → 3 → 1 → 33%)
  - KR3: NPS ≥ 50 en cliente piloto (- → 50 → - → 0%)

## Distinción crítica

**Outcomes (impacto real):**
- "Reducir tiempo onboarding" ✅
- "Aumentar retention 30d" ✅
- "Bajar CAC 20%" ✅

**Outputs (entregables · NO cuentan como KR):**
- "Lanzar landing page" ❌ (es milestone, no KR)
- "Publicar blog post" ❌
- "Implementar feature X" ❌

Los outputs van en **timeline milestones**, NO en KRs.

## Layout HTML

```
+---------------------------------------------------+
| Header: <Producto> · Metas <Q trimestre> · <year> |
+---------------------------------------------------+
| Summary: <N Objectives> · <M KRs> · Avg <XX>%     |
+---------------------------------------------------+
| Objective O1 · <título>                           |
|   Owner: <persona> · Timeframe: Q<N>              |
|   [==========>       ] 65%                        |
|   KR1: <título>          [====>    ] 40%          |
|   KR2: <título>          [========>] 80%          |
|   KR3: <título>          [========>] 75%          |
+---------------------------------------------------+
| Objective O2 · <título>                           |
|   ...                                             |
+---------------------------------------------------+
| Timeline milestones (outputs)                     |
|   ✅ 2026-06-15  Landing page publicada           |
|   🟡 2026-07-20  MVP live cliente piloto         |
|   ⏸️ 2026-08-30  3 clientes onboarded            |
+---------------------------------------------------+
| Footer: Última actualización · <fecha>            |
+---------------------------------------------------+
```

## Data input

```yaml
producto: <slug>
timeframe: Q3 2026
objectives:
  - id: O1
    title: <verbo aspiracional>
    owner: <persona>
    krs:
      - id: KR1
        title: <título>
        metric: <unidad>
        baseline: 0
        target: 100
        current: 65
milestones:
  - date: YYYY-MM-DD
    status: done | in-progress | scheduled
    description: <output>
```

## Output

- `_TEMP/dashboards_<slug>/metas-dashboard.html`
- Copiar a `V0_MSN/_MD/CORP/<entidad>/DASHBOARDS/metas_YYMMDD_<slug>.html`
- Bridge event `dashboard.metas_generated`

## Cálculo progress KR

```
progress = (current - baseline) / (target - baseline) × 100

- 0-30%: rojo (at risk)
- 30-70%: amarillo (on track)
- 70-100%: verde (achieving)
- 100%+: azul (exceeded)
```

## Brand kit — obligatorio

Este dashboard **no tiene paleta propia**. Los colores salen del brand kit del
proyecto o del cliente, así que el mismo dashboard sale con la identidad de quien
lo recibe sin tocar una línea de CSS.

```bash
python3 ../brand-kit/render_dashboard.py template.html datos.json \
    --kit ../brand-kit/kits/<cliente>.json -o <salida>.html
```

`render_dashboard.py` sustituye `{{TOKENS_CSS}}` por el CSS generado y el resto de
placeholders por los datos. Si queda alguno sin rellenar, falla en vez de entregar
un `{{HUECO}}` a la vista.

**Puerta antes de entregar** — 0 colores fuera del kit:

```bash
python3 ../brand-kit/build_tokens.py --check <salida>.html
```

Reglas al editar el template:

- **Nunca un hex.** Siempre `var(--color-*)`, `var(--radius-*)`, `var(--font-*)`. El `--check` los caza.
- **`--chart-*` solo dentro de un gráfico.** Nunca en cromo de UI.
- **Los colores semánticos significan estado.** Si algo es rojo, es que va mal — no es decoración. Para categorías sin polaridad está `--chart-*`; para escalas ordinales, intensidad.
- El tema claro y el oscuro salen los dos del generador, y el botón de tema los alterna.

## Anti-patrones OKRs (Doerr classics)

- **Sandbagging:** KRs demasiado fáciles (>85% típico done rate) · target ambicioso: 70% típico
- **Vanity metrics:** "impressions", "signups" sin activation · usa métricas de impacto real
- **Boiling ocean:** > 3 Objectives por Q · foco = decidir NO
- **Outputs en KRs:** "lanzar landing" en KR · va en milestones
- **KRs no medibles:** "mejorar UX" sin métrica · descarta o define métrica

## Ver también
- [[roi]] · financiero
- [[kanban]] · user stories board
- [[plan-prd]] · success metrics origen de OKRs
- [[project-forge-methodology-integration]]
