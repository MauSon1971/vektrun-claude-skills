---
name: web-audit
description: "Auditoría técnica completa de una URL: Lighthouse (perf/a11y/best-practices/SEO), CSP, headers seguridad, SEO on-page, HTTPS/cert. Output priorizado con issues fixables. Inspirado en /web-audit de THE FORGE (150+ checks). Trigger words: 'web-audit', 'audita esta URL', 'chequeo técnico web', 'Lighthouse pass', 'security headers check'."
---

# web-audit — Auditoría técnica 150+ checks

## Objetivo
Correr una batería técnica sobre una URL viva y reportar issues fixables categorizados. Complemento técnico a `critique` (UX) y `polish` (visual).

## Precondición
- URL live accesible (Playwright + curl)
- Ideal: Lighthouse CLI disponible (`npm i -g @lhci/cli`)
- Certbot info accesible si es dominio propio

## Pipeline (5 áreas)

### 1. Performance (Lighthouse Perf)
Métricas Core Web Vitals:
- **LCP** (Largest Contentful Paint) < 2.5s
- **FID/INP** (Interaction) < 200ms
- **CLS** (Cumulative Layout Shift) < 0.1
- **TTFB** < 800ms
- **FCP** (First Contentful Paint) < 1.8s

Comando: `lhci autorun --collect.url=<URL>` o `lighthouse <URL> --output=json`

Issues típicos: imágenes sin `width`/`height`, JS render-blocking, fonts sin `font-display: swap`, no lazy-load below-fold.

### 2. Accesibilidad (Lighthouse a11y)
- Contraste WCAG AA
- `alt` en `img`
- `label` en `input`
- Landmarks (`main`, `nav`, `header`)
- `lang` en `html`
- Keyboard navigation (focus order)
- ARIA correcto (no ARIA custom cuando existe elemento HTML nativo)

### 3. SEO on-page
- `<title>` presente + ≤60 chars
- `<meta name="description">` 120-160 chars
- H1 único
- Open Graph (og:title, og:description, og:image)
- Twitter Cards
- `<link rel="canonical">` si aplica
- `robots.txt` accesible
- Sitemap.xml referenciado
- Hreflang si multi-idioma

### 4. Seguridad HTTP
Headers requeridos:
- `Strict-Transport-Security: max-age=31536000; includeSubDomains; preload`
- `Content-Security-Policy` (report-only si no listo)
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY` (o `SAMEORIGIN`)
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy: interest-cohort=()`

Cert TLS:
- Válido (no expirado, no self-signed)
- SNI OK
- TLS 1.2+ (nunca 1.0/1.1)
- Cipher suites modernas

### 5. Best practices
- HTTP → HTTPS redirect
- HSTS preload
- No mixed content
- `console.log` en producción (crítico si detecta credenciales)
- Deprecated APIs
- CSP inline scripts sin `nonce`/`hash`

## Output

Archivo `_TEMP/webaudit_YYMMDD_<slug>.md`:
```markdown
---
tipo: web-audit
fecha: YYYY-MM-DD
url: <URL>
lighthouse_scores: {perf: n, a11y: n, best: n, seo: n}
---
# Web Audit · <URL>

## Scores Lighthouse
- Performance: <n>/100
- Accesibilidad: <n>/100
- Best Practices: <n>/100
- SEO: <n>/100

## Issues CRITICAL (fix ya)
- ...

## Issues HIGH
- ...

## Issues MEDIUM
- ...

## Issues LOW (nice-to-have)
- ...

## Headers observados
```
<curl -sI output relevant lines>
```

## Cert TLS
- valid_from: ...
- valid_until: ...
- issuer: Let's Encrypt / ...

## Top 5 fixes recomendados (impacto/esfuerzo)
1. ...
```

## Antipatrones
- **NO** correr web-audit contra dev servers `localhost` · fallará TLS/SEO checks
- **NO** ignorar warnings SEO en apps internas (Bridge, Frame): son legítimos si el crawler es solo interno
- **NO** priorizar SEO sobre perf/a11y para tools B2B internos
- **NO** sustituir web-audit por polish · son ejes distintos

## Ver también
- [[project-forge-methodology-integration]] · fuente
- `critique` · UX complementario
- `polish` · visual complementario
- [[project_vigil]] SECURITUS · para headers seguridad crítica
