# Paquete NotebookLM · `fronteras-chile`

| Pieza | Archivo | Estado |
|---|---|---|
| Fuente editorial limpia (cargar sola en cuaderno) | `01-fuente.md` | Listo |
| Prompt literal de personalización Audio Overview | `personalizacion.txt` | Listo |
| Guion referencial A/B + registro de evidencia | `guion.md` | Listo |
| Metadatos de procedencia y hashes del audio | `origen.yaml` | Pendiente de máster manual |
| Checklist editorial, escucha humana e integración | `QA.md` | Preparación OK · escucha pendiente |

## Instrucciones rápidas para generar el episodio
1. Abrir <https://notebook.google.com/> y crear un cuaderno nuevo exclusivo para `fronteras-chile`.
2. Cargar únicamente `01-fuente.md`.
3. En **Audio Overview**, seleccionar formato **Deep Dive (Análisis en profundidad)**, longitud **media**, idioma **español** y formato conversacional de **dos presentadores**.
4. Pegar el texto completo de `personalizacion.txt` en el campo de personalización y generar.
5. Descargar el máster fuera del repo en `${XDG_STATE_HOME:-$HOME/.local/state}/3cucharadas/renders/fronteras-chile/`, medir con `ffprobe` y revisar por escucha humana antes de integrar.

## Comando de integración posterior (solo tras escucha aprobada)
```bash
ffmpeg -i "${XDG_STATE_HOME:-$HOME/.local/state}/3cucharadas/renders/fronteras-chile/<master>" \
  -ac 1 -c:a aac -b:a 64k -movflags +faststart \
  assets/audio/fronteras-chile/capsula-es-<duracion>s.mp4
```
Luego registrar el archivo en `docs/contracts/repo-governance.yaml` (`owned_large_files`), añadir `audio:` y `ai_disclosure.components.audio: generated` al post, y comprobar `Range: bytes=0-99` → `HTTP 206` tras el deploy.
