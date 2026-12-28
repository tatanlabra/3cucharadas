#!/usr/bin/env python3
"""Inyecta emblemas geometricos SVG puros en la esquina superior izquierda de cada tarjeta
en SVGs D2 renderizados, usando las coordenadas exactas del <rect> dentro de <g class="shape">:
- Pentagono con nucleo central: ideas propias de penta-agent ([PENTA PROPIO] / [PENTA NATIVE])
- Rombo solido: literatura academica citada ([PAPER ...])
- Hexagono hueco: proyecto de codigo abierto portado ([OSS ...])

100 % SVG puro (<polygon>/<circle>), respeta automaticamente modo claro y oscuro.
"""

from __future__ import annotations

import math
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)


def _poly_points(cx: float, cy: float, r: float, sides: int, start_deg: float = -90.0) -> str:
    pts = []
    for k in range(sides):
        angle = math.radians(start_deg + k * (360.0 / sides))
        pts.append(f"{cx + r * math.cos(angle):.2f},{cy + r * math.sin(angle):.2f}")
    return " ".join(pts)


def decorate_svg(svg_path: Path) -> int:
    raw = svg_path.read_text(encoding="utf-8")
    root = ET.fromstring(raw)
    added = 0

    def walk(el: ET.Element) -> None:
        nonlocal added
        children = list(el)
        rect_el = None
        kind = None
        stroke_color = None
        for ch in children:
            tag = ch.tag.split("}")[-1]
            if tag == "g" and ch.attrib.get("class") == "shape" and rect_el is None:
                for sub in ch:
                    if sub.tag.split("}")[-1] == "rect":
                        rect_el = sub
                        break
            elif tag == "text":
                txt = "".join(ch.itertext())
                if "[PAPER]" in txt and "[OSS]" in txt:
                    continue  # Leyenda del encabezado
                if "[PENTA PROPIO]" in txt or "[PENTA NATIVE]" in txt:
                    kind = "penta"
                    stroke_color = ch.attrib.get("fill")
                elif "[PAPER" in txt:
                    kind = "paper"
                    stroke_color = ch.attrib.get("fill")
                elif "[OSS" in txt:
                    kind = "oss"
                    stroke_color = ch.attrib.get("fill")

        if rect_el is not None and kind is not None:
            try:
                rx = float(rect_el.attrib.get("x", "0"))
                ry = float(rect_el.attrib.get("y", "0"))
                rw = float(rect_el.attrib.get("width", "0"))
                rh = float(rect_el.attrib.get("height", "0"))
            except ValueError:
                rw, rh = 0.0, 0.0
            if rw >= 120 and rh >= 40:
                color = rect_el.attrib.get("stroke") or stroke_color or "#1b2a3d"
                cx = rx + 16.0
                cy = ry + 16.0
                g = ET.Element(f"{{{SVG_NS}}}g", {"class": f"origin-emblem origin-{kind}", "aria-hidden": "true"})
                if kind == "penta":
                    ET.SubElement(
                        g,
                        f"{{{SVG_NS}}}polygon",
                        {
                            "points": _poly_points(cx, cy, 7.2, 5, -90.0),
                            "fill": "none",
                            "stroke": color,
                            "stroke-width": "1.8",
                            "stroke-linejoin": "round",
                        },
                    )
                    ET.SubElement(
                        g,
                        f"{{{SVG_NS}}}circle",
                        {"cx": f"{cx:.2f}", "cy": f"{cy:.2f}", "r": "2.2", "fill": color},
                    )
                elif kind == "paper":
                    ET.SubElement(
                        g,
                        f"{{{SVG_NS}}}polygon",
                        {
                            "points": _poly_points(cx, cy, 6.2, 4, -90.0),
                            "fill": color,
                            "fill-opacity": "0.22",
                            "stroke": color,
                            "stroke-width": "1.6",
                            "stroke-linejoin": "round",
                        },
                    )
                elif kind == "oss":
                    ET.SubElement(
                        g,
                        f"{{{SVG_NS}}}polygon",
                        {
                            "points": _poly_points(cx, cy, 6.6, 6, -30.0),
                            "fill": "none",
                            "stroke": color,
                            "stroke-width": "1.7",
                            "stroke-linejoin": "round",
                        },
                    )
                el.append(g)
                added += 1
                return

        for ch in children:
            walk(ch)

    walk(root)
    if added > 0:
        svg_path.write_text(ET.tostring(root, encoding="unicode"), encoding="utf-8")
    return added


def main() -> int:
    for arg in sys.argv[1:]:
        p = Path(arg)
        n = decorate_svg(p)
        print(f"emblems={n} -> {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
