#!/usr/bin/env python3
"""Assemble the post (EN or ES) from front matter + body parts and fill figure/cinema placeholders."""
import re, sys, yaml, pathlib

lang = sys.argv[1]  # en | es
root = pathlib.Path(__file__).parent
blog = root.parents[2]
ph = yaml.safe_load((root / f"placeholders-{lang}.yml").read_text())
A = "/assets/images/bayes-hiperparametros-r/"
BASE = "https://3cucharadas.cl/en/mlops/bayes-hiperparametros-r/" if lang == "en" else "https://3cucharadas.cl/mlops/bayes-hiperparametros-r/"

def liquid_q(text: str) -> str:
    return str(text).replace('"', '&quot;')

def cinema_include(fig_id, fig_base, video_base, width, height, alt, video_title, caption, source, csv_path=None):
    lines = [
        "{% include cinema-video.html",
        f'  id="{fig_id}"',
        f'  lang="{lang}"',
        f'  asset_dir="{A}"',
        f'  fig_base="{fig_base}"',
        f'  video_base="{video_base}"',
        '  img_format="png"',
        f'  width="{width}"',
        f'  height="{height}"',
        f'  alt="{liquid_q(alt)}"',
        f'  video_title="{liquid_q(video_title)}"',
        f'  caption="{liquid_q(caption)}"',
        f'  source="{liquid_q(source)}"',
    ]
    if csv_path:
        lines.append(f'  csv_path="{csv_path}"')
    lines.append(f'  rss_url="{BASE}#{fig_id}"')
    lines.append("%}")
    return "\n".join(lines)

if lang == "es":
    race_cap = f"<strong>Figura 1.</strong> {ph['CAP_FIG1']}"
    race_src = "MDSF, muestra pública RSH en BIDAT (dic. 2025). 50 corridas × 50 evaluaciones × 5 folds."
    surr_cap = f"<strong>Figura 2.</strong> {ph['CAP_FIG2']}"
    surr_src = "MDSF, muestra pública RSH en BIDAT (dic. 2025). Semilla 1 declarada antes de ver resultados; semillas 2 a 5 en el repositorio."
else:
    race_cap = f"<strong>Figure 1.</strong> {ph['CAP_FIG1']}"
    race_src = "MDSF, BIDAT public RSH sample (Dec 2025). 50 runs × 50 evaluations × 5 folds."
    surr_cap = f"<strong>Figure 2.</strong> {ph['CAP_FIG2']}"
    surr_src = "MDSF, BIDAT public RSH sample (Dec 2025). Seed 1 declared before inspecting runs; seeds 2 to 5 in the repository."

ph["RACE_CINEMA"] = cinema_include(
    "fig1-race", "fig1-race", "anim-race", 1200, 720,
    ph["ALT_FIG1"], ph["VID_RACE_LABEL"], race_cap, race_src,
    csv_path=f"{A}race_evals.csv",
)
ph["SURROGATE_CINEMA"] = cinema_include(
    "fig2-surrogate", "fig2-surrogate-k30", "anim-surrogate", 1450, 620,
    ph["ALT_FIG2"], ph["VID_SURR_LABEL"], surr_cap, surr_src,
)

fm = (root / f"frontmatter-{lang}.yml").read_text()
fm = fm.split("DRAFT BODY PENDING")[0].rstrip() + "\n\n"
body = (root / f"body-{lang}-part1.md").read_text().replace("BODY CONTINUES", "").rstrip() + "\n\n" + \
       (root / f"body-{lang}-part2.md").read_text()
for k, v in ph.items():
    body = body.replace(f"⟦{k}⟧", str(v))
left = re.findall(r"⟦[A-Z0-9_]+⟧", body)
out = blog / "_posts" / ("2026-12-28-bayes-hiperparametros-r" + ("-en" if lang == "en" else "") + ".md")
out.write_text(fm + body)
print(out, "unfilled:", left)
