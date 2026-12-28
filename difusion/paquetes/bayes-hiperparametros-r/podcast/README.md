# Paquete NotebookLM · `bayes-hiperparametros-r`

Generación manual en <https://notebook.google.com/> (no existe API oficial para cuentas personales).

| Pieza | Archivo | Estado |
| --- | --- | --- |
| Fuente editorial autónoma | `01-fuente.md` | Listo para cargar |
| Texto de personalización Audio Overview | `personalizacion.txt` | Listo para pegar |
| Audio generado (máster) | *Pendiente de generación manual* | No generado |
| Escucha humana (acentos es-ES / es-CL y cifras) | *Pendiente tras generación* | No verificada |

## Pasos manuales en NotebookLM

1. Crear un cuaderno aislado para `bayes-hiperparametros-r`.
2. Cargar **únicamente** `01-fuente.md` como fuente.
3. En **Audio Overview**, elegir idioma **Español**, formato **Deep Dive (Análisis en profundidad)** de dos presentadores y longitud **media** (ni *Shorter* ni *Longer*).
4. Pegar el texto literal de `personalizacion.txt` en el campo de personalización.
5. Generar y descargar el máster en `${XDG_STATE_HOME:-$HOME/.local/state}/3cucharadas/renders/bayes-hiperparametros-r/`.
6. **Comprobación obligatoria antes de integrar:** medir duración con `ffprobe` (ventana orientativa 600–1800 s) y escuchar manualmente cifras, ritmo y si los dos acentos salieron diferenciados (NotebookLM no garantiza el acento por hablante; si salen iguales, registrarlo tal cual).
