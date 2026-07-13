---
name: plan-ui-design
description: "Subagent · Diseño UI a partir de user stories + UX research. Wireframes ASCII/tokens design · componentes reutilizables · flow diagrams. Alineado con critique 10 dims. Trigger words: 'UI design', 'wireframes', 'design system', 'plan-ui-design'."
---

# plan-ui-design — UI Design

## Objetivo
Producir spec de UI implementable: pantallas principales + componentes + design tokens. Output: `_TEMP/plan_<slug>/ui-design.md`.

## Input requerido
- `user-stories.md` (historias Must + Should)
- `ux-research.md` (device primary, insights)
- `tech-specs.md` (stack frontend elegido)

## Estructura

### 1. Design tokens

```
Colors:
  primary: <hex> (uso principal)
  secondary: <hex>
  accent: <hex>
  bg: <hex> (fondo default)
  fg: <hex> (texto principal)
  muted: <hex>
  success: <hex>
  warning: <hex>
  error: <hex>

Spacing scale (Tailwind): 1(4px) 2(8px) 3(12px) 4(16px) 6(24px) 8(32px)
Radius: sm(4px) md(8px) lg(12px) full(9999px)
Font: <family> · scale text-xs 12/16 · text-sm 14/20 · text-base 16/24 · text-lg 18/28 · text-xl 20/28
```

### 2. Componentes atómicos (design system)

Por componente:
- Nombre + estados (default/hover/active/disabled/loading)
- Props principales
- Ejemplo ASCII/pseudocode

Ejemplos: Button, Input, Card, Modal, Toast, Skeleton, EmptyState, ErrorState.

### 3. Pantallas principales (wireframes)

Por pantalla:
- Nombre + URL
- Wireframe ASCII (blocks + labels)
- User story principal cubierta
- Estados edge (empty · error · loading · offline)

Wireframe ASCII ejemplo:
```
+-----------------------------------------+
| logo               [user avatar] [menu] |
+-----------------------------------------+
| SIDE   | MAIN                           |
| NAV    |  [Título grande]               |
|        |  [subtitulo]                   |
|        |                                |
|        |  [ tabla principal ]           |
|        |                                |
+-----------------------------------------+
```

### 4. Flow diagrams (Mermaid)
Journeys clave del PRD como flows visuales.

### 5. Responsive breakpoints
- Mobile 375px · tablet 768px · desktop 1440px
- Cambios por breakpoint (nav → hamburger, sidebar → drawer, etc)

### 6. Accessibility baseline
- WCAG AA mínimo (contraste 4.5:1)
- Focus visible (ring offset 2px)
- Todas las acciones vía keyboard
- ARIA labels en no-text-buttons
- Skip-link a main content

## Output

`_TEMP/plan_<slug>/ui-design.md` con las 6 secciones.

## Reglas
- **≤ 8 componentes atómicos** en MVP · resiste tentación de sobre-diseñar
- **≤ 10 pantallas** en MVP · consolida antes que fragmentar
- **Consistencia > preferencia** · si Tailwind default sirve, no reinventar
- Alineado con `critique` 10 dimensiones (revisar después)

## Antipatrones
- No pixel-perfect en spec text · deja detalle final al implementador
- No Figma links si no existen · si hay, referéncialos
- No componer designs de Dribbble sin adaptar al brand Vektrun

## Ver también
- [[plan-user-stories]]
- [[critique]] · valida UX post-implementación
- [[polish]] · pase final visual
