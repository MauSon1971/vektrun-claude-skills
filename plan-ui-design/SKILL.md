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

### 1. Design tokens — **aquí no se definen**

Los tokens **no** se escriben en este documento. Viven en el `brand-kit.json` del
proyecto, que es la única fuente de verdad y de donde sale el CSS.

- ¿El proyecto ya tiene kit? Resuélvelo con la skill **`brand-kit`** y **cítalo por su ruta**.
- ¿No tiene? La skill **`brand-extract`** lo crea: de la web del cliente, o por entrevista guiada.

**Este documento no define ni un color.** Hasta 2026-07-28 sí lo hacía, con un formato
propio en texto plano, y eso creaba dos fuentes de verdad para lo mismo — que es
exactamente lo que hizo divergir a `cortex-books` de `cortex-bridge`.

Lo que sí aporta este documento es lo de abajo: componentes, pantallas, flujos y
estados. Eso es suyo y no lo cubre nadie más.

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
- [[brand-kit]] · **la fuente de verdad de los tokens** · este documento no define colores
- [[brand-extract]] · crea el kit si el proyecto o el cliente no lo tiene
- [[plan-user-stories]]
- [[critique]] · valida UX post-implementación
- [[polish]] · pase final visual
