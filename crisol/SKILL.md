---
name: crisol
description: "Validación estratégica de una idea/proyecto antes de invertir tiempo/dinero. 7 análisis independientes + puntaje 1-10 + recomendación Ir/Ir-con-pivote/No-Ir. Genera reporte en _MD/CORP/DECISIONS/crisol_YYMMDD_slug.md + propone decisión al Bridge. Inspirado en /crisol de THE FORGE (Benjamin Cordero). Trigger words: 'crisol', 'valida esta idea', 'analizar idea', 'validación estratégica', 'debería hacer esto?', 'meterme en este proyecto?', 'stress test'."
---

# crisol — Validación estratégica de una idea

## Objetivo
Someter una idea/proyecto a 7 análisis independientes antes de comprometer recursos. Output: puntaje 1-10 + recomendación **Ir / Ir-con-pivote / No-Ir** + reporte estructurado + decisión al Bridge para voto Mauri.

## Precondición
- Mauri ha descrito la idea/proyecto en ≥1 párrafo (aunque sea informal)
- Ideal: existe brief/pitch inicial en `_TEMP/` o descripción en el prompt
- Bridge accesible para propose_decision

## Pipeline (7 análisis · orden estricto)

### 1. Análisis de PROBLEMA
Preguntas:
- ¿Qué problema real resuelve? (no "sería cool si...")
- ¿A quién le duele hoy? Personas específicas, no "todos"
- ¿Cuánto le duele? (dinero perdido, horas perdidas, riesgo material)
- ¿Cómo lo resuelven hoy sin nuestro producto?
- ¿Es un problema top-3 para ese usuario o top-30?

Rating 1-10 · 10 = urgente + doloroso + top-3.

### 2. Análisis de MERCADO
- TAM/SAM/SOM estimado (con fuentes o "estimación fermi")
- ¿Es un nicho profundo con dinero o un mercado ancho difícil de segmentar?
- Competencia directa: 3-5 nombres + precios + posicionamiento
- Diferenciación real (no "más rápido/mejor" sin métrica)
- Timing: ¿por qué ahora? ¿por qué no hace 5 años y por qué no dentro de 5?

Rating 1-10.

### 3. Análisis TÉCNICO
- Stack propuesto (o inferido) · complejidad realista
- Dependencias críticas (APIs, hardware, terceros)
- Ghost dependencies: ¿algo depende de que un LLM cambie de política/precio/modelo?
- Deuda técnica estimada al año 1
- Riesgo de vendor lock-in (P0 Vektrun: no-vendor-lockin)

Rating 1-10.

### 4. Análisis LEGAL / REGULATORIO
- Regulación aplicable (GDPR, LOPD, IVA, MICA, PCI, HIPAA según sector)
- Contratos requeridos (contratistas, condiciones, EULA, privacidad)
- Propiedad intelectual del contenido/datos usados
- Jurisdicción: fiscal + operativa + contratos
- Necesidad LEGALITUS handoff (agente despacho virtual · [[project_legalitus]])

Rating 1-10 (10 = zero risk regulatorio).

### 5. Análisis FINANCIERO
- Coste desarrollo (horas × valor hora) inicial y recurrente
- Coste operativo mensual (VPS, LLM tokens, terceros)
- Punto de equilibrio: ¿cuántos clientes × ARPU para cubrir opex?
- Payback estimado
- Alignment con [[feedback-cost-vs-revenue-urgency]]: sin clientes = urgency máxima medium
- Alignment con [[feedback-no-vendor-lockin-p0]]: pay-per-token solo si cliente lo paga

Rating 1-10 (10 = payback <6 meses + margen alto).

### 6. Análisis de EJECUCIÓN
- ¿Quién construye? (Mauri + NEURUS + subagents)
- ¿Distraes recursos de proyectos críticos? (ej: fiscal 303 20-jul es P0)
- ¿MVP tangible en ≤30 días? (si no, riesgo alto)
- Handoffs necesarios (WALLY comercial? FISCUS revisor?)
- Métricas de éxito claras y medibles

Rating 1-10 (10 = ruta clara + no interfiere críticos).

### 7. Análisis de PRE-MORTEM
Imagina que fracasa en 6 meses. Escribe las 3 razones más probables:
1. …
2. …
3. …

Para cada una: ¿es evitable con planning ahora o intrínseca?

Rating 1-10 (10 = todas evitables + plan concreto de mitigación).

## Score final y recomendación

```
Score = promedio simple de los 7 ratings (o ponderado si Mauri especifica pesos)
```

Threshold:
- **≥ 8:** IR · arrancar sprint discovery ya · propose_decision Bridge para F-1 spec
- **6-7.9:** IR-CON-PIVOTE · reformular problema/mercado antes de arrancar
- **< 6:** NO-IR · documentar en `_MD/CORP/DECISIONS/no_go/` para futura referencia

## Output

### Reporte `.md` en brain
Ruta: `_MD/CORP/DECISIONS/crisol_YYMMDD_<slug-idea>.md`

Estructura:
```markdown
---
tipo: crisol
fecha: YYYY-MM-DD
proyecto: <slug>
autor: NEURUS
score: <n.n>/10
recomendacion: IR | IR-CON-PIVOTE | NO-IR
---
# CRISOL · <título idea>

## Contexto
<párrafo pitch original Mauri>

## Los 7 análisis

### 1. Problema — <score>/10
<3-5 líneas + verdict>

### 2. Mercado — <score>/10
...

### 3-7 …

## Score final: <n.n>/10 · <recomendación>

## Próximos pasos concretos
1. …
2. …

## Riesgos top-3
- …
- …
- …

Ver [[project-forge-methodology-integration]] · [[project-vektrun-cortex]]
```

### Bridge decision
```python
bw.propose_decision(
    slug=f"crisol-{slug_idea}",
    topic=f"CRISOL · {título} · score {n.n}/10 · {recomendación}",
    context=<pitch original + top 3 risks>,
    options=[
        {"key": "ir", "label": "Arrancar sprint discovery ya"},
        {"key": "pivotar", "label": "Ir-con-pivote (reformular X/Y antes)"},
        {"key": "no-ir", "label": "No arrancar · archivar para futura"},
    ],
    recommendation=<según score>,
    project_slug=<slug o None>,
)
```

### Resumen chat ≤10 líneas
- Score total
- Top rating + top preocupación
- Recomendación literal
- Ruta reporte
- Slug decisión Bridge para voto

## Antipatrones
- **NO** hacer los 7 análisis en 30 segundos superficialmente · cada uno merece 3-5 min investigación mínima
- **NO** invertir recursos si score < 6 sin voto explícito Mauri
- **NO** proponer implementación en `/build` inmediato tras crisol · dejar 24-48h decantar
- **NO** hacer crisol para tareas técnicas < 8h · reservar para proyectos ≥ sprint completo

## Ver también
- [[project-forge-methodology-integration]] · fuente
- [[feedback-cost-vs-revenue-urgency]] · framework decisión coste vs revenue
- [[feedback-no-vendor-lockin-p0]] · aplicable al análisis técnico
- [[feedback-neurus-caracter-critico]] · NEURUS crítico-constructivo (aplicar al crisol)
