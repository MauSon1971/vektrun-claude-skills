---
name: karpathy-principles
description: "Instala los 4 Principios Karpathy en el AGENTS.md/CLAUDE.md de un proyecto. Piensa antes de codear · Simplicidad primero · Cambios quirúrgicos · Objetivos claros. Instalable standalone en repos externos. Trigger words: 'karpathy', 'karpathy-principles', 'principios karpathy', 'karpathy skill'."
---

# karpathy-principles — Los 4 Principios Karpathy

## Los 4 Principios

### 1. Piensa antes de codear
- Surface assumptions explícitamente
- Presenta tradeoffs antes de decidir
- Pide clarificaciones ANTES de escribir código
- Si el spec es ambiguo, para y pregunta

### 2. Simplicidad primero
- Código mínimo para resolver el problema de HOY
- Sin abstracciones prematuras
- Sin generalizar para casos hipotéticos
- YAGNI (You Aren't Gonna Need It) por defecto

### 3. Cambios quirúrgicos
- Toca SOLO lo necesario para la tarea
- Sin refactoring drive-by
- Sin optimizaciones "de camino"
- Si detectas mejora, anota en `_TODO.md` para pass dedicado

### 4. Ejecución orientada a objetivos
- Define criterios de éxito ANTES de empezar
- Sabe cuándo terminaste (no gold-plating)
- Verifica objetivos cumplidos antes de marcar done
- No confundir "compila" con "funciona"

## Uso

### En un proyecto NUEVO
1. Crear `AGENTS.md` en root del repo
2. Incluir bloque "Reglas Karpathy" citando este skill
3. Los agentes que editen el repo respetan estos principios

### En un proyecto EXISTENTE
1. Editar `AGENTS.md` o `CLAUDE.md` existente
2. Añadir sección con los 4 principios
3. Referencia futura: `[[karpathy-principles]]`

## Template para AGENTS.md

```markdown
## Reglas Karpathy (obligatorias)

1. **Piensa antes de codear** — surface assumptions + tradeoffs + clarificaciones
2. **Simplicidad primero** — código mínimo para HOY, sin abstracciones prematuras
3. **Cambios quirúrgicos** — solo lo necesario, sin refactor drive-by
4. **Ejecución orientada a objetivos** — criterios de éxito claros ANTES de empezar

Ver detalle: [[karpathy-principles]]
```

## Ejemplos aplicados

### Ejemplo 1 · Fix bug simple
❌ Antipatrón: "aprovecho para refactorizar el módulo entero"
✅ Karpathy: fix el bug puntual, commit atómico, TODO para refactor

### Ejemplo 2 · Feature nueva
❌ Antipatrón: "creo abstracción para soportar 5 casos hipotéticos"
✅ Karpathy: implementa 1 caso concreto, generaliza cuando aparezca el 2do

### Ejemplo 3 · Ambigüedad
❌ Antipatrón: "asumo lo más razonable y sigo"
✅ Karpathy: para, presenta 2-3 interpretaciones, pide decisión

## Fuente

Andrej Karpathy · "Software 2.0" mindset aplicado a AI-assisted development.
Adaptado por Benjamin Cordero en THE FORGE · integrado al harness Vektrun 2026-07-13.

## Instalación en repo externo

```bash
# En root del repo
mkdir -p AGENTS.md  # o edit existente
# Copiar Template para AGENTS.md arriba
git add AGENTS.md
git commit -m 'docs: install Karpathy principles as team standard'
```

## Ver también
- [[init-project]] · genera AGENTS.md con estos principios
- [[plan-tech-specs]] · aplica principios al design
- [[despachar]] · verifica cumplimiento pre-ship
- [[project-forge-methodology-integration]]
