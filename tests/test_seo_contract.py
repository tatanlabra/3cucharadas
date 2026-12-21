#!/usr/bin/env python3
"""Falsifiable SEO & performance hygiene contract over the built Jekyll artifact.

Born from the 2026-12-20 SEO audit of https://3cucharadas.cl.
Verified RED against the pre-fix `_site` build and GREEN after fixes.
"""

from __future__ import annotations

import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


SITE = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path("_site").resolve()
NS = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "xhtml": "http://www.w3.org/1999/xhtml",
}


class PageSeoParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self._cur_h: str | None = None
        self._cur_h_text = ""
        self.headings: list[tuple[str, str]] = []
        self.metas: list[dict[str, str | None]] = []
        self.links: list[dict[str, str | None]] = []
        self.imgs: list[dict[str, str | None]] = []
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._cur_jsonld = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._cur_h = tag
            self._cur_h_text = ""
        elif tag == "meta":
            self.metas.append(d)
        elif tag == "link":
            self.links.append(d)
        elif tag == "img":
            self.imgs.append(d)
        elif tag == "script" and d.get("type") == "application/ld+json":
            self._in_jsonld = True
            self._cur_jsonld = ""

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == self._cur_h:
            self.headings.append((tag, " ".join(self._cur_h_text.split())))
            self._cur_h = None
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append(self._cur_jsonld.strip())

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._cur_h:
            self._cur_h_text += data
        if self._in_jsonld:
            self._cur_jsonld += data


def sitemap_entries() -> list[tuple[str, list[tuple[str, str]]]]:
    root = ET.fromstring((SITE / "sitemap.xml").read_text(encoding="utf-8"))
    out = []
    for url_el in root.findall("sm:url", NS):
        loc = url_el.findtext("sm:loc", default="", namespaces=NS).strip()
        alts = [
            (el.attrib.get("hreflang", ""), el.attrib.get("href", ""))
            for el in url_el.findall("xhtml:link", NS)
        ]
        out.append((loc, alts))
    return out


def url_to_file(url: str) -> Path:
    path = urlparse(url).path
    if path.endswith("/"):
        return SITE / path.lstrip("/") / "index.html"
    return SITE / path.lstrip("/")


def parse_page(path: Path) -> PageSeoParser:
    p = PageSeoParser()
    p.feed(path.read_text(encoding="utf-8"))
    return p


class SeoContractTest(unittest.TestCase):
    def test_no_spurious_en_sitemap_or_robots(self) -> None:
        self.assertTrue((SITE / "sitemap.xml").is_file(), "sitemap.xml faltante en raíz")
        self.assertTrue((SITE / "robots.txt").is_file(), "robots.txt faltante en raíz")
        self.assertFalse((SITE / "en" / "sitemap.xml").exists(), "jekyll-sitemap publicó /en/sitemap.xml espurio")
        self.assertFalse((SITE / "en" / "robots.txt").exists(), "jekyll-sitemap publicó /en/robots.txt espurio")
        sitemap_text = (SITE / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn('hreflang="en"', sitemap_text)

    def test_home_lcp_preload_and_lazy_lunr(self) -> None:
        for prefix, store_path in (("", "/search-store.js"), ("en/", "/en/search-store.js")):
            html = (SITE / f"{prefix}index.html").read_text(encoding="utf-8")
            self.assertRegex(
                html,
                r'<link rel="preload" as="image" href="/assets/images/heroes-v2/[^"]+"',
                f"{prefix}index.html sin preload del hero LCP",
            )
            self.assertNotRegex(
                html,
                rf'<script[^>]*\ssrc="{re.escape(store_path)}\?v=\d+"',
                f"{prefix}index.html carga search-store.js ansiosamente",
            )
            self.assertNotRegex(
                html,
                r'<script[^>]*\ssrc="/assets/js/lunr/lunr\.min\.js\?v=\d+"',
                f"{prefix}index.html carga lunr.min.js ansiosamente",
            )
            self.assertRegex(html, rf'data-search-store="{re.escape(store_path)}\?v=\d+"')
            self.assertRegex(html, r'data-lunr-src="/assets/js/lunr/lunr\.min\.js\?v=\d+"')
            for script in ("site-core.js", "theme-toggle.js", "site-nav.js", "motion.js", "gloss-terms.js", "lunr-site.js"):
                self.assertRegex(
                    html,
                    rf'<script[^>]+src="[^"]*/{re.escape(script)}\?v=\d+"[^>]*\bdefer\b',
                    f"{prefix}index.html: {script} sin defer",
                )

    def test_unique_titles_and_descriptions(self) -> None:
        titles: dict[str, list[str]] = {}
        descs: dict[str, list[str]] = {}
        too_long: list[tuple[str, int, str]] = []
        for loc, _ in sitemap_entries():
            f = url_to_file(loc)
            self.assertTrue(f.is_file(), f"URL en sitemap sin HTML: {loc} -> {f}")
            p = parse_page(f)
            title = " ".join(p.title.split())
            desc = next(
                (m.get("content") or "" for m in p.metas if (m.get("name") or "").lower() == "description"),
                "",
            ).strip()
            self.assertTrue(title, f"Sin <title>: {loc}")
            self.assertTrue(desc, f"Sin meta description: {loc}")
            titles.setdefault(title, []).append(loc)
            descs.setdefault(desc, []).append(loc)
            if "/catastro_sii_brecha/" not in loc and "/vaciamiento_escolar_cuidados/" not in loc:
                if len(title) > 65:
                    too_long.append((loc, len(title), title))

        dup_titles = {k: v for k, v in titles.items() if len(v) > 1}
        dup_descs = {k: v for k, v in descs.items() if len(v) > 1}
        self.assertEqual(dup_titles, {}, f"Títulos duplicados: {dup_titles}")
        self.assertEqual(dup_descs, {}, f"Descripciones duplicadas: {dup_descs}")
        self.assertEqual(too_long, [], f"Títulos > 65 caracteres: {too_long[:5]}")

        home_es = " ".join(parse_page(SITE / "index.html").title.split())
        home_en = " ".join(parse_page(SITE / "en" / "index.html").title.split())
        self.assertGreaterEqual(len(home_es), 30, f"Título portada ES demasiado corto: {home_es}")
        self.assertGreaterEqual(len(home_en), 30, f"Título portada EN demasiado corto: {home_en}")
        self.assertNotEqual(home_es, home_en)

        en_404 = " ".join(parse_page(SITE / "en" / "404.html").title.split())
        self.assertIn("Page not found", en_404)

    def test_canonical_hreflang_and_og_localization(self) -> None:
        for loc, alts in sitemap_entries():
            p = parse_page(url_to_file(loc))
            canon = next(
                (l.get("href") for l in p.links if "canonical" in (l.get("rel") or "").split()),
                None,
            )
            self.assertEqual(canon, loc, f"Canónica no auto-referenciada en {loc}: {canon}")
            if len(alts) > 1:
                html_alts = {
                    (l.get("hreflang"), l.get("href"))
                    for l in p.links
                    if "alternate" in (l.get("rel") or "").split() and l.get("hreflang")
                }
                for pair in alts:
                    self.assertIn(pair, html_alts, f"Falta hreflang {pair} en {loc}")

        en_home_html = (SITE / "en" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("Mapa oscuro estilo codera", en_home_html)

    def test_structured_data_and_og_completeness(self) -> None:
        missing_ld: list[str] = []
        for loc, _ in sitemap_entries():
            p = parse_page(url_to_file(loc))
            if not p.jsonld:
                missing_ld.append(loc)
                continue
            types: list[str] = []
            for raw in p.jsonld:
                obj = json.loads(raw)
                if isinstance(obj, dict) and "@graph" in obj:
                    types.extend(n.get("@type", "") for n in obj["@graph"] if isinstance(n, dict))
                elif isinstance(obj, dict):
                    types.append(obj.get("@type", ""))
            if "/anexo-metodologico/" in loc:
                self.assertIn("TechArticle", types, f"Anexo sin TechArticle: {loc}")
                self.assertIn("BreadcrumbList", types, f"Anexo sin BreadcrumbList: {loc}")
            if "BlogPosting" in types:
                self.assertIn("BreadcrumbList", types, f"Post sin BreadcrumbList: {loc}")

        self.assertEqual(missing_ld, [], f"Páginas del sitemap sin JSON-LD: {missing_ld}")

        met_html = (SITE / "catastro_sii_brecha" / "metodologia.html").read_text(encoding="utf-8")
        self.assertIn('property="og:image"', met_html)
        self.assertIn('name="twitter:card"', met_html)
        self.assertIn('"TechArticle"', met_html)

        en_home_html = (SITE / "en" / "index.html").read_text(encoding="utf-8")
        self.assertNotIn("Economista · servidor público", en_home_html)

    def test_heading_hierarchy_and_image_attributes(self) -> None:
        skips: list[tuple[str, str, str]] = []
        missing_dims: list[tuple[str, str]] = []
        missing_alt: list[tuple[str, str]] = []
        for loc, _ in sitemap_entries():
            p = parse_page(url_to_file(loc))
            h1s = [t for tag, t in p.headings if tag == "h1"]
            self.assertEqual(len(h1s), 1, f"{loc}: esperaba 1 h1, encontré {len(h1s)}")
            levels = [int(tag[1]) for tag, _ in p.headings]
            for i in range(1, len(levels)):
                if levels[i] - levels[i - 1] > 1:
                    skips.append((loc, f"h{levels[i - 1]}->h{levels[i]}", p.headings[i][1][:40]))
            for img in p.imgs:
                src = img.get("src") or ""
                if "alt" not in img:
                    missing_alt.append((loc, src))
                if src.startswith("/assets/") and (not img.get("width") or not img.get("height")):
                    missing_dims.append((loc, src))

        self.assertEqual(skips, [], f"Saltos de encabezado: {skips}")
        self.assertEqual(missing_alt, [], f"Imágenes sin atributo alt: {missing_alt}")
        self.assertEqual(missing_dims, [], f"Imágenes locales sin width/height: {missing_dims[:10]}")

    def test_footer_links_sitemap_and_teaser_sizes(self) -> None:
        es_home = (SITE / "index.html").read_text(encoding="utf-8")
        en_home = (SITE / "en" / "index.html").read_text(encoding="utf-8")
        self.assertIn('href="/sitemap/"', es_home)
        self.assertIn('href="/en/sitemap/"', en_home)
        self.assertNotIn(', 384px"', es_home)

    def test_logo_aspect_ratio_css_and_ai_crawling_policy(self) -> None:
        css_text = (SITE / "assets" / "css" / "main.css").read_text(encoding="utf-8")
        logo_rule = re.search(r"\.site-logo img\{([^}]+)\}", css_text)
        self.assertIsNotNone(logo_rule, "No se encontró regla .site-logo img en main.css")
        body = logo_rule.group(1)
        self.assertIn("max-height:2rem", body)
        self.assertIn("width:auto", body, ".site-logo img sin width:auto deforma el logo con width=128")
        self.assertIn("height:auto", body, ".site-logo img sin height:auto")

        robots = (SITE / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Allow: /", robots)
        self.assertNotIn("Disallow: /", robots)
        self.assertIn("GPTBot", robots)
        self.assertIn("ClaudeBot", robots)
        self.assertIn("ai-train=yes", robots)

        llms_path = SITE / "llms.txt"
        self.assertTrue(llms_path.is_file(), "Falta /llms.txt en el sitio construido")
        self.assertFalse((SITE / "en" / "llms.txt").exists(), "/en/llms.txt duplicado")
        llms = llms_path.read_text(encoding="utf-8")
        self.assertIn("# 3 Cucharadas", llms)
        self.assertIn("https://3cucharadas.cl/sitemap.xml", llms)
        self.assertGreater(llms.count("https://3cucharadas.cl/"), 20)


if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]], verbosity=2)
