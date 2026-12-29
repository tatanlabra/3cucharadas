#!/usr/bin/env python3
"""Check docs/contracts/ux-transversal.yml against the rendered site.

Usage: python3 tests/test_ux_transversal_contract.py public

Only the standard library: the CI image runs this with the system python3.
"Puede que también te interese" is recomputed here from the posts' front matter
instead of trusting the Liquid that produces it.
"""

from __future__ import annotations

import hashlib
import html
from html.parser import HTMLParser
import json
import re
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

ROOT = Path(__file__).resolve().parents[1]
SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else (ROOT / "_site")
CONTRACT = ROOT / "docs" / "contracts" / "ux-transversal.yml"


def rendered(path: str) -> str:
    return (SITE / path).read_text(encoding="utf-8")


def css() -> str:
    return rendered("assets/css/main.css")


def luminance(hex_color: str) -> float:
    def channel(value: int) -> float:
        v = value / 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(a: str, b: str) -> float:
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def css_rules(source: str) -> list[tuple[str, str]]:
    """Flat (selector, body) pairs; @media wrappers are irrelevant for these checks."""
    flat = re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)
    return [(sel.strip(), body) for sel, body in re.findall(r"([^{}@;]+)\{([^{}]*)\}", flat)]


def css_rules_in_context(source: str) -> list[tuple[tuple[str, ...], str, str]]:
    """(cadena de @media/@supports, selector, cuerpo) para CSS compilado, con anidamiento."""
    flat = re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)
    rules: list[tuple[tuple[str, ...], str, str]] = []
    stack: list[str] = []
    start = 0
    index = 0
    while index < len(flat):
        char = flat[index]
        if char == "{":
            prelude = flat[start:index].strip()
            if prelude.startswith("@"):
                stack.append(prelude)
                start = index + 1
            else:
                close = flat.index("}", index)
                rules.append((tuple(stack), prelude, flat[index + 1:close]))
                index = close
                start = index + 1
        elif char == "}":
            if stack:
                stack.pop()
            start = index + 1
        index += 1
    return rules


def selector_parts(selector: str) -> list[str]:
    """Separa una lista de selectores sin cortar dentro de :is(), :not() ni :where()."""
    parts, depth, start = [], 0, 0
    for index, char in enumerate(selector):
        depth += (char == "(") - (char == ")")
        if char == "," and depth == 0:
            parts.append(selector[start:index].strip())
            start = index + 1
    parts.append(selector[start:].strip())
    return parts


def css_tokens(rules, selector: str) -> dict[str, str]:
    """Custom properties declaradas en `selector` fuera de @media, en orden de cascada."""
    out: dict[str, str] = {}
    for media, sel, body in rules:
        if not media and sel.strip() == selector:
            out.update({k: v.strip() for k, v in re.findall(r"(--[\w-]+):\s*([^;]+)", body)})
    return out


def theme_tokens(rules) -> dict[str, dict[str, str]]:
    root = css_tokens(rules, ":root")
    return {"claro": root, "oscuro": {**root, **css_tokens(rules, "html[data-theme=academic-night]")}}


def resolve_token(table: dict[str, str], name: str) -> str:
    value = table[name]
    for _ in range(6):
        ref = re.fullmatch(r"var\((--[\w-]+)\)", value)
        if not ref:
            break
        value = table[ref.group(1)]
    return value


def front_matter(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    block = text.split("---", 2)[1]
    data: dict[str, object] = {}
    lines = block.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if not match:
            continue
        key, value = match.groups()
        if key == "tags":
            if value.startswith("["):
                data[key] = [t.strip().strip("'\"") for t in value.strip("[]").split(",") if t.strip()]
            else:
                items = []
                for follow in lines[index + 1:]:
                    item = re.match(r"^\s*-\s*(.+)$", follow)
                    if not item:
                        break
                    items.append(item.group(1).strip().strip("'\""))
                data[key] = items
        elif key in {"lang", "permalink", "date", "hidden", "related"}:
            data[key] = value.strip().strip("'\"")
    return data


def site_timezone():
    match = re.search(r"^timezone\s*:\s*[\"']?([^\"'\s#]+)", (ROOT / "_config.yml").read_text(encoding="utf-8"), re.MULTILINE)
    try:
        return ZoneInfo(match.group(1) if match else "UTC")
    except ZoneInfoNotFoundError:
        # Imagen de CI sin tzdata: solo afecta a posts con fecha sin hora, y el
        # desfase de Chile (-3/-4) no cambia el orden entre días distintos.
        return timezone(timedelta(hours=-4))


def parse_date(value: str, zone) -> datetime:
    for fmt in ("%Y-%m-%d %H:%M:%S %z", "%Y-%m-%d %H:%M %z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d"):
        try:
            parsed = datetime.strptime(value, fmt)
        except ValueError:
            continue
        return parsed if parsed.tzinfo else parsed.replace(tzinfo=zone)
    raise AssertionError(f"fecha no reconocida: {value}")


def posts_by_lang() -> dict[str, list[dict[str, object]]]:
    zone = site_timezone()
    posts = []
    for path in sorted((ROOT / "_posts").glob("*.md")):
        data = front_matter(path)
        if str(data.get("hidden", "")).lower() == "true":
            continue
        data["path"] = path.name
        data["when"] = parse_date(str(data["date"]), zone)
        posts.append(data)
    # Jekyll ordena por fecha y desempata por ruta; site.posts es el orden inverso.
    posts.sort(key=lambda p: (p["when"], p["path"]), reverse=True)
    grouped: dict[str, list[dict[str, object]]] = {}
    for post in posts:
        grouped.setdefault(str(post.get("lang", "es")), []).append(post)
    return grouped


def expected_related(page: dict[str, object], candidates: list[dict[str, object]]) -> list[str]:
    own = set(page["tags"])
    chosen: list[dict[str, object]] = []
    for need in (3, 2, 1):
        for post in candidates:
            if post is page or post in chosen:
                continue
            if len(own & set(post["tags"])) >= need:
                chosen.append(post)
    for post in candidates:
        if len(chosen) >= 4:
            break
        if post is not page and post not in chosen:
            chosen.append(post)
    return [str(p["permalink"]) for p in chosen[:4]]


def related_hrefs(page_html: str) -> list[str]:
    block = page_html.split('class="page__related"', 1)
    if len(block) < 2:
        return []
    titles = re.findall(r'class="archive__item-title[^"]*"[^>]*>.*?<a href="([^"]+)"', block[1], re.DOTALL)
    return [html.unescape(t) for t in titles][:4]


def as_number(text: str) -> float | None:
    """Convierte la celda a número por otra vía que el plugin: normaliza y usa float()."""
    interval = re.fullmatch(
        r"\s*[\[(]\s*(.+?)\s*(?:;|,\s+|–|—|\bto\b|\ba\b)\s*(.+?)\s*[\])]\s*(?:pp|p\.\s?p\.|pts?)?\s*",
        text,
        flags=re.IGNORECASE,
    )
    if interval and all(as_number(part) is not None for part in interval.groups()):
        return 0.0
    value = re.sub(r"\s+", "", text.replace("\u2212", "-"))
    value = re.sub(r"^[(\[]|[)\]]$|\*+$", "", value)
    value = re.sub(r"(%|‰|pp|p\.p\.|DE|SD|pts?|x|×)$", "", value)
    value = re.sub(r"^[~≈<>≤≥±]", "", value)
    value = value.lstrip("$€£")
    if not re.fullmatch(r"[-+]?[\d.,]+", value) or not re.search(r"\d", value):
        return None
    if "," in value and "." in value:
        value = value.replace(".", "").replace(",", ".") if value.rfind(",") > value.rfind(".") else value.replace(",", "")
    elif "," in value:
        value = value.replace(",", ".") if value.count(",") == 1 else value.replace(",", "")
    elif value.count(".") > 1:
        value = value.replace(".", "")
    try:
        return float(value)
    except ValueError:
        return None


class TableCells(HTMLParser):
    """Celdas (clases, texto) por fila y sección de cada <table> del documento."""

    def __init__(self) -> None:
        super().__init__()
        self.tables: list[dict] = []
        self.stack: list[dict] = []
        self.section = "tbody"
        self.row: list | None = None
        self.cell: list | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = dict(attrs)
        if tag == "table":
            self.stack.append({"rows": [], "spans": False})
        if not self.stack:
            return
        if tag in ("thead", "tbody", "tfoot"):
            self.section = tag
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            if attr.get("colspan") or attr.get("rowspan"):
                self.stack[-1]["spans"] = True
            self.cell = [set((attr.get("class") or "").split()), ""]

    def handle_endtag(self, tag: str) -> None:
        if not self.stack:
            return
        if tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append((self.cell[0], self.cell[1]))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.stack[-1]["rows"].append((self.section, self.row))
            self.row = None
        elif tag in ("thead", "tbody", "tfoot"):
            self.section = "tbody"
        elif tag == "table":
            self.tables.append(self.stack.pop())

    def handle_data(self, data: str) -> None:
        if self.cell is not None:
            self.cell[1] += data


class BodyParagraphs(HTMLParser):
    """Párrafos hijos directos de .page__content, hasta la primera regla horizontal."""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self) -> None:
        super().__init__()
        self.depth = 0
        self.content = None
        self.current = None
        self.done = False
        self.paragraphs: list[tuple[set[str], str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        classes = set((dict(attrs).get("class") or "").split())
        # Antes de abrir la etiqueta, la profundidad es la de su padre.
        if self.content is not None and not self.done and self.depth == self.content:
            if tag == "hr":
                self.done = True
            elif tag == "p":
                self.current = [classes, ""]
        if tag in self.VOID:
            return
        self.depth += 1
        if self.content is None and "page__content" in classes:
            self.content = self.depth

    def handle_endtag(self, tag: str) -> None:
        if tag in self.VOID:
            return
        if tag == "p" and self.current is not None and self.depth == self.content + 1:
            self.paragraphs.append((self.current[0], self.current[1]))
            self.current = None
        if self.content is not None and self.depth == self.content:
            self.done = True
        self.depth -= 1

    def handle_data(self, data: str) -> None:
        if self.current is not None:
            self.current[1] += data


class UxTransversalContract(unittest.TestCase):
    def test_contract_ids_have_tests(self) -> None:
        ids = re.findall(r"^\s*-\s*id:\s*(\S+)", CONTRACT.read_text(encoding="utf-8"), re.MULTILINE)
        self.assertGreater(len(ids), 0)
        for invariant in ids:
            self.assertTrue(hasattr(self, "test_" + invariant.replace("-", "_")), invariant)

    def test_theme_color_crema(self) -> None:
        toggle = rendered("assets/js/theme-toggle.js")
        match = re.search(r"function updateThemeColor\(theme\)\s*\{(.*?)\n  \}", toggle, re.DOTALL)
        self.assertIsNotNone(match, "updateThemeColor no encontrado")
        self.assertIn('"#faf7f0"', match.group(1))
        self.assertNotIn('"#ffffff"', match.group(1))
        self.assertIn('<meta name="theme-color" content="#faf7f0"', rendered("index.html"))

    def test_primera_visita_sistema(self) -> None:
        for page in ("index.html", "en/index.html"):
            head = rendered(page).split("</head>", 1)[0]
            self.assertIn("prefers-color-scheme: dark", head, page)
            self.assertRegex(head, r"storedTheme === null", page)
        toggle = rendered("assets/js/theme-toggle.js")
        self.assertRegex(toggle, r"stored === null \?")
        # El tema del sistema no se guarda como si fuera una elección.
        self.assertNotRegex(toggle, r"if \(theme === DARK_THEME\) \{\s*storeTheme\(theme\);")

    def test_carrusel_nocturno_contraste(self) -> None:
        rules = css_rules(css())
        layer = None
        for selector, body in rules:
            if 'academic-night' in selector and selector.endswith(".evidence-carousel"):
                found = re.search(r"--carousel-layer:\s*(#[0-9a-fA-F]{6})", body)
                if found:
                    layer = found.group(1)
        self.assertIsNotNone(layer, "capa nocturna del carrusel no encontrada")
        tones = set()
        for page in SITE.rglob("index.html"):
            tones.update(re.findall(r'class="evidence-carousel__slide"[^>]*data-tone="([a-z-]+)"', page.read_text(encoding="utf-8")))
        self.assertGreater(len(tones), 0, "no hay carruseles de evidencia en el sitio")
        for tone in sorted(tones):
            color = None
            for selector, body in rules:
                plain = selector.replace('"', "").replace("'", "")  # Sass comprimido quita las comillas
                if ("academic-night" in plain and f"data-tone={tone}]" in plain
                        and plain.endswith(".evidence-carousel__metric")):
                    found = re.search(r"(?<![-\w])color:\s*(#[0-9a-fA-F]{6})", body)
                    if found:
                        color = found.group(1)
            self.assertIsNotNone(color, f"tono {tone} sin color nocturno de métrica")
            self.assertGreaterEqual(contrast(color, layer), 4.5, f"{tone}: {color} sobre {layer}")

    def test_medida_linea(self) -> None:
        rules = css_rules(css())
        measures = [re.search(r"--measure:\s*([\d.]+)ch", body) for _, body in rules]
        measures = [float(m.group(1)) for m in measures if m]
        self.assertEqual(len(set(measures)), 1, f"--measure ausente o con varios valores: {measures}")
        self.assertTrue(45 <= measures[0] <= 66, measures[0])
        prose = re.compile(r"\.page__content\s*>\s*(?::is\()?[^,{]*\bp\b")
        literal = re.compile(r"max-(?:width|inline-size):\s*[\d.]+ch")
        users = 0
        for selector, body in rules:
            if not prose.search(selector):
                continue
            self.assertIsNone(literal.search(body), f"medida literal en {selector}")
            users += "var(--measure)" in body
        self.assertGreaterEqual(users, 1, "ninguna regla de prosa usa var(--measure)")

    def test_pie_objetivos_tactiles(self) -> None:
        for selector, body in css_rules(css()):
            if selector.replace("  ", " ").endswith(".page__footer-follow .social-icons a"):
                found = re.search(r"min-block-size:\s*(\d+)px", body)
                if found and int(found.group(1)) >= 24:
                    return
        self.fail("los enlaces sociales del pie no tienen min-block-size >= 24px")

    def test_comentarios_h2(self) -> None:
        source = (ROOT / "_includes" / "comments.html").read_text(encoding="utf-8")
        self.assertNotIn('<h4 class="page__comments-title"', source)
        self.assertIn('<h2 class="page__comments-title"', source)

    def test_relacionados_por_etiquetas(self) -> None:
        checked = 0
        for lang, posts in posts_by_lang().items():
            for post in posts:
                if str(post.get("related", "true")).lower() == "false":
                    continue
                url = str(post["permalink"])
                built = ("en" + url if lang == "en" and not url.startswith("/en/") else url).strip("/")
                page = SITE / built / "index.html"
                self.assertTrue(page.is_file(), page)
                got = [h.removeprefix("/en") if lang == "en" else h for h in related_hrefs(page.read_text(encoding="utf-8"))]
                self.assertEqual(got, expected_related(post, posts), url)
                checked += 1
        self.assertGreater(checked, 0)

    def test_movimiento_accesible(self) -> None:
        rules = css_rules_in_context(css())
        hides = [(m, s, b) for m, s, b in rules if ".motion-pending" in s and re.search(r"opacity:\s*0(?![.\d])", b)]
        self.assertTrue(hides, "no hay estado pendiente: ¿se retiró la aparición sin retirar el contrato?")
        for media, selector, _ in hides:
            self.assertFalse(any("print" in m or "reduce" in m for m in media), f"oculta en print/reduce: {selector}")
        resets = {kind: False for kind in ("reduce", "print")}
        for media, selector, body in rules:
            if ".motion-pending" in selector and re.search(r"opacity:\s*1", body):
                chain = " ".join(media)
                if "prefers-reduced-motion: reduce" in chain or "prefers-reduced-motion:reduce" in chain:
                    resets["reduce"] = True
                if "print" in chain and "transition:none" in body.replace(" ", ""):
                    resets["print"] = True
        self.assertEqual(resets, {"reduce": True, "print": True})
        for media, selector, body in rules:
            parts = [p.strip() for p in selector.split(",")]
            if any(p in (".archive__item", ".page__content>figure", ".page__content > figure") for p in parts):
                self.assertNotRegex(body, r"opacity:\s*0(?![.\d])", f"oculto por defecto: {selector}")
            if ".archive__item:hover" in selector and "transform" in body:
                chain = " ".join(media).replace(" ", "")
                self.assertIn("hover:hover", chain, selector)
                self.assertIn("prefers-reduced-motion:no-preference", chain, selector)
        script = rendered("assets/js/motion.js")
        self.assertIn('matchMedia("(prefers-reduced-motion: reduce)")', script)
        self.assertRegex(script, r"getBoundingClientRect\(\)\.top < fold\) return")
        self.assertIn("unobserve", script)
        self.assertIn("/assets/js/motion.js", rendered("index.html"))

    def test_firma_tres_cucharadas(self) -> None:
        heading = re.compile(r"<h2([^>]*)>\s*(?:Cucharada|Spoonful) [1-3]\b")
        checked = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            found = heading.findall(text)
            if len(found) != 3:
                continue
            checked += 1
            for attrs in found:
                self.assertRegex(attrs, r'\bid="[^"]+"', f"cucharada sin id en {page}")
            self.assertIn("/assets/js/motion.js", text, page)
        self.assertGreater(checked, 0, "ningún post con tres cucharadas")
        script = rendered("assets/js/motion.js")
        self.assertIn('setAttribute("aria-current", "step")', script)
        sizes = []
        for _, selector, body in css_rules_in_context(css()):
            if selector.strip() == ".cucharadas__step":
                sizes += [float(v) for v in re.findall(r"(?:inline|block)-size:\s*([\d.]+)rem", body)]
        self.assertEqual(len(sizes), 2, "tamaño del indicador no declarado en rem")
        self.assertTrue(all(v * 16 >= 24 for v in sizes), sizes)

    def test_transicion_tarjeta_post(self) -> None:
        for page in ("index.html", "en/index.html"):
            head = rendered(page).split("</head>", 1)[0]
            inline = re.search(r"<style>([^<]*@view-transition[^<]*)</style>", head)
            self.assertIsNotNone(inline, page)
            self.assertIn("prefers-reduced-motion: no-preference", inline.group(1))
        pages = 0
        for page in SITE.rglob("index.html"):
            names = re.findall(r"view-transition-name:\s*([\w-]+)", page.read_text(encoding="utf-8"))
            if names:
                pages += 1
                duplicated = sorted({n for n in names if names.count(n) > 1})
                self.assertEqual(duplicated, [], f"{page}: nombres repetidos")
        self.assertGreater(pages, 0, "ninguna página declara nombres de transición")

    def test_identidad_cromatica(self) -> None:
        compiled = css()
        for skin in ("#0000ff", "#b60000"):
            self.assertNotIn(skin, compiled.lower(), f"color de la skin contrast: {skin}")
        rules = css_rules_in_context(compiled)
        def color_of(selector: str, prop: str) -> str | None:
            for _, sel, body in rules:
                if sel.strip() == selector:
                    found = re.search(rf"(?<![-\w]){prop}:\s*(#[0-9a-fA-F]{{6}})", body)
                    if found:
                        return found.group(1)
            return None
        link = color_of("a", "color")
        self.assertIsNotNone(link, "sin color base de enlace")
        self.assertGreaterEqual(contrast(link, "#faf7f0"), 4.5, link)
        toc = color_of(".toc .nav__title", "background")
        self.assertIsNotNone(toc)
        self.assertGreaterEqual(contrast("#ffffff", toc), 4.5, toc)

    def test_fuentes_subconjunto(self) -> None:
        manifest = json.loads((ROOT / "assets" / "fonts" / "subset-manifest.json").read_text(encoding="utf-8"))
        total = 0
        for rel, meta in manifest["files"].items():
            data = (SITE / rel).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), meta["sha256"], rel)
            total += len(data)
        self.assertLessEqual(total, 450_000, f"fuentes: {total} bytes")
        faces = re.findall(r"@font-face\{[^}]*\}", css())
        served = [re.search(r"url\(([^)]+)\)", f).group(1).strip("\"'").split("?")[0] for f in faces
                  if "Fira" in f]
        self.assertTrue(served)
        for url in served:
            self.assertIn(url.lstrip("/"), manifest["files"], f"@font-face fuera del manifiesto: {url}")
        text, code = set(), set()
        for page in SITE.rglob("*.html"):
            raw = re.sub(r"<(script|style)\b.*?</\1>", " ", page.read_text(encoding="utf-8", errors="ignore"), flags=re.S | re.I)
            raw = re.sub(r'<span class="katex.*?</span>\s*</span>\s*</span>', " ", raw, flags=re.S)
            for block in re.findall(r"<(?:code|pre)\b[^>]*>(.*?)</(?:code|pre)>", raw, flags=re.S | re.I):
                code.update(ord(c) for c in html.unescape(re.sub(r"<[^>]+>", "", block)) if ord(c) > 31)
            text.update(ord(c) for c in html.unescape(re.sub(r"<[^>]+>", " ", raw)) if ord(c) > 31)
        def inside(cp: int, spans: list[list[int]]) -> bool:
            return any(start <= cp <= end for start, end in spans)
        for family, used in (("fira-sans", text), ("firacode-nerd", code)):
            # Solo es regresión lo que la fuente completa tenía y el subconjunto perdió.
            # Emoji y símbolos que Fira nunca trajo siguen saliendo de la fuente del sistema.
            lost = sorted(hex(c) for c in used
                          if inside(c, manifest["original_ranges"][family])
                          and not inside(c, manifest["covered_ranges"][family]))
            self.assertEqual(lost, [], f"{family}: el subconjunto perdió caracteres usados; correr scripts/build_font_subsets.py")

    def test_iconos_autohospedados(self) -> None:
        manifest = json.loads((ROOT / "assets" / "vendor" / "fontawesome" / "subset-manifest.json").read_text(encoding="utf-8"))
        for rel, meta in manifest["files"].items():
            self.assertEqual(hashlib.sha256((SITE / rel).read_bytes()).hexdigest(), meta["sha256"], rel)
        sheet = rendered("assets/vendor/fontawesome/fa-subset.css")
        modifiers = {"fa-fw", "fa-lg", "fa-xs", "fa-sm", "fa-solid", "fa-regular", "fa-brands", "fa-spin", "fa-pulse"}
        used = set()
        for page in SITE.rglob("*.html"):
            text = page.read_text(encoding="utf-8", errors="ignore")
            self.assertNotIn("cdnjs.cloudflare.com/ajax/libs/font-awesome", text, page)
            for attr in re.findall(r'class="([^"]*\bfa[sbr]?\b[^"]*)"', text):
                used.update(c for c in attr.split() if c.startswith("fa-") and c not in modifiers)
        for script in (SITE / "assets" / "js").rglob("*.js"):
            used.update(c for c in re.findall(r"\bfa-[a-z0-9-]+", script.read_text(encoding="utf-8", errors="ignore"))
                        if c not in modifiers)
        self.assertGreater(len(used), 0)
        for icon in sorted(used):
            self.assertRegex(sheet, rf"\.{re.escape(icon)}[,{{]", f"ícono sin regla: {icon}")
            self.assertIn(icon, manifest["icons"], f"ícono fuera del subconjunto: {icon}")

    def test_imagenes_responsivas(self) -> None:
        data = json.loads((ROOT / "_data" / "image_variants.json").read_text(encoding="utf-8"))
        self.assertGreater(len(data["images"]), 0)
        seen = 0
        for page in SITE.rglob("*.html"):
            for tag in re.findall(r"<img\b[^>]*>", page.read_text(encoding="utf-8", errors="ignore")):
                src = re.search(r'\ssrc="([^"?]+)', tag)
                if not src or src.group(1) not in data["images"]:
                    continue
                seen += 1
                srcset = re.search(r'\ssrcset="([^"]+)"', tag)
                self.assertIsNotNone(srcset, f"{page}: {src.group(1)} sin srcset")
                for variant in data["images"][src.group(1)]["variants"]:
                    self.assertIn(variant["src"], srcset.group(1))
        self.assertGreater(seen, 0, "ninguna figura declarada aparece en el sitio")
        for entry in data["images"].values():
            for variant in entry["variants"]:
                self.assertTrue((SITE / variant["src"].lstrip("/")).is_file(), variant["src"])

    def test_avisos_enlace_contraste(self) -> None:
        rules = css_rules_in_context(css())
        variants = {"notice", "notice--primary", "notice--info", "notice--warning", "notice--success", "notice--danger"}
        covered: set[str] = set()
        for media, selector, body in rules:
            color = re.search(r"(?<![-\w])color:\s*var\((--ui-link)\)", body)
            if media or not color:
                continue
            for part in selector_parts(selector):
                if part.startswith(".page__content ") and part.endswith(" a"):
                    covered |= ({"blockquote"} if "blockquote" in part else set()) | set(re.findall(r"\.(notice[\w-]*)", part))
        self.assertEqual(sorted(({"blockquote"} | variants) - covered), [], "destacados sin el enlace del sitio")
        for theme, table in theme_tokens(rules).items():
            link, surface, paper = (resolve_token(table, n) for n in ("--ui-link", "--callout-bg", "--ui-paper"))
            self.assertGreaterEqual(contrast(link, surface), 4.5, f"{theme}: enlace {link} sobre aviso {surface}")
            self.assertGreaterEqual(contrast(link, paper), 4.5, f"{theme}: enlace {link} en cita sobre {paper}")

    def test_sin_entrada_animada(self) -> None:
        last: dict[str, str] = {}
        targets = (".masthead", ".page__hero", ".page__hero--overlay", "#main", ".page__footer")
        for _, selector, body in css_rules_in_context(css()):
            parts = {p.strip() for p in selector.split(",")}
            for value in re.findall(r"(?<![-\w])animation:\s*([^;]+)", body):
                for target in targets:
                    if target in parts:
                        last[target] = value.strip()
        self.assertTrue(last, "ninguna regla de animación sobre la estructura: ¿cambió el tema?")
        for target in targets:
            self.assertEqual(last.get(target, "none"), "none", target)

    def test_minutos_lectura_plural(self) -> None:
        source = (ROOT / "_includes" / "page__meta.html").read_text(encoding="utf-8")
        # Ningún post baja de 400 palabras, así que la rama del singular no aparece en el
        # sitio construido: se exige en la fuente.
        self.assertRegex(source, r"\{%\s*elsif minutes == 1\s*%\}\s*1 \{\{ ui_text\.minute_read_one")
        seen = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            self.assertNotIn("minuto(s)", text, page)
            for count, word in re.findall(r"(\d+)\s+(minutos?) de lectura", text):
                seen += 1
                self.assertEqual(word == "minuto", count == "1", f"{page}: {count} {word}")
        self.assertGreater(seen, 0, "ninguna página en español muestra tiempo de lectura")

    def test_autor_cabecera_objetivos_tactiles(self) -> None:
        wanted = {".author__urls a": False, ".masthead__brand .site-title": False}
        for _, selector, body in css_rules_in_context(css()):
            found = re.search(r"min-block-size:\s*(\d+)px", body)
            if not found or int(found.group(1)) < 24:
                continue
            for part in (p.strip() for p in selector.split(",")):
                if part in wanted:
                    wanted[part] = True
        self.assertEqual([k for k, ok in wanted.items() if not ok], [], "objetivos bajo 24 px")


    def test_navegacion_en_linea(self) -> None:
        rules = css_rules_in_context(css())
        def found(selector: str, prop: str, value: str, wide: bool) -> bool:
            for media, sel, body in rules:
                inside = any("min-width: 64em" in m or "min-width:64em" in m for m in media)
                if inside != wide or selector not in selector_parts(sel):
                    continue
                if re.search(rf"(?<![-\w]){prop}:\s*{value}\b", body):
                    return True
            return False
        # Bajo 64em, panel plegado; desde 64em, la MISMA regla en línea y sin botón.
        self.assertTrue(found(".masthead__nav .masthead__nav-list", "display", "none", wide=False))
        self.assertTrue(found(".masthead__nav .masthead__nav-list", "display", "flex", wide=True))
        self.assertTrue(found('.masthead__nav .masthead__nav-toggle[aria-expanded=true]~.masthead__nav-list', "display", "flex", wide=True)
                        or found('.masthead__nav .masthead__nav-toggle[aria-expanded="true"] ~ .masthead__nav-list', "display", "flex", wide=True),
                        "el panel abierto en estrecho quedaría en bloque al ensanchar")
        self.assertTrue(found(".masthead__nav .masthead__nav-toggle", "display", "none", wide=True))
        for page in ("index.html", "en/index.html"):
            links = re.findall(r'class="masthead__nav-link"', rendered(page))
            self.assertGreaterEqual(len(links), 2, page)

    def test_escala_y_lectura_fina(self) -> None:
        compiled = css()
        sizes = {}
        for level in (1, 2, 3, 4):
            found = re.search(rf"(?:^|[}};,]){{1}}h{level}\{{[^}}]*?font-size:\s*([\d.]+)em", compiled)
            self.assertIsNotNone(found, f"h{level} sin tamaño en em")
            sizes[level] = float(found.group(1))
        self.assertEqual(sizes, {1: 1.953, 2: 1.5625, 3: 1.25, 4: 1.125})
        rules = css_rules_in_context(compiled)
        def body_of(selector: str) -> str:
            return " ".join(b for _, sel, b in rules if selector in selector_parts(sel))
        notice = body_of(".page__content :is(.notice,.notice--primary,.notice--info,.notice--warning,.notice--success,.notice--danger)")
        self.assertRegex(notice, r"font-size:\s*\.875em")
        self.assertRegex(body_of(".page__content figcaption"), r"font-size:\s*\.8em")
        self.assertRegex(body_of(".toc__menu a"), r"hyphens:\s*manual")

    def test_tablas_leyenda_y_fondo(self) -> None:
        compiled = css()
        root = re.search(r":root\{[^}]*--fondo:\s*(#[0-9a-fA-F]{6})", compiled)
        self.assertIsNotNone(root, "--fondo sin definir: las sombras de las tablas caen en #fdfdfd")
        page_bg = re.search(r"html\{[^}]*background-color:\s*(#[0-9a-fA-F]{6})", compiled)
        self.assertIsNotNone(page_bg)
        self.assertEqual(root.group(1).lower(), page_bg.group(1).lower())
        rules = css_rules_in_context(compiled)
        wrapper = " ".join(b for _, sel, b in rules if sel.strip() == ".tabla-desliza")
        self.assertIn("var(--fondo", wrapper)
        self.assertRegex(wrapper, r"container-type:\s*inline-size")
        caption = " ".join(b for _, sel, b in rules if sel.replace(" ", "") == ".tabla-desliza>table>caption")
        self.assertRegex(caption, r"(?<![-\w])inline-size:\s*100cqi")
        self.assertRegex(caption, r"position:\s*sticky")


    def test_anatomia_del_post(self) -> None:
        checked = 0
        for lang, posts in posts_by_lang().items():
            for post in posts:
                url = str(post["permalink"])
                built = ("en" + url if lang == "en" and not url.startswith("/en/") else url).strip("/")
                text = (SITE / built / "index.html").read_text(encoding="utf-8")
                self.assertTrue('<div id="main" role="main" class="main--post">' in text, f"{url}: #main sin main--post")
                about = "/en/about/" if lang == "en" else "/about/"
                byline = re.search(rf'class="page__byline">.*?<a href="{re.escape(about)}" rel="author">', text, re.S)
                self.assertTrue(byline, f"{url}: sin firma compacta hacia {about}")
                self.assertTrue('class="author__name p-name"' in text, f"{url}: sin h-card del autor")
                checked += 1
        self.assertGreater(checked, 0)
        rules = css_rules_in_context(css())
        byline = " ".join(
            body for _, selector, body in rules if selector.strip() == ".page__byline"
        )
        self.assertRegex(
            byline,
            r"(?<![-\w])clear:\s*both",
            "la firma puede intentar fluir junto a .page__meta y desbordar en móvil",
        )
        def gutters(width: str) -> dict[str, str]:
            found: dict[str, str] = {}
            for media, selector, body in rules:
                if not any(f"min-width: {width}" in m or f"min-width:{width}" in m for m in media):
                    continue
                for prop in ("padding-inline-start", "padding-inline-end"):
                    value = re.search(rf"(?<![-\w]){prop}:\s*([\d.]+px)", body)
                    if value and selector.strip() in ("#main.main--post>.page", "#main.main--post > .page", ".page"):
                        found[f"{selector.strip().split()[-1].split('>')[-1]}:{prop}"] = value.group(1)
            return found
        for width, gutter in (("64em", "200px"), ("80em", "300px")):
            found = gutters(width)
            self.assertEqual(found.get(".page:padding-inline-start"), gutter, f"{width}: {found}")
            self.assertEqual(found.get(".page:padding-inline-end"), gutter, f"{width}: el índice cambió de ancho")
        order: dict[str, str] = {}
        for media, selector, body in rules:
            if any("min-width: 64em" in x for x in media):
                key = selector.replace(" ", "")
                order[key] = order.get(key, "") + ";" + body
        self.assertRegex(order.get("#main.main--post>.sidebar", ""), r"order:\s*2")
        self.assertRegex(order.get("#main.main--post", ""), r"flex-direction:\s*column")


    def test_portada_ultima_cucharada(self) -> None:
        grouped = posts_by_lang()
        for lang, prefix in (("es", ""), ("en", "en/")):
            home = rendered(prefix + "index.html")
            hero = re.search(r'id="home-latest-title"[^>]*>\s*<a href="([^"]+)"', home)
            self.assertIsNotNone(hero, f"{prefix}index.html sin hero de la última cucharada")
            newest = str(grouped[lang][0]["permalink"])
            expected = "/en" + newest if lang == "en" and not newest.startswith("/en/") else newest
            self.assertEqual(hero.group(1), expected, f"{prefix}index.html: el hero no es el post más reciente")
            grid = re.findall(r'<h2 class="archive__item-title[^"]*" itemprop="headline">\s*<a href="([^"]+)"', home)
            self.assertGreater(len(grid), 0)
            self.assertNotIn(expected, grid, "la grilla repite el post del hero")
            self.assertEqual(len(re.findall(r'fetchpriority="high"', home)), 1, f"{prefix}index.html: más de un LCP declarado")
            self.assertIn('class="author__name p-name"', home)
            self.assertRegex(home, r'href="https://mastodon\.social/[^"]+"[^>]*rel="[^"]*\bme\b')
            page2 = SITE / prefix / "page2" / "index.html"
            if page2.is_file():
                text = page2.read_text(encoding="utf-8")
                self.assertNotIn('id="home-latest-title"', text)
                main = text.split('id="main"', 1)[-1].split('class="search-content', 1)[0]
                titles = re.findall(r"<h1\b[^>]*>(.*?)</h1>", main, re.S)
                self.assertEqual(len(titles), 1, f"{prefix}page2: debe tener un solo h1")
                self.assertRegex(titles[0], r"\b2\b", f"{prefix}page2: el h1 no dice la página")
                self.assertNotIn("page__hero--overlay", text, f"{prefix}page2: conserva un hero de marca")
        rules = css_rules_in_context(css())
        teaser = " ".join(b for _, sel, b in rules if sel.strip() == ".home-latest .home__entries.entries-grid .archive__item-teaser")
        self.assertRegex(teaser, r"aspect-ratio:\s*2\s*/\s*1")
        self.assertRegex(teaser, r"max-height:\s*none")
        codera = [sel for _, sel, b in rules if ".codera-hero .page__hero--overlay" in sel and "background-image" in b]
        self.assertTrue(codera)
        for sel in codera:
            self.assertIn(":not(.page__hero--latest)", sel, "la imagen de marca se descargaría bajo el hero nuevo")


    def test_mapa_codera_acerca(self) -> None:
        image = "el-salvador-codera-hero"
        for prefix in ("", "en/"):
            about = rendered(prefix + "about/index.html")
            self.assertRegex(about, r'<body class="[^"]*\bcodera-hero\b', f"{prefix}about: sin la clase codera-hero")
            hero = re.search(r'<div class="page__hero--overlay"[^>]*style="[^"]*' + image + r'-2400x720\.webp', about)
            self.assertIsNotNone(hero, f"{prefix}about: el mapa no es su hero")
            # Sin leyenda: el mapa va solo con el título de la página (persona usuaria, 2026-10-18).
            self.assertNotIn("page__hero-caption", about, f"{prefix}about: el hero conserva una leyenda")
            home = rendered(prefix + "index.html")
            self.assertRegex(home, r'<meta property="og:image" content="[^"]*' + image + r'-og-1200x630\.webp"')
        shown = []
        for page in SITE.rglob("index.html"):
            rel = page.relative_to(SITE).as_posix()
            if rel in ("about/index.html", "en/about/index.html"):
                continue
            text = page.read_text(encoding="utf-8")
            body = text.split("<body", 1)[-1]
            if re.search(r'page__hero--overlay"[^>]*' + image, body):
                shown.append(rel)
        self.assertEqual(shown, [], f"el mapa se muestra fuera de «Acerca de»: {shown[:3]}")


    def test_botones_interaccion(self) -> None:
        rules = css_rules_in_context(css())
        family = {".btn", ".masthead__nav-link", ".page__taxonomy-item", ".pagination--pager", ".subscribe-rss__topic"}
        transition = [b for m, sel, b in rules if family <= set(selector_parts(sel)) and "transition-property" in b]
        self.assertTrue(transition, "sin transición común para botones y controles")
        for body in transition:
            props = re.search(r"transition-property:\s*([^;]+)", body).group(1)
            self.assertNotIn("all", props)
            self.assertIn("transform", props)
        # El anillo común de la familia es el del sistema de foco (invariante foco-unico).
        focus = [b for _, sel, b in rules if sel.strip() == ":focus-visible"]
        self.assertTrue(focus, "sin foco común")
        width = resolve_token(theme_tokens(rules)["claro"], "--focus-ring-width")
        self.assertGreaterEqual(float(width.removesuffix("px")), 2)
        for media, sel, body in rules:
            if "transform" not in body or not any(f in sel for f in family):
                continue
            chain = " ".join(media).replace(" ", "")
            if ":active" in sel or ":hover" in sel:
                self.assertIn("prefers-reduced-motion:no-preference", chain, sel)
            if ":hover" in sel:
                self.assertIn("hover:hover", chain, sel)
        self.assertTrue(any(sel.strip() == ".btn" and re.search(r"border-radius:\s*999px", b) for _, sel, b in rules))
        checked = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            share = text.split('<section class="page__share">', 1)
            if len(share) == 2:
                block = share[1].split("</section>", 1)[0]
                self.assertNotIn("fa-twitter\"", block, page)
                self.assertIn("fa-x-twitter", block, page)
            nav = text.split('<nav class="pagination pagination--post"', 1)
            if len(nav) == 2:
                block = nav[1].split("</nav>", 1)[0]
                self.assertNotIn('aria-disabled="true"', block, page)
                self.assertIn('class="pagination__title"', block, page)
                checked += 1
        self.assertGreater(checked, 0, "ningún post con «Anterior / Siguiente»")

    def test_fechas_en_idioma(self) -> None:
        english = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d")
        spanish = re.compile(r"\d{1,2} de (enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|octubre|noviembre|diciembre) de 20\d\d")
        seen = 0
        for page in SITE.rglob("index.html"):
            if "en" in page.relative_to(SITE).parts[:1]:
                continue
            text = re.sub(r"<(script|style)\b.*?</\1>", " ", page.read_text(encoding="utf-8"), flags=re.S)
            visible = re.sub(r"<[^>]+>", " ", text)
            self.assertIsNone(english.search(visible), f"{page}: fecha con mes en inglés")
            seen += bool(spanish.search(visible))
        self.assertGreater(seen, 0, "ninguna página en español muestra una fecha")


    def test_titulo_y_parrafo_alineados(self) -> None:
        prose = re.compile(r"\.page__content\s*>\s*(?::is\()?[^,{]*\bp\b")
        auto_start = re.compile(r"margin-left:\s*auto|margin-inline-start:\s*auto|margin-inline:\s*auto|margin:\s*[^;]*\bauto\b[^;]*\bauto\b")
        checked = 0
        for _, selector, body in css_rules_in_context(css()):
            if not prose.search(selector):
                continue
            checked += 1
            self.assertIsNone(auto_start.search(body), f"prosa centrada (sangría aparente tras los títulos): {selector}")
        self.assertGreater(checked, 0)


    def test_tablas_region_unica(self) -> None:
        nested = re.compile(r'role="region"[^>]*>(?:\s*<div\b[^>]*>)*\s*<div class="tabla-desliza"')
        wrapped = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            if 'class="tabla-desliza"' not in text:
                continue
            self.assertIsNone(nested.search(text), f"{page}: región dentro de región")
            self.assertNotIn("width:max-content;min-width:100%", text, page)
            for attrs, caption in re.findall(r'<div class="tabla-desliza"([^>]*)>\s*<table\b[^>]*>\s*<caption>(.*?)</caption>', text, re.S):
                wrapped += 1
                label = re.search(r'aria-label="([^"]*)"', attrs).group(1)
                plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", caption)).strip())
                self.assertEqual(html.unescape(label), plain, f"{page}: región sin el nombre de su leyenda")
        self.assertGreater(wrapped, 0, "ninguna tabla con leyenda: ¿cambió el plugin?")
        provenance = json.loads((ROOT / "assets" / "data" / "avaluos-ii-extension" / "provenance.json").read_text(encoding="utf-8"))
        sealed = {k: v for k, v in provenance["outputs_sha256"].items() if k.startswith("avaluos-ii-extension-")}
        self.assertTrue(sealed)
        for name, digest in sealed.items():
            self.assertEqual(hashlib.sha256((ROOT / "_includes" / name).read_bytes()).hexdigest(), digest,
                             f"{name}: el include sellado cambió; la corrección va en el HTML renderizado")


    def test_sin_jquery(self) -> None:
        self.assertFalse((SITE / "assets" / "js" / "main.min.js").exists(), "el artefacto sigue publicando main.min.js")
        pages = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            if "<script" not in text:
                continue
            self.assertNotIn("main.min.js", text, page)
            self.assertNotRegex(text, r'<script[^>]+src="[^"]*jquery', page)
            if "/assets/js/theme-toggle.js" in text:
                pages += 1
                self.assertIn("/assets/js/site-core.js", text, page)
        self.assertGreater(pages, 0)
        core = rendered("assets/js/site-core.js")
        for hook in (".author__urls-wrapper button", ".search-content", "nav.toc a", "header-link", "clipboard-copy-button", "showModal"):
            self.assertIn(hook, core, f"site-core.js no cubre {hook}")
        own = [p for p in (SITE / "assets" / "js").glob("*.js")] + [SITE / "assets" / "js" / "lunr" / "lunr-site.js"]
        for script in own:
            code = re.sub(r"/\*.*?\*/|//[^\n]*", "", script.read_text(encoding="utf-8", errors="ignore"), flags=re.S)
            self.assertIsNone(re.search(r"\bjQuery\b|(?<![\w.])\$\(", code), f"{script.name} usa jQuery")
        smooth = [m for m, sel, b in css_rules_in_context(css()) if re.search(r"scroll-behavior:\s*smooth", b) and sel.strip() == "html"]
        self.assertTrue(smooth, "sin desplazamiento suave")
        for media in smooth:
            self.assertIn("prefers-reduced-motion:no-preference", " ".join(media).replace(" ", ""))
        ui = (ROOT / "_data" / "ui-text.yml").read_text(encoding="utf-8")
        for key in ("results_found", "results_found_one"):
            for value in re.findall(rf"^\s*{key}\s*:\s*\"([^\"]*)\"", ui, re.M)[:2]:
                self.assertNotIn("(s)", value)


    def test_recursos_versionados(self) -> None:
        pinned = re.compile(r"/\d+\.\d+(?:\.\d+)?/|[-.][0-9a-f]{8,}\.(?:js|css)$")
        seen = 0
        for page in SITE.rglob("*.html"):
            text = page.read_text(encoding="utf-8", errors="ignore")
            refs = re.findall(r'<script\b[^>]*\bsrc="(/[^"]+)"', text)
            refs += re.findall(r'<link\b[^>]*\brel="stylesheet"[^>]*\bhref="(/[^"]+)"', text)
            for ref in refs:
                seen += 1
                path = ref.split("?", 1)[0]
                self.assertTrue("?v=" in ref or pinned.search(path), f"{page}: {ref} sin versión")
        self.assertGreater(seen, 0)


    def test_tokens_de_interfaz(self) -> None:
        rules = css_rules_in_context(css())
        def declared(selector: str) -> dict[str, str]:
            out: dict[str, str] = {}
            for media, sel, body in rules:
                if not media and sel.strip() == selector:
                    out.update({k: v.strip() for k, v in re.findall(r"(--[\w-]+):\s*([^;]+)", body)})
            return out
        root = declared(":root")
        night = {**root, **declared("html[data-theme=academic-night]")}
        names = ("--ui-paper", "--ui-surface", "--ui-ink", "--ui-link", "--ui-line", "--ui-strong-bg", "--ui-strong-fg")
        for name in names:
            self.assertIn(name, root, f"{name} sin valor claro")
            self.assertIn(name, declared("html[data-theme=academic-night]"), f"{name} sin valor oscuro")
        def resolve(table: dict[str, str], name: str) -> str:
            value = table[name]
            for _ in range(5):
                ref = re.fullmatch(r"var\((--[\w-]+)\)", value)
                if not ref:
                    break
                value = table[ref.group(1)]
            return value
        for theme, table in (("claro", root), ("oscuro", night)):
            for fg, bg in (("--ui-ink", "--ui-paper"), ("--ui-ink", "--ui-surface"), ("--ui-link", "--ui-surface"), ("--ui-strong-fg", "--ui-strong-bg")):
                a, b = resolve(table, fg), resolve(table, bg)
                self.assertRegex(a + b, r"^#[0-9a-fA-F]{6}#[0-9a-fA-F]{6}$", f"{theme}: {fg}/{bg} no resuelven a hex")
                self.assertGreaterEqual(contrast(a, b), 4.5, f"{theme}: {fg} {a} sobre {bg} {b}")
        # Cascada: por selector y propiedad gana la última declaración (las del tema
        # quedan antes en el CSS compilado); esa tiene que ser un token.
        components = (".page__share .btn", ".page__share .btn:hover", ".pagination__label",
                      ".page__taxonomy-item", ".page__taxonomy-item:hover")
        last: dict[tuple[str, str], str] = {}
        for media, sel, body in rules:
            for part in selector_parts(sel):
                if part in components and not media:
                    for prop, value in re.findall(r"(?<![-\w])(color|background|background-color|border-color|border):\s*([^;]+)", body):
                        last[(part, prop)] = value.strip()
                if "academic-night" in part and any(part.endswith(c) for c in components):
                    self.fail(f"regla por tema: {part}")
        self.assertTrue(last)
        for (part, prop), value in last.items():
            if re.fullmatch(r"transparent|rgba\(0,\s*0,\s*0,\s*0\)", value):
                continue
            self.assertNotRegex(value, r"#[0-9a-fA-F]{3,6}\b|rgba?\(", f"{part} {prop}: color literal {value}")


    def test_sass_sin_import(self) -> None:
        sources = [ROOT / "assets" / "css" / "main.scss"] + sorted((ROOT / "_sass").rglob("*.scss"))
        for path in sources:
            code = re.sub(r"/\*.*?\*/|//[^\n]*", "", path.read_text(encoding="utf-8"), flags=re.S)
            self.assertNotRegex(code, r"(?m)^\s*@import\b", f"{path.relative_to(ROOT)} usa @import")
        main = (ROOT / "assets" / "css" / "main.scss").read_text(encoding="utf-8")
        self.assertRegex(main, r'@use "minimal-mistakes" as \* with \(')
        entry = (ROOT / "_sass" / "minimal-mistakes.scss").read_text(encoding="utf-8")
        self.assertIn('@forward "minimal-mistakes/variables"', entry)
        for gone in ("vendor/susy", "vendor/breakpoint", "vendor/magnific-popup"):
            self.assertFalse((ROOT / "_sass" / "minimal-mistakes" / gone).exists(), gone)
        skins = sorted(p.name for p in (ROOT / "_sass" / "minimal-mistakes" / "skins").glob("*.scss"))
        self.assertEqual(skins, ["_contrast.scss"])
        self.assertRegex((ROOT / "_config.yml").read_text(encoding="utf-8"), r'(?m)^minimal_mistakes_skin:\s*"contrast"')
        self.assertNotIn(".mfp-", css(), "quedaron reglas de Magnific Popup")
        self.assertFalse((SITE / "en" / "assets" / "css" / "main.css").exists(), "CSS huérfano del tema en /en/")
        ci = (ROOT / ".gitlab-ci.yml").read_text(encoding="utf-8")
        self.assertRegex(ci, r"(?m)^\s*- ruby scripts/verify_sass_strict\.rb\s*$")

    def test_destacados_del_tema(self) -> None:
        rules = css_rules_in_context(css())
        tables = theme_tokens(rules)
        for name in ("--callout-bg", "--callout-ink", "--quote-rule", "--accent-info"):
            self.assertIn(name, tables["claro"], f"{name} sin definir: los destacados no tienen tokens de tema")
        for theme, table in tables.items():
            bg, ink = resolve_token(table, "--callout-bg"), resolve_token(table, "--callout-ink")
            self.assertGreaterEqual(contrast(ink, bg), 4.5, f"{theme}: texto {ink} sobre {bg}")
            self.assertGreaterEqual(contrast(resolve_token(table, "--callout-ink"), resolve_token(table, "--ui-paper")), 4.5, f"{theme}: cita")
            for accent in ("--accent-primary", "--accent-info", "--accent-warning", "--accent-success", "--accent-danger", "--accent-audio", "--quote-rule"):
                self.assertGreaterEqual(contrast(resolve_token(table, accent), bg if accent != "--quote-rule" else resolve_token(table, "--ui-paper")), 3.0, f"{theme}: {accent}")
        self.assertNotEqual(tables["claro"]["--callout-bg"], tables["oscuro"]["--callout-bg"], "el aviso no cambia con el tema")
        last: dict[tuple[str, str], str] = {}
        boxes = (".page__content blockquote", ".page__content :is(.notice,.notice--primary,.notice--info,.notice--warning,.notice--success,.notice--danger)")
        for media, selector, body in rules:
            for part in selector_parts(selector):
                if part.replace(" ", "") in {b.replace(" ", "") for b in boxes} and not media:
                    for prop, value in re.findall(r"(?<![-\w])(background|background-color|margin-inline|border-left):\s*([^;]+)", body):
                        last[(part.replace(" ", ""), prop)] = value.strip()
        quote = ".page__contentblockquote"
        self.assertEqual(last.get((quote, "margin-inline")), "0", "la cita vuelve a llevar sangría")
        self.assertIn(last.get((quote, "background")), ("transparent", "rgba(0,0,0,0)"))
        for (part, prop), value in last.items():
            self.assertNotRegex(value.lower(), r"#343746|#bd93f9|#6272a4", f"{part} {prop}: superficie Dracula")
        # Ningún componente alojado en un destacado conserva colores pensados para Dracula.
        for _, selector, body in rules:
            if "thesis-coordinate-audit" in selector:
                self.assertNotRegex(body.lower(), r"#343746|#2b2e3b|#3d4050|#44475a|#8be9fd|#f8f8f2", f"{selector}: color Dracula")


    def test_ficha_autor_acerca(self) -> None:
        checked = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            card = re.search(r'<div itemscope itemtype="https://schema.org/Person" class="h-card">(.*?)<div class="author__urls-wrapper">', text, re.S)
            if not card:
                continue
            checked += 1
            about = "/en/about/" if page.relative_to(SITE).parts[:1] == ("en",) else "/about/"
            avatar = re.search(r'<div class="author__avatar">\s*<a ([^>]*)>', card.group(1))
            name = re.search(r'<p class="author__name p-name"[^>]*>\s*<a ([^>]*)>', card.group(1))
            self.assertIsNotNone(name, page)
            self.assertIn(f'href="{about}"', name.group(1), f"{page}: el nombre no lleva a {about}")
            self.assertRegex(name.group(1), r'class="u-url"')
            self.assertRegex(name.group(1), r'rel="me"')
            if avatar:
                self.assertIn(f'href="{about}"', avatar.group(1), f"{page}: la foto no lleva a {about}")
                self.assertIn('tabindex="-1"', avatar.group(1), f"{page}: la foto repite la parada de tabulación")
        self.assertGreater(checked, 0, "ninguna página con ficha del autor")

    def test_prosa_justificada_tesis(self) -> None:
        checked = 0
        for slug in ("replica-tesis-establecimientos-educacionales", "extender-tesis-no-es-agregar-anos"):
            for prefix in ("", "en/"):
                rel = f"{prefix}datos/educacion/politica-publica/{slug}/index.html"
                body = BodyParagraphs()
                body.feed(rendered(rel))
                self.assertGreater(len(body.paragraphs), 10, f"{rel}: no se encontró la prosa del cuerpo")
                loose = [text.strip()[:60] for classes, text in body.paragraphs if not {"text-justify", "small", "table-caption"} & classes]
                self.assertEqual(loose, [], f"{rel}: párrafos sin justificar")
                checked += 1
        self.assertEqual(checked, 4)

    def test_tablas_cifras_alineadas(self) -> None:
        css = (SITE / "assets" / "css" / "main.css").read_text(encoding="utf-8")
        rule = re.search(r"\.page__content table :is\(td, ?th\)\.num\s*\{([^}]*)\}", css)
        self.assertIsNotNone(rule, "falta la regla .num en main.css")
        self.assertRegex(rule.group(1), r"text-align:\s*end")
        self.assertRegex(rule.group(1), r"tabular-nums")
        self.assertNotIn("#f7e9e4", css, "el realce de fila conserva el rosado de la cabecera roja")
        columns = cells_marked = 0
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            if "main--post" not in text:
                continue
            parser = TableCells()
            parser.feed(text)
            for table in parser.tables:
                if table["spans"]:
                    continue
                body = [row for section, row in table["rows"] if section == "tbody"]
                head = [row for section, row in table["rows"] if section == "thead"]
                width = max((len(row) for row in body), default=0)
                for col in range(width):
                    values = [row[col] for row in body if col < len(row) and row[col][1].strip()]
                    numeric = [cell for cell in values if as_number(cell[1]) is not None]
                    is_numeric = col > 0 and len(numeric) >= 2 and len(numeric) >= 0.6 * len(values)
                    for classes, value in values:
                        marked = "num" in classes
                        if is_numeric and as_number(value) is not None:
                            self.assertTrue(marked, f"{page}: cifra sin alinear en la columna {col}: {value!r}")
                            cells_marked += 1
                        if marked:
                            self.assertTrue(is_numeric, f"{page}: columna {col} marcada sin ser numérica: {value!r}")
                    if is_numeric:
                        columns += 1
                        for row in head:
                            if col < len(row):
                                self.assertIn("num", row[col][0], f"{page}: encabezado de la columna {col} sin alinear")
        self.assertGreater(columns, 0, "ninguna columna numérica: el detector no encontró tablas")
        self.assertGreater(cells_marked, 0)

    def test_foco_unico(self) -> None:
        rules = css_rules_in_context(css())
        system = [(m, b) for m, sel, b in rules if sel.strip() == ":focus-visible"]
        self.assertEqual(len(system), 1, "debe haber exactamente una regla de anillo de teclado")
        media, body = system[0]
        self.assertEqual(media, (), "el sistema de foco no puede depender de una media query")
        compact = re.sub(r"\s+", "", body)
        self.assertIn("outline:var(--focus-ring-width)solidvar(--focus-ring)!important", compact)
        self.assertIn("outline-offset:var(--focus-ring-offset)!important", compact)
        for _, sel, body in rules:
            declarations = re.findall(r"(?:^|;)\s*(outline(?:-[a-z]+)?)\s*:\s*([^;]+)", body)
            if not declarations or sel.strip() == ":focus-visible":
                continue
            if ":focus-visible" in sel:
                self.fail(f"{sel}: declara su propio anillo de teclado: {declarations}")
            if ":focus" in sel:
                for prop, value in declarations:
                    if value.strip() in ("0", "none"):
                        continue  # reset al pulsar; el teclado lo cubre :focus-visible
                    literal = re.sub(r"var\(--focus-ring[\w-]*\)|\b\d+(?:\.\d+)?px\b|\bsolid\b|\s|!important", "", value)
                    self.assertEqual(literal, "", f"{sel}: {prop} usa un valor fuera de los tokens: {value}")
        tokens = theme_tokens(rules)
        light = resolve_token(tokens["claro"], "--focus-ring")
        dark = resolve_token(tokens["oscuro"], "--focus-ring")
        on_dark = resolve_token(tokens["claro"], "--focus-ring-on-dark")
        self.assertEqual(light.lower(), "#1b2a41", "C5: el anillo claro es el navy de la identidad")
        self.assertEqual(dark.lower(), on_dark.lower())
        self.assertGreaterEqual(float(resolve_token(tokens["claro"], "--focus-ring-width").removesuffix("px")), 2)
        paper = resolve_token(tokens["claro"], "--ui-paper")
        night = resolve_token(tokens["oscuro"], "--ui-paper")
        for ring, ground, name in ((light, paper, "papel"), (dark, night, "fondo nocturno"), (on_dark, "#090b18", "sombra de portada")):
            self.assertGreaterEqual(contrast(ring, ground), 3, f"anillo {ring} sobre {name} {ground}")
        for _, sel, body in rules:
            for prop, value in re.findall(r"(?:^|;)\s*(transition(?:-property)?)\s*:\s*([^;]+)", body):
                names = [part.strip().split()[0] for part in value.split(",") if part.strip()]
                self.assertFalse({"all", "outline", "outline-color", "outline-offset", "outline-width"} & set(names),
                                 f"{sel}: {prop} anima el anillo de foco: {value}")
        surfaces = [sel for _, sel, b in rules if "--focus-ring:var(--focus-ring-on-dark)" in re.sub(r"\s+", "", b)]
        joined = " ".join(surfaces)
        for surface in (".page__hero--overlay", ".page__footer", ".lightbox", "pre", "html[data-theme=academic-night]"):
            self.assertIn(surface, joined, f"superficie oscura sin el anillo neón: {surface}")

    def test_citas_objetivos_tactiles(self) -> None:
        rules = css_rules_in_context(css())
        px_re = r"(?:2[4-9]|[3-9]\d)px|(?:1\.[5-9]|[2-9](?:\.\d+)?)rem"
        targets = {".page__content a.footnote": False, ".page__content .reversefootnote": False}
        for _, sel, body in rules:
            parts = set(selector_parts(sel))
            has_w = bool(re.search(rf"min-(?:inline-size|width):\s*(?:{px_re})\b", body))
            has_h = bool(re.search(rf"min-(?:block-size|height):\s*(?:{px_re})\b", body))
            if not (has_w and has_h):
                continue
            for key in list(targets):
                if key in parts:
                    targets[key] = True
        for key, ok in targets.items():
            self.assertTrue(ok, f"{key}: sin objetivo táctil mínimo >= 24 px (WCAG 2.5.8)")

    def test_capsulas_didacticas_accesibles(self) -> None:
        js = re.sub(r"/\*.*?\*/|//[^\n]*", "", rendered("assets/js/gloss-terms.js"), flags=re.S)
        for token in ("pointerdown", "focusin", "visualViewport", "fc-bubble__close", ".focus()", "aria-controls"):
            self.assertIn(token, js, f"gloss-terms.js sin soporte para {token}")
        rules = css_rules_in_context(css())
        last_pos = None
        for media, sel, body in rules:
            if not media and ".page__content .fc-gloss.is-open .fc-bubble" in selector_parts(sel):
                m = re.search(r"position:\s*([a-z-]+)", body)
                if m:
                    last_pos = m.group(1)
        self.assertEqual(last_pos, "fixed", ".fc-bubble abierta debe terminar con position: fixed fuera del flujo")
        close_btn_sized = any(
            ".fc-bubble__close" in sel
            and re.search(r"min-(?:inline-size|width):\s*(?:3[2-9]|[4-9]\d)px\b", body)
            and re.search(r"min-(?:block-size|height):\s*(?:3[2-9]|[4-9]\d)px\b", body)
            for _, sel, body in rules
        )
        self.assertTrue(close_btn_sized, ".fc-bubble__close debe medir al menos 32x32 px")
        for page in SITE.rglob("index.html"):
            text = page.read_text(encoding="utf-8")
            self.assertNotIn("window.__fcGlossInit", text, f"{page}: script inline duplicado sombrea gloss-terms.js")

    def test_toc_nocturno_identidad(self) -> None:
        rules = css_rules_in_context(css())
        tokens = theme_tokens(rules)["oscuro"]
        bg_hex = resolve_token(tokens, "--night-toc-active-bg")
        text_hex = resolve_token(tokens, "--night-toc-active-text")
        border_hex = resolve_token(tokens, "--night-toc-active-border")
        layer_hex = resolve_token(tokens, "--night-layer")
        self.assertNotIn(bg_hex.lower(), {"#f2c7cc", "#ff8a99"}, "TOC nocturno conserva fondo rosado de la skin roja")
        self.assertNotIn(border_hex.lower(), {"#f2c7cc", "#ff8a99"}, "TOC nocturno conserva borde rosado de la skin roja")
        self.assertGreaterEqual(contrast(text_hex, bg_hex), 4.5, f"TOC nocturno texto {text_hex} sobre {bg_hex}")
        self.assertGreaterEqual(contrast(border_hex, layer_hex), 3.0, f"TOC nocturno borde {border_hex} sobre {layer_hex}")
        toc_wired = any(
            "academic-night" in sel and ".toc" in sel and "active" in sel
            and "var(--night-toc-active-bg)" in body and "var(--night-toc-active-text)" in body
            for _, sel, body in rules
        )
        self.assertTrue(toc_wired, "el selector activo del TOC nocturno no consume --night-toc-active-bg/text")

    def test_como_citar_copiable(self) -> None:
        rules = css_rules_in_context(css())
        aligned = any(
            ".como-citar p" in sel and re.search(r"text-align:\s*(?:start|left)\b", body)
            for _, sel, body in rules
        )
        self.assertTrue(aligned, ".como-citar p debe alinear al inicio para evitar ríos ante la URL")
        core = re.sub(r"/\*.*?\*/|//[^\n]*", "", rendered("assets/js/site-core.js"), flags=re.S)
        self.assertIn("como-citar__copy", core, "site-core.js debe gestionar el botón de copia de .como-citar")
        self.assertIn("como-citar__status", core, "site-core.js debe anunciar estado accesible (WCAG 4.1.3)")
        sample = rendered("datos/educacion/politica-publica/extender-tesis-no-es-agregar-anos/index.html")
        self.assertIn('class="como-citar__copy"', sample, "Post II renderizado sin botón de copia en .como-citar")
        self.assertIn('role="status"', sample, "Post II renderizado sin región aria-live status en .como-citar")

    def test_lightbox_svg_y_nocturno(self) -> None:
        core = re.sub(r"/\*.*?\*/|//[^\n]*", "", rendered("assets/js/site-core.js"), flags=re.S)
        self.assertIn("a[href$='.svg']", core, "site-core.js lightbox() debe incluir enlaces a[href$='.svg']")
        rules = css_rules_in_context(css())
        dark_img = any(
            "academic-night" in sel and ".lightbox__img" in sel
            and re.search(r"background(?:-color)?:\s*var\(--ui-surface\)", body)
            for _, sel, body in rules
        )
        self.assertTrue(dark_img, ".lightbox__img debe usar background: var(--ui-surface) en academic-night")

    def test_columna_editorial_estable(self) -> None:
        compiled = css()
        prop_block = re.search(r"@property\s+--editorial-col\s*\{([^}]*)\}", compiled)
        self.assertIsNotNone(prop_block, "falta @property --editorial-col para heredar el ancho resuelto en px")
        self.assertIn("<length>", prop_block.group(1))
        self.assertRegex(prop_block.group(1), r"inherits:\s*true")
        rules = css_rules_in_context(compiled)
        content_sets_col = any(
            not media and sel.strip() == ".page__content"
            and re.search(r"--editorial-col:\s*var\(--measure\)", body)
            for media, sel, body in rules
        )
        self.assertTrue(content_sets_col, ".page__content debe fijar --editorial-col: var(--measure)")
        rail_bodies = [
            (sel, body) for media, sel, body in rules
            if not media and ".page__content" in sel and "var(--editorial-col" in body
        ]
        self.assertTrue(rail_bodies, "ninguna regla de .page__content consume var(--editorial-col)")
        joined_selectors = " ".join(sel for sel, _ in rail_bodies)
        for must_cover in ("h2", "h3", "figure", ".tabla-desliza", ".footnotes", "details"):
            self.assertIn(must_cover, joined_selectors, f"riel editorial no cubre {must_cover}")
        for wide_stage in (".territorial-evidence", ".evidence-carousel", ".rag-knowledge-graph", ".post5-launch-card"):
            self.assertNotIn(wide_stage, joined_selectors, f"escenario ancho {wide_stage} no debe acotarse al riel editorial")
        headings_balanced = any(
            ".page__content" in sel and "h2" in sel and "h3" in sel
            and re.search(r"text-wrap:\s*balance", body)
            and "scroll-margin-top:" in body
            for _, sel, body in rules
        )
        self.assertTrue(headings_balanced, "h2/h3 en .page__content requieren text-wrap: balance y scroll-margin-top")

    def test_lightbox_cine_y_fallback(self) -> None:
        include = ROOT / "_includes" / "cinema-video.html"
        self.assertTrue(include.is_file(), "falta _includes/cinema-video.html")
        core = re.sub(r"/\*.*?\*/|//[^\n]*", "", rendered("assets/js/site-core.js"), flags=re.S)
        for token in (".cinema-trigger", "lightbox--cinema", "data-video-dark", "data-video-light", "prefers-reduced-motion", "showModal", "video.load()", "muted", ":scope > picture > img"):
            self.assertIn(token, core, f"site-core.js sin soporte Modo Cine para {token}")
        mp4s = sorted((SITE / "assets" / "images").rglob("*.mp4"))
        self.assertTrue(mp4s, "se esperaban animaciones .mp4 en _site/assets/images/")
        for mp4 in mp4s:
            data = mp4.read_bytes()
            pos, atoms = 0, []
            while pos + 8 <= len(data):
                sz = int.from_bytes(data[pos:pos + 4], "big")
                typ = data[pos + 4:pos + 8].decode("latin1")
                if sz < 8:
                    break
                atoms.append(typ)
                pos += sz
            self.assertIn("moov", atoms, f"{mp4.name} sin átomo moov")
            self.assertIn("mdat", atoms, f"{mp4.name} sin átomo mdat")
            self.assertLess(
                atoms.index("moov"),
                atoms.index("mdat"),
                f"{mp4.name} debe tener moov antes de mdat (+faststart) para arranque web/móvil",
            )
        rules = css_rules_in_context(css())
        has_cinema_dialog = any(".lightbox--cinema" in sel for _, sel, _ in rules)
        self.assertTrue(has_cinema_dialog, "main.css sin reglas .lightbox--cinema")
        hidden_print = any(
            any("print" in m for m in media) and ".cinema-bar" in sel and re.search(r"display:\s*none", body)
            for media, sel, body in rules
        )
        hidden_nojs = any(
            ".no-js" in sel and ".cinema-bar" in sel and re.search(r"display:\s*none", body)
            for _, sel, body in rules
        )
        self.assertTrue(hidden_print, ".cinema-bar debe ocultarse en @media print")
        self.assertTrue(hidden_nojs, ".cinema-bar debe ocultarse bajo .no-js")
        feed_plugin = (ROOT / "_plugins" / "julia_feed.rb").read_text(encoding="utf-8")
        self.assertIn("cinema-bar", feed_plugin, "_plugins/julia_feed.rb debe sanear .cinema-bar en RSS")


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
