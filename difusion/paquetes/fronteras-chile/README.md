# Paquete de difusión · `fronteras-chile`

Post canónico ES: `_posts/2026-12-13-fronteras-chile.md` (`https://3cucharadas.cl/fronteras-chile/`)
Post canónico EN: `_posts/2026-12-13-fronteras-chile-en.md` (`https://3cucharadas.cl/en/fronteras-chile/`)
Tipo de pieza: **Datos y política pública** (difusión abierta del SIVUST en BIDAT + análisis descriptivo de fronteras comunales/regionales).

## Estado por canal

| Canal | Archivo principal | Estado | Acción siguiente |
|---|---|---|---|
| Blog productivo ES/EN | `_posts/2026-12-13-fronteras-chile*.md` | Promovido local (`published: true`) | Commit selectivo + push + verificar `HTTP 200` |
| LinkedIn ES (texto) | `linkedin.md` | Propuesta local | Publicación autorizada por el autor en D0 |
| LinkedIn ES (carrusel 4:5) | `linkedin/content.json` + `linkedin/out/carrusel-linkedin.pdf` | Validado local (`9` págs, `probe` 6/6, QA visual 390px OK) | Publicar tras despliegue en D0 |
| X (hilo ES, 5 entradas) | `x.md` + `media/` | Propuesta local | Publicación en D2 con `hero`, Fig. 3 y Fig. 5 PNG |
| Bluesky ES/EN | `social-corto.md` + `alt-text.md` | Propuesta local | Publicación en D2 con `fig5-quiebres-uv-*.png` |
| Mastodon ES/EN | `social-corto.md` + `alt-text.md` | Propuesta local | Publicación en D2 con `fig3` y `fig5` PNG |
| Medium EN | `01-en-source.md` + `medium.md` | Propuesta local (no duplicados) | Importar con canónico EN en D10 |
| Reddit `r/dataisbeautiful` | `reddit-dataisbeautiful.md` | **Bloqueado (reglas no leídas)** | Leer `old.reddit.com/r/dataisbeautiful/about/rules` antes de abrir |
| Podcast NotebookLM (ES) | `podcast/` (`01-fuente.md`, `personalizacion.txt`, `guion.md`) | Preparado · paso manual | Cargar en `notebook.google.com`, escucha humana y re-encode `.mp4` |
| DEV.to / Show HN | — | Excluidos | Política `publicacion-externa` (no es herramienta ni tutorial de código) |

## Derivados visuales (`media/`)
- `hero-1600x900.png`
- `fig3-qgis-recortes-{es,en}{,-dark}.png` (`1600px`)
- `fig4-maup-afe-{es,en}{,-dark}.png` (`1600px`)
- `fig5-quiebres-uv-{es,en}{,-dark}.png` (`1600px`)
