---
name: polish
description: "Pase visual final tras aplicar fixes de critique. Refina spacing, alineaciones, transitions, microinteracciones. NO cambia estructura ni copy. Inspirado en /polish de THE FORGE. Trigger words: 'polish', 'pulir esto', 'último toque visual', 'refinar diseño', 'final visual pass'."
---

# polish — Pase visual final

## Objetivo
Aplicar refinamientos visuales tras iteración funcional. **NO cambia estructura, layout mayor, ni copy.** Solo detalle superficial que hace la diferencia entre "funciona" y "premium".

## Precondición
- Ya se corrió `critique` y issues HIGH+MEDIUM resueltos
- Pantalla funcionalmente completa
- Design tokens (colores, spacing scale, tipografía) definidos

## Pipeline

### 1. Snapshot antes/después
- Screenshot pre-polish
- Aplicar cambios uno por uno
- Screenshot post-polish

### 2. Checklist polish (11 pasos)

1. **Spacing scale** — todo en múltiplos de 4 u 8 (Tailwind: p-1, p-2, p-3, ...). Detectar valores random.
2. **Alineación decimal** — números en columnas alineados a la derecha
3. **Line-height rhythm** — text-base=24px, text-lg=28px · nunca decimales
4. **Transitions** — 150-200ms para hover, 300ms para modals, ease-out por defecto
5. **Focus rings** — visibles, contraste 3:1 mínimo, offset 2px
6. **Hover states** — TODO clickable tiene feedback (opacity, color, transform)
7. **Loading skeletons** — mejor que spinners para contenido conocido
8. **Empty states** — icono + copy + CTA (no solo "sin datos")
9. **Error states** — icono rojo + causa + acción (no solo "error")
10. **Success feedback** — toast/inline confirmation al completar acción
11. **Micro-copy** — botones activos: "Guardar cambios" no "Enviar"; passiva: "Guardando…" no "..."

### 3. Verificación multi-viewport
- Mobile 375px · Tablet 768px · Desktop 1440px · Wide 1920px
- Screenshot cada uno + validar polish holds

### 4. Output

```markdown
# Polish log · YYMMDD

## Cambios aplicados
- [file:line] Spacing p-3 → p-4 (scale)
- [file:line] Hover state added on card
- ...

## Antes vs Después
[screenshot side-by-side]

## Notas para futuros polishes
- ...
```

## Antipatrones
- **NO** mover elementos de sitio en polish · eso es rework
- **NO** cambiar tokens design system en polish · eso es refactor
- **NO** hacer polish sin critique previo · optimizas lo que ya podría estar mal
- **NO** iterar > 3 rondas polish · signo de que la estructura tiene problema (volver a critique)

## Ver también
- [[project-forge-methodology-integration]] · fuente
- `critique` skill · debe correr antes
- `web-audit` skill · verifica techncical health tras polish
