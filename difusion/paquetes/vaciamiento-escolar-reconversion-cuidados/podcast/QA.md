# QA · Cápsula de audio NotebookLM (`vaciamiento-escolar-reconversion-cuidados`)

Fecha de preparación: `2026-12-19` · Fuente canónica: `_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md` + `_pages/tesis-post5-anexo-metodologico.md`.

## Registro de evidencia verificada en el paquete textual

| ID | Afirmación en `01-fuente.md` / `guion.md` | Localizador canónico | Naturaleza |
|---|---|---|---|
| E1 | Caída de 74.816 estudiantes en 2026 (3.541.840 → 3.467.024) sobre 4.512 escuelas públicas regulares activas; 88 personas 65+ por cada 100 de 6–17 en 295 comunas del Censo 2024 (99,2 %). | Post V ES, intro (`P5_NATIONAL`) | Resultado |
| E2 | Guarda AFP-01 anuló señal docente en 839 públicas (768 sin alerta, 60 borde, 11 críticas); 331 públicas críticas (9,9 % de 3.342; 62.789 cupos proxy). | Post V ES, Cucharada 1 (`P5_AFP01`) | Resultado |
| E3 | Gradiente Norte–Sur: 0 % públicas críticas en Tarapacá vs. 19,4 % Biobío, 15,8 % Los Lagos, 13,2 % Aysén, 12,1 % Metropolitana, 11,4 % Magallanes; 73 % de cupos proxy en 4 regiones; Jaccard 0,701–0,741. | Post V ES, Cucharada 2 (`P5_GRADIENT`) | Resultado |
| E4 | 154 prioridades Valhalla: 67 uso compartido, 29 evaluar reconversión, 26 traslado cercano, 25 protección rural, 7 evaluación técnica; 22 reclasificadas (14,3 %) por circuidad mediana 1,39×; solo 17 de 55 en S5 pública y sin resguardo (5 en Ruta 3). | Post V ES, Cucharada 3 (`P5_PATHWAYS`, `P5_LIMITS`) | Resultado |
| E5 | Mapa de Cuidados (WFS 2023–2024): 72 de 154 (46,8 %) sin cobertura diurna cercana (25/25 rurales protegidas); 43 en comunas sin ELEAM; 16 con Programa 4 a 7. | Post V ES, Cucharada 3 (`P5_CARE_GAP`) | Resultado |
| E6 | Cruce BIP 2024–2027 (BIDAT, corte 30-11-2026, 59.216 filas): 158 iniciativas en 54/80 comunas; 0 ELEAM nuevos en 36 comunas sin ELEAM (solo 2 reposiciones), 1 CEDIAM en 37 sin CEDIAM, 0 CCCP en BIP, 131 jardines/salas cuna en 46 comunas (52 de nueva capacidad en 33 comunas). | Post V ES (`P5_BIP_2026`) y Anexo V §5B | Resultado |
| E7 | Expansión 2025–2026 fuera del BIP: PRLAC Res. N.º 2/2026 (215 continuidad 2025 → 309 proyectadas 2026, atención domiciliaria); 76+ CCCP inaugurados rumbo a 100 sin padrón georreferenciado abierto. | Post V ES (`P5_BIP_2026`) y Anexo V §5B | Resultado / Límite |
| E8 | Secuencia SNAC Ley 21.805 (feb. 2026): auditar 92 salidas recientes (63 de 2026 + 29 de 2025), priorizar primer piso compartido antes que ELEAM 24/7 bajo DS N.º 20/2021 MINSAL (vigente oct. 2025), verificar régimen SLEP Ley 21.040 (47,9 % activas) y Convenio 169 OIT. | Post V ES, sección SNAC (`P5_SNAC_SLEP`) | Recomendación / Límite |

## Verificaciones completadas

- [x] Fuente editorial (`01-fuente.md`) depurada de front matter, Liquid, HTML y URLs largas; tablas convertidas a prosa oral.
- [x] `personalizacion.txt` configurada para Deep Dive media, 2 voces (A es-ES / B es-CL), objeción BIP 2024–2027 y cierre «tres cucharadas punto ce ele».
- [x] Todas las cifras y límites coinciden 1:1 con `_posts/2026-12-18-vaciamiento-escolar-reconversion-cuidados.md` y Anexo V §5B.

## Pendientes manuales (NO marcados como hechos)

- [ ] **Generación manual del audio en `https://notebook.google.com/`** cargando exclusivamente `01-fuente.md` y pegando `personalizacion.txt`.
- [ ] **Medición real con `ffprobe`** del archivo descargado (ventana de referencia `600–1800 s`, nunca afirmar duración antes de medir).
- [ ] **Escucha humana obligatoria:** verificar ausencia de cifras alteradas, cortes abruptos, lectura de instrucciones y **si efectivamente salieron dos acentos distintos (es-ES / es-CL)** (NotebookLM no garantiza el selector de acento por hablante).
- [ ] **Re-encode `.mp4` mono 64k `+faststart`** y registro en `docs/contracts/repo-governance.yaml` + front matter `audio:` solo tras aprobación humana.
