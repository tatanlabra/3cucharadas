# QA de difusión · `fronteras-chile`

## 1. QA previo al paquete (estado local del 2026-12-13)
- [x] Posts canónicos ES y EN promovidos a `_posts/2026-12-13-fronteras-chile{,-en}.md` (`published: true`).
- [x] Canónicos verificados en build productivo (`public/`): `https://3cucharadas.cl/fronteras-chile/` y `https://3cucharadas.cl/en/fronteras-chile/`.
- [x] Imagen social `og-1200x630.webp` verificada (`1200×630 px`, `135.604 bytes`, enlazada en `og:image` y `twitter:image` en ES y EN).
- [x] Sin datos personales, credenciales, rutas internas ni coordenadas individuales.
- [x] Enlaces internos (`70/70` OK) y externos (`114/142` OK, `28` WAF 403 en DOIs académicos, `0` rotos) comprobados con `verify_post_links.rb --external`.
- [ ] Despliegue en producción (`https://3cucharadas.cl/fronteras-chile/` respondiendo `HTTP 200` tras `git push`).

## 2. QA del paquete generado
- [x] `01-en-source.md` y `medium.md` tienen estructuras y cuerpos distintos (sin duplicación).
- [x] Ninguna pieza usa «lee la versión completa en mi blog» como llamada principal.
- [x] `linkedin.md` entrega el hallazgo completo sin depender del clic y coloca el enlace en el cuerpo.
- [x] Todos los UTMs siguen `?utm_source=<plataforma>&utm_medium=<tipo>&utm_campaign=fronteras-chile` y apuntan a los canónicos exactos.
- [x] Derivados PNG `1600px` generados para Figuras 3, 4 y 5 (ES y EN, claro y oscuro) + `hero-1600x900.png` con `alt-text.md` dedicado.
- [x] Coherencia numérica verificada con `ruby scripts/verify_difusion_coherente.rb` (`PASS: coherencia numérica; 2 posts, 7 piezas, 318 cifras`, más `32/32` tests en verde).
- [x] Carrusel nativo LinkedIn (`linkedin/out/carrusel-linkedin.pdf`, `sha256: e5140cff300e0a2ab12e96e619f8b343b559d70abde5344344514d72597804d2`) renderizado (`9` páginas), validado (`--verify-only` 0 errores), falsado (`probe_linkedin_native.py` 6/6) e inspeccionado página por página a `390px` (`out/visual-review.json`).
- [ ] **Reddit (`r/dataisbeautiful`):** reglas vigentes de `https://old.reddit.com/r/dataisbeautiful/about/rules` aún **NO leídas** desde el navegador del autor (bloqueo obligatorio antes de abrir formulario).
- [ ] **NotebookLM (`podcast/`):** generación manual del audio y escucha humana pendientes.

## 3. Reglas vigentes de subreddit (pegar aquí antes de abrir Reddit)
*(Pendiente de lectura manual en el navegador del autor.)*
