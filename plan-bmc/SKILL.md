---
name: plan-bmc
description: "Subagent · Genera Business Model Canvas (9 bloques) para una idea de producto. Output: bmc.md estructurado. Invocado por /plan orquestador. Trigger words: 'BMC', 'business model canvas', 'modelo de negocio', 'plan-bmc'."
---

# plan-bmc — Business Model Canvas

## Objetivo
Producir un BMC completo en `_TEMP/plan_<slug>/bmc.md` para servir de input al PRD y al Master Blueprint.

## Input requerido
- Pitch inicial del producto (párrafo ≥3 líneas)
- Idealmente output del `/crisol` si ya se corrió

## 9 bloques BMC (orden estricto)

1. **Segmentos de clientes** — quién específicamente. Persona + tamaño estimado + doler top-3
2. **Propuesta de valor** — qué problema resuelves. Diferencia real vs alternativas actuales
3. **Canales** — cómo llega el producto al cliente (SEO, ads, partnerships, direct sales)
4. **Relaciones con clientes** — cómo mantienes la relación (self-service, dedicated, community)
5. **Fuentes de ingreso** — pricing model (suscripción, one-time, freemium, transaccional)
6. **Recursos clave** — humanos, tecnológicos, IP, data
7. **Actividades clave** — desarrollo, ops, ventas, soporte
8. **Alianzas clave** — partners, proveedores, integraciones críticas
9. **Estructura de costes** — fijos vs variables, top-3 categorías de gasto

## Output

Archivo: `_TEMP/plan_<slug>/bmc.md`

```markdown
---
tipo: bmc
proyecto: <slug>
fecha: YYYY-MM-DD
---
# BMC · <título producto>

## 1. Segmentos de clientes
<detalle>

## 2. Propuesta de valor
...
```

## Reglas Karpathy aplicadas
- Cada bloque ≤ 6 líneas · sin relleno
- Números concretos > adjetivos ("50 empresas B2B con 10-50 empleados" > "PyMEs")
- No mencionar tecnología ("usamos GPT-4") · aquí es negocio

## Antipatrones
- No copiar BMC genérico sin ajustar al caso
- No omitir un bloque por "no aplica" · marcar explícitamente
- No mezclar BMC con feature list (eso va en PRD)

## Ver también
- [[plan-prd]] · consume el BMC
- [[plan-master-blueprint]] · agrega todos los subagents
- [[project-forge-methodology-integration]]
