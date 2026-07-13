---
name: critique
description: "Audita UX/UI de una página/componente en 10 dimensiones. Output: lista priorizada de issues + recomendaciones concretas. Delega a subagent LLM con vision. Inspirado en /critique de THE FORGE. Trigger words: 'critique', 'audita este UI', 'critica esta pantalla', 'revisa el diseño', 'UX review'."
---

# critique — Auditoría UX/UI 10 dimensiones

## Objetivo
Revisar una página web/componente/screenshot y detectar issues UX/UI concretos priorizados. NO polish visual (eso es `/polish`). NO checks tecnicos (eso es `/web-audit`).

## Input
- URL de una página (ideal live)
- Screenshot .png/.jpg
- Path a componente Svelte/React/HTML

## Pipeline

### 1. Recolectar evidencia
- Si URL: Playwright screenshot full-page + viewport (`1440×900`)
- Si path: leer código + screenshot si hay dev server activo
- Si screenshot dado: usar directamente

### 2. Análisis en 10 dimensiones (subagent Vision)
Delegar a agente con imagen + prompt estructurado. Retornar issues por dimensión:

1. **Jerarquía visual** — ¿el elemento primario es realmente el más prominente? Peso tipográfico, contraste, tamaño relativo.
2. **Densidad de información** — ¿hay señal o solo ruido? Ratio contenido útil vs cromo. Whitespace justificado.
3. **Contraste WCAG** — texto/fondo AA (4.5:1) y AAA (7:1) cuando aplique
4. **Consistencia** — botones, iconos, espaciados con el resto del sistema · detecta 3+ variantes del mismo elemento
5. **Affordances** — ¿los clickables se ven clickables? cursors, hover states, focus visible
6. **Feedback** — estados loading, error, éxito, vacío bien manejados
7. **Copy/microcopy** — CTAs específicos (no "click here"), errors accionables, tone consistente
8. **Fitts's law** — targets < 44px son mala UX en mobile. Elementos frecuentes accesibles
9. **Cognitive load** — ¿el usuario tiene que memorizar entre pantallas? Progreso visible en flows multi-step
10. **Empty/edge states** — first-time user, no results, offline, timeout · manejo explícito

### 3. Priorización issues
Cada issue: `{severity: high|medium|low, dimension, description, suggestion, location}`

Severity:
- **HIGH:** bloquea usabilidad o accesibilidad (contraste falla, CTA invisible, focus roto)
- **MEDIUM:** friction significativa (inconsistencia, copy confuso)
- **LOW:** polish (spacing 2px, alineación decimal)

### 4. Output

Archivo `_TEMP/critique_YYMMDD_<slug>.md`:
```markdown
---
tipo: critique
fecha: YYYY-MM-DD
target: <URL o path>
---
# Critique · <título pantalla>

## Screenshot
![](path)

## Score global: <n>/10

## Issues HIGH (bloquean UX)
- [Dimension] Descripción · sugerencia
- ...

## Issues MEDIUM
- ...

## Issues LOW (polish)
- ...

## Top 3 acciones recomendadas
1. ...
```

Resumen chat: ≤5 líneas · issues HIGH count + top acción.

## Antipatrones
- **NO** dar opiniones subjetivas ("me parece feo") · dar evidencia concreta con dimensión
- **NO** recomendar rewrite completo salvo score <3 · propone iteración
- **NO** sustituir tests de usuarios reales · esto es first-pass automated

## Ver también
- [[project-forge-methodology-integration]] · fuente
- `polish` skill · para el pase visual final tras aplicar fixes critique
