---
name: landing
description: "Vocabulario de secciones de una landing de alta conversión: hero, problema, solución, prueba social, precios, FAQ, CTA. Lo consume la fase F de /frame — esta skill NO genera, aporta la estructura. Trigger words: 'secciones landing', 'estructura landing', 'qué lleva una landing', 'anatomía landing'."
---

# landing — Landing page alta conversión

## Objetivo

**Esta skill no genera nada.** Aporta el vocabulario de secciones que consume la
**fase F de `frame`**, que es donde se planifica, y `frame` es quien construye.

Antes era una skill generadora en paralelo a `frame`, y eso dejaba dos caminos para
lo mismo: uno con puertas de calidad y otro sin ellas.

## Precondición
- `frame` (el método) y `brand-kit` (los tokens) — esta skill no define colores
- Producto definido (mínimo pitch + propuesta valor)
- Ideal: outputs del `/plan` (BMC + PRD)
- Dominio + SSL preparados

## Estructura obligatoria (7 secciones)

### 1. Hero (above the fold)
- Título problema-solución en 8-12 palabras
- Subtitulo 1 frase · valor diferencial
- CTA primario (botón grande, high contrast)
- Visual hero (screenshot / video / illustration)
- Trust indicator (números clientes / logos si existen)

### 2. Problema (empathy)
3-4 pain points del target user · lenguaje del usuario, no jargon

### 3. Solución (features)
3-5 features principales · cada uno con:
- Icono
- Headline
- 2-3 líneas descripción
- Screenshot si aplica

### 4. Social proof
- Testimonials (3-5 con foto + nombre + rol)
- Logos clientes
- Métricas (usuarios, transacciones, etc)
- Reviews estrellas (G2/Capterra si existen)

### 5. Pricing
- 3 tiers max (Free/Pro/Enterprise)
- Highlight el recomendado
- Anual vs mensual toggle
- Features comparison

### 6. FAQ
5-8 preguntas · las de sales, no las técnicas

### 7. CTA final
- Repetir CTA hero
- Add "no credit card required" si aplica

## Optimización

### Performance
- Imágenes optimizadas (WebP, lazy load, srcset)
- Fonts self-hosted o preload
- CSS crítico inline
- FCP < 1s target (Lighthouse ≥90)

### SEO
- Meta title/description
- Schema.org (Product / SoftwareApplication)
- OG tags para Twitter/LinkedIn preview
- Sitemap.xml

### Analytics
- Plausible o similar (privacy-first · no GA)
- Event tracking en CTAs (sin PII)

## Antipatrones
- No Lorem ipsum en deploy · copia real siempre
- No stock photos genéricas · foto real de tu equipo/producto
- No animations pesadas above the fold (LCP hit)
- No formulario largo en hero · solo email + CTA

## Ver también
- [[frame]] · **quien construye** · esta skill solo le da la estructura en la fase F
- [[brand-kit]] · los tokens · aquí no se define ni un color
- [[web-audit]] · valida perf/a11y/SEO (puerta 5 de frame)
- [[critique]] · UX 10 dims
- [[polish]] · visual final
- [[plan-master-blueprint]] · fuente de mensajes
