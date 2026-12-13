# Contabilidad de hipótesis y juicios — parte I de recreación de tesis

## Decisión editorial

El balance de **50 hipótesis F4** se conserva con sus cuatro desenlaces
mutuamente excluyentes, y el registro editorial de **34 juicios F5** sobre
displays y afirmaciones se publica actualizado a su cierre integral de
`2026-12-13` (reemplazando la instantánea inicial de septiembre de 2026, que se
documenta aquí como línea base histórica).

## Evidencia vigente (`2026-12-13`) — registro F5 v2 de 34 juicios

- **Artefacto público saneado (descargable en este repositorio):**
  `assets/data/tesis-post1/f5_judgment_registry_v2_public.json`, SHA-256
  `9ae33975b40279af52df66bb7db717db879a1e8d815a5dbaf28104b48af350b0`.
- **Fuente maestra local:** `tesis_mae_mejorada/audit/f5_judgment_registry_v2.json`,
  SHA-256 `e798427fe5b13597913e33b7149b9f8d5e84cad98d39652673151a9c43bf39ca`.
- **Balance cerrado de los 34 juicios** (26 objetos visuales cubiertos; 34/34
  con tercera fuente independiente verificada: 23 por archivos productores, 9
  por reejecución trazable y 2 por estándar externo):
  - **18** `CALCE_CORRECTO` (respaldados)
  - **15** `DESCALCE_ERROR_PASADO` (errores o matices de 2014 medidos y corregidos)
  - **1** `CALCE_HEREDADO` (`J-001`, escala compartida errónea del IHH, corregida)
  - **0** `DESCALCE_AMBOS_MAL` (errores abiertos hoy)
  - **0** inconclusos o sin adjudicar
- **Cambios de la revisión posterior (`2026-12-13`) frente a la versión v1 de
  septiembre de 2026:** se cerraron empíricamente los 8 casos previamente no
  concluyentes o con error bilateral (`J-018`, `J-020`, `J-028`, `J-029`,
  `J-031`, `J-032`, `J-033`, `J-034`) y se corrigieron dos falsas discrepancias
  de la primera pasada (`J-009` por universo filtrado en Figura 1 y `J-014` por
  convención de año de cierre en Figura 6).

## Evidencia primaria histórica F4 (50 hipótesis) y línea base F5 v1

- `tesis_mae_mejorada@e4c8d924691bf40763897fd61ad6df7459fab82c`,
  `audit/f4_divergence_adjudication.json`, blob Git
  `98654dc39e68ed4735aeb20f7deb1c277421e2ee`, SHA-256
  `b6b38eb4d6377333d8def1ad5044c844ffe530b460ac178814753550c9a37417`:
  50 filas y cuatro desenlaces mutuamente excluyentes al nivel de hipótesis:
  37 `REFUTADA`, 11 `SOSTENIDA`, 1 `PARCIAL` y 1
  `REFUTADA_PARA_ONCE_TERMINOS`.
- La última categoría conserva un matiz que la suma corta escondía: la
  hipótesis de divergencia queda refutada para once de catorce términos, pero
  dos varianzas y `l_simce` siguen divergentes; no se la puede convertir en
  una refutación simple sin perder información.
- Línea base histórica congelada (`e4c8d924`, `audit/f5_judgment_registry.json`,
  v1 de septiembre de 2026, hoy sustituida por v2): 34 juicios con 15 calces
  correctos, 10 errores de 2014, 1 error a ambos lados, 1 calce heredado y 7
  límites o casos no adjudicables.
- `audit/recreation_result_comparison_v2.json`, blob Git
  `ae578e1461865168270a8c48cb81cb82c7131589`, SHA-256
  `8bd336a3c443d95b8d08449b475fb688a71cfd7ffd2f584e2e37392d380827a2`:
  los nueve casos reabiertos terminaron en 3 coincidencias, 2 diferencias y 4
  no comparables por diseño; los Cuadros 5–8 conservan una auditoría
  inferencial separada de la mera ejecución.

## Regla de mantenimiento

El balance publicado en Parte I y Anexo I debe coincidir con el artefacto
público `assets/data/tesis-post1/f5_judgment_registry_v2_public.json` (34
juicios F5 v2) y con el registro F4 (50 filas). Si cualquiera de los hashes o
conteos cambia, el post y su anexo vuelven a revisión técnica.
