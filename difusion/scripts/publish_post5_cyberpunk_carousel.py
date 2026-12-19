#!/usr/bin/env python3
"""Publish the 6-slide Dark Cyberpunk carousel for Post V to Bluesky and Mastodon
as a 2-post thread (slides 1-4 on root + slides 5-6 on reply) with full alt-texts.

Default mode is --dry-run (100% read-only; zero network writes).
Live publishing requires explicit --live after human confirmation.

Safety guarantees:
  - Bluesky: uploads 6 PNG blobs with 4:5 aspect ratio + alt-texts, resolves @condatos.cl
    mention facet, #DatosAbiertos hashtag facet, and clickable Link facet on short anchor.
  - Mastodon: uploads ALL 6 media attachments via POST /api/v2/media BEFORE creating any
    status. If the token lacks write:media (HTTP 403), aborts cleanly with 0 statuses posted.
  - X: no API credentials on host; prints ready-to-paste 2-tweet thread + media paths.
  - State ledger saved to difusion/state/post5-cyberpunk-carousel.json to avoid duplicates.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timezone
from pathlib import Path

REPO = Path("/home/ende/Descargas/programaciones/activos/3cucharadas")
DIFUSION_SRC = REPO / "difusion/src"
if str(DIFUSION_SRC) not in sys.path:
    sys.path.insert(0, str(DIFUSION_SRC))

from cucharadas_difusion.networks import BlueskyClient, load_secrets  # noqa: E402

PKG = REPO / "difusion/paquetes/vaciamiento-escolar-reconversion-cuidados"
MEDIA_DIR = PKG / "media/carrusel-cyberpunk"
STATE_PATH = REPO / "difusion/state/post5-cyberpunk-carousel.json"

SLIDES = [
    (
        MEDIA_DIR / "lamina-01-cyberpunk.png",
        "Portada Dark Cyberpunk «74.816 alumnos menos en un año. Y 88 mayores por cada 100 escolares» sobre maqueta 3D por Unidad Vecinal de Valparaíso con 10 escuelas prioritarias y el centro de día comunal.",
    ),
    (
        MEDIA_DIR / "lamina-02-cyberpunk.png",
        "Lámina «Menos alumnos por profe no siempre significa escuela vacía»: 839 escuelas resguardadas por refuerzo docente vs. 331 críticas (9,9 % de 3.342) y gráfico regional con Biobío 19,4 % y Tarapacá 0 %.",
    ),
    (
        MEDIA_DIR / "lamina-03-cyberpunk.png",
        "Mapa urbano Dark Cyberpunk de Valparaíso (El Plan y Cerros, OpenStreetMap) con 6 colegios etiquetados y cinta de 154 prioridades por calles reales: 67 compartir edificio, 29 evaluar nuevo uso, 26 traslado, 25 rurales y 7 visita técnica.",
    ),
    (
        MEDIA_DIR / "lamina-04-cyberpunk.png",
        "Vista 3D de Unidades Vecinales de Valparaíso contrastando las 10 escuelas prioritarias con el único centro de día en Rodelillo, más tres cifras: 72 de 154 (46,8 %) sin centro diurno cercano, 25 de 25 rurales sin centro de día y 16 con Programa 4 a 7.",
    ),
    (
        MEDIA_DIR / "lamina-05-cyberpunk.png",
        "Auditoría de obras públicas al 30-11-2026 (0 residencias nuevas en 36 comunas sin oferta, 131 jardines en 46 comunas, apoyo domiciliario en 309) junto a medallón nocturno de Santiago Centro (6 de 6 compartir sin cerrar) y 3 pasos bajo Ley 21.805.",
    ),
    (
        MEDIA_DIR / "lamina-06-cyberpunk.png",
        "Cierre «Los datos no cierran escuelas: compran tiempo para decidir bien» con límites explícitos (descriptivo, cupos libres distintos de m2, escenario exigente 17 de 55, Japón 19,7 %) e invitación al visor abierto en 3cucharadas.cl.",
    ),
]

BSKY_URL = "https://3cucharadas.cl/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/?utm_source=bluesky&utm_medium=social&utm_campaign=tesis_post5"
BSKY_ANCHOR = "3cucharadas.cl/vaciamiento-escolar"
BSKY_POST_1 = (
    "En 2026 Chile perdió 74.816 alumnos y ya hay 88 mayores por cada 100 escolares. "
    "Crucé registros oficiales, calles reales y el Mapa de Cuidados en 3.342 escuelas públicas: "
    "compartir edificio sin cerrar (67) gana lejos a cerrar. "
    "Te invito a revisar el post y el visor 👇 @condatos.cl #DatosAbiertos"
)
BSKY_POST_2 = (
    "También audité las obras públicas al 30-11-2026: 0 residencias nuevas en 36 comunas sin oferta, "
    "pero 131 jardines en 46 comunas. Los datos no cierran escuelas: compran tiempo para decidir bien. "
    f"Te invito a revisar el post y el visor de 154 escuelas: {BSKY_ANCHOR}"
)

MASTO_URL = "https://3cucharadas.cl/datos/educacion/politica-publica/vaciamiento-escolar-reconversion-cuidados/?utm_source=mastodon&utm_medium=social&utm_campaign=tesis_post5"
MASTO_POST_1 = (
    "En 2026 Chile perdió 74.816 alumnos y ya hay 88 mayores por cada 100 escolares. "
    "Antes de hablar de cierres, crucé los registros oficiales de matrícula, recorridos por calles reales "
    "y el Mapa de Cuidados sobre 3.342 escuelas públicas.\n\n"
    "Al filtrar el refuerzo docente (839 resguardadas), quedan 331 escuelas críticas (9,9 %). "
    "En 154 prioridades, compartir el edificio sin cerrar (67) lidera, pero 72 (46,8 %) no tienen centro de día cercano. "
    "Sigue en el hilo 👇\n#PolíticasPúblicas #Educación #Chile"
)
MASTO_POST_2 = (
    "También audité las obras públicas al 30-11-2026: 0 residencias nuevas en 36 comunas sin oferta, "
    "pero 131 jardines en 46 comunas. Bajo la Ley N.º 21.805, propongo auditar 92 edificios ya cerrados "
    "y priorizar compartir primer piso sin cerrar.\n\n"
    "Te invito a revisar el post y el visor abierto de 154 escuelas:\n"
    f"{MASTO_URL}\n#DatosAbiertos #Cuidados #Chile"
)


def _encode_multipart(field_file: tuple[str, str, bytes, str], fields: dict[str, str]) -> tuple[bytes, str]:
    boundary = f"----3cucharadas{uuid.uuid4().hex}"
    chunks: list[bytes] = []
    for k, v in fields.items():
        chunks.append(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8")
        )
    fname_key, filename, data, ctype = field_file
    chunks.append(
        (
            f"--{boundary}\r\n"
            f"Content-Disposition: form-data; name=\"{fname_key}\"; filename=\"{filename}\"\r\n"
            f"Content-Type: {ctype}\r\n\r\n"
        ).encode("utf-8")
        + data
        + b"\r\n"
    )
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


def _masto_upload_media(instance: str, token: str, img_path: Path, alt_text: str) -> str:
    ctype = mimetypes.guess_type(str(img_path))[0] or "image/png"
    body, content_type = _encode_multipart(
        ("file", img_path.name, img_path.read_bytes(), ctype),
        {"description": alt_text[:1500]},
    )
    req = urllib.request.Request(
        f"{instance}/api/v2/media",
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": content_type,
            "User-Agent": "3cucharadas-difusion/0.3",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return str(payload["id"])


def _masto_post(instance: str, token: str, status: str, media_ids: list[str], reply_to: str = "") -> dict:
    payload: dict = {"status": status, "language": "es", "media_ids": media_ids}
    if reply_to:
        payload["in_reply_to_id"] = reply_to
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        f"{instance}/api/v1/statuses",
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "3cucharadas-difusion/0.3",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _bsky_link_facet(text: str, anchor: str, uri: str, models) -> list:
    idx = text.find(anchor)
    if idx < 0:
        raise ValueError(f"Anchor {anchor!r} not found in Bluesky text")
    b0 = len(text[:idx].encode("utf-8"))
    b1 = len(text[: idx + len(anchor)].encode("utf-8"))
    return [
        models.AppBskyRichtextFacet.Main(
            index=models.AppBskyRichtextFacet.ByteSlice(byte_start=b0, byte_end=b1),
            features=[models.AppBskyRichtextFacet.Link(uri=uri)],
        )
    ]


def _resolve_did_public(handle: str) -> str:
    url = f"https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor={urllib.parse.quote(handle)}"
    req = urllib.request.Request(url, headers={"User-Agent": "3cucharadas-difusion/0.3"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return str(json.loads(resp.read().decode("utf-8"))["did"])


def publish_bluesky(secrets: dict[str, str]) -> dict:
    from atproto import Client, models
    from atproto_client.request import Request

    client = Client(request=Request(timeout=45.0))
    client.login(secrets["BSKY_HANDLE"], secrets["BSKY_APP_PASSWORD"])
    handle = secrets["BSKY_HANDLE"]

    def make_embed(slide_slice):
        imgs = []
        for path, alt in slide_slice:
            up = client.upload_blob(path.read_bytes())
            imgs.append(
                models.AppBskyEmbedImages.Image(
                    alt=alt,
                    image=up.blob,
                    aspect_ratio=models.AppBskyEmbedDefs.AspectRatio(width=1080, height=1350),
                )
            )
        return models.AppBskyEmbedImages.Main(images=imgs)

    facets_1 = BlueskyClient._richtext_facets(BSKY_POST_1, models, _resolve_did_public)
    root = client.send_post(
        text=BSKY_POST_1,
        langs=["es"],
        facets=facets_1,
        embed=make_embed(SLIDES[:4]),
    )
    root_ref = models.ComAtprotoRepoStrongRef.Main(cid=root.cid, uri=root.uri)
    reply_ref = models.AppBskyFeedPost.ReplyRef(root=root_ref, parent=root_ref)

    facets_2 = _bsky_link_facet(BSKY_POST_2, BSKY_ANCHOR, BSKY_URL, models)
    reply = client.send_post(
        text=BSKY_POST_2,
        langs=["es"],
        facets=facets_2,
        embed=make_embed(SLIDES[4:6]),
        reply_to=reply_ref,
    )
    return {
        "status": "published",
        "root_uri": str(root.uri),
        "root_url": BlueskyClient._web_url(handle, str(root.uri)),
        "reply_uri": str(reply.uri),
        "reply_url": BlueskyClient._web_url(handle, str(reply.uri)),
    }


def publish_mastodon(secrets: dict[str, str]) -> dict:
    instance = secrets.get("MASTODON_INSTANCE", "https://mastodon.social").rstrip("/")
    token = secrets["MASTODON_TOKEN"]

    # Upload ALL 6 media FIRST before posting any status (aborts cleanly if write:media is missing!)
    media_ids: list[str] = []
    for path, alt in SLIDES:
        try:
            mid = _masto_upload_media(instance, token, path, alt)
            media_ids.append(mid)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")[:300]
            return {
                "status": "blocked_scope" if exc.code in (401, 403) else "upload_failed",
                "http_code": exc.code,
                "detail": detail,
                "statuses_posted": 0,
            }

    root = _masto_post(instance, token, MASTO_POST_1, media_ids[:4])
    reply = _masto_post(instance, token, MASTO_POST_2, media_ids[4:6], reply_to=str(root["id"]))
    return {
        "status": "published",
        "root_id": str(root["id"]),
        "root_url": str(root.get("url", "")),
        "reply_id": str(reply["id"]),
        "reply_url": str(reply.get("url", "")),
        "media_ids": media_ids,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="Publish live to Bluesky and Mastodon")
    ap.add_argument("--network", choices=["both", "bluesky", "mastodon"], default="both")
    args = ap.parse_args()

    # Validate files & char limits first
    for path, alt in SLIDES:
        if not path.is_file():
            raise FileNotFoundError(f"Missing slide PNG: {path}")
        if path.stat().st_size > 976_000:
            raise ValueError(f"Slide exceeds Bluesky 976KB safe blob limit: {path} ({path.stat().st_size}B)")
        if len(alt) > 1000:
            raise ValueError(f"Alt text > 1000 chars for {path}")

    assert len(BSKY_POST_1) <= 300, f"BSKY_POST_1={len(BSKY_POST_1)} > 300"
    assert len(BSKY_POST_2) <= 300, f"BSKY_POST_2={len(BSKY_POST_2)} > 300"

    def masto_len(s: str) -> int:
        import re
        return len(re.sub(r"https?://\S+", "X" * 23, s))

    assert masto_len(MASTO_POST_1) <= 500, f"MASTO_POST_1={masto_len(MASTO_POST_1)} > 500"
    assert masto_len(MASTO_POST_2) <= 500, f"MASTO_POST_2={masto_len(MASTO_POST_2)} > 500"

    preview = {
        "mode": "live" if args.live else "dry_run",
        "slides_verified": [
            {"file": p.name, "bytes": p.stat().st_size, "alt_len": len(a)} for p, a in SLIDES
        ],
        "bluesky": {
            "post_1_chars": len(BSKY_POST_1),
            "post_2_chars": len(BSKY_POST_2),
            "post_1": BSKY_POST_1,
            "post_2": BSKY_POST_2,
            "post_2_link_uri": BSKY_URL,
        },
        "mastodon": {
            "post_1_eff_chars": masto_len(MASTO_POST_1),
            "post_2_eff_chars": masto_len(MASTO_POST_2),
            "post_1": MASTO_POST_1,
            "post_2": MASTO_POST_2,
        },
        "x": {
            "api_configured": False,
            "note": "Sin credenciales API de X en ~/.config/3cucharadas-difusion/secrets.env; usar difusion/paquetes/vaciamiento-escolar-reconversion-cuidados/x.md + media/carrusel-cyberpunk/.",
        },
    }

    if not args.live:
        print(json.dumps(preview, ensure_ascii=False, indent=2))
        return

    secrets = load_secrets()
    state = json.loads(STATE_PATH.read_text(encoding="utf-8")) if STATE_PATH.is_file() else {}
    state["updated_at"] = datetime.now(timezone.utc).isoformat()

    STATE_PATH.parent.mkdir(parents=True, exist_ok=True)
    if args.network in ("both", "bluesky"):
        if state.get("bluesky", {}).get("status") == "published":
            print("Bluesky already published:", state["bluesky"]["root_url"])
        else:
            try:
                state["bluesky"] = publish_bluesky(secrets)
            except Exception as exc:
                state["bluesky"] = {"status": "failed", "error": f"{type(exc).__name__}: {exc}"}
            STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if args.network in ("both", "mastodon"):
        if state.get("mastodon", {}).get("status") == "published":
            print("Mastodon already published:", state["mastodon"]["root_url"])
        else:
            try:
                state["mastodon"] = publish_mastodon(secrets)
            except Exception as exc:
                state["mastodon"] = {"status": "failed", "error": f"{type(exc).__name__}: {exc}"}
            STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(state, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
