#!/usr/bin/env python3
"""Builds the KondiFit site: wraps each page in src/pages/ with the shared
header and footer and writes it to the repository root.
Run from anywhere:  python3 src/build.py
"""
import pathlib, re, base64

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "src" / "pages"
STORE = "https://apps.apple.com/tr/app/kondifit-kalori-ve-antrenman/id6846173702"
MAIL = "contact.kondifit@gmail.com"
REPO = "https://github.com/Sinan2114/kondifit"

MENU = [
    ("index.html", "Ana sayfa"),
    ("kilavuz.html", "Kullanım kılavuzu"),
    ("destek.html", "Destek"),
    ("gizlilik-politikasi.html", "Gizlilik"),
    ("kosullar.html", "Koşullar"),
    ("acik-kaynak.html", "Açık kaynak"),
]

APPLE = '<svg width="21" height="21" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.8-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.1-1.2 2.9-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-1-2.4-3.9zM14 5.5c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'


def head(title, desc, current, lang="tr"):
    links = "".join(
        f'<a href="{href}"{" aria-current=page" if href == current else ""}>{name}</a>'
        for href, name in MENU
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="claude:search" content="KondiFit iPhone kalori ve antrenman uygulamasının web sitesi: ana sayfa, ekran ekran kullanım kılavuzu, destek ve sık sorulanlar, gizlilik politikası, kullanım koşulları ve açık kaynak bilgileri. Uygulama destek sitesi, yardım merkezi.">
<meta name="theme-color" content="#0a0a0c">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">
<link rel="icon" href="assets/img/icon.png"><link rel="apple-touch-icon" href="assets/img/icon.png">
<link rel="stylesheet" href="assets/site.css">
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/img/icon.png" alt="">KondiFit</a>
<nav class="menu" aria-label="Site">{links}</nav>
<a class="cta" href="{STORE}">App Store’dan İndir</a>
</div></header>
"""


def foot():
    return f"""<footer><div class="wrap">
<div class="cols">
<div><a class="brand" href="index.html"><img src="assets/img/icon-dark.png" alt="">KondiFit</a>
<p>Kalori, antrenman ve koç tek uygulamada. Hesap yok, reklam yok, kayıtların telefonunda.</p></div>
<div><h4>Uygulama</h4><a href="{STORE}">App Store</a><a href="kilavuz.html">Kullanım kılavuzu</a><a href="kilavuz.html#premium">Premium</a></div>
<div><h4>Yardım</h4><a href="destek.html">Destek ve SSS</a><a href="mailto:{MAIL}">{MAIL}</a><a href="destek.html#en">Support (English)</a><a href="acik-kaynak.html#katki">KondiFit’e katkı ver</a></div>
<div><h4>Yasal</h4><a href="gizlilik-politikasi.html">Gizlilik politikası</a><a href="kosullar.html">Kullanım koşulları</a><a href="acik-kaynak.html">Açık kaynak</a><a href="gizlilik-politikasi.html#en">Privacy (English)</a></div>
</div>
<small>© 2026 KondiFit. KondiFit tıbbi bir cihaz değildir; sağlık kararların için doktoruna danış.</small>
</div></footer>
"""


def embedded(file):
    kind = {"png": "image/png", "jpg": "image/jpeg", "woff2": "font/woff2"}[file.split(".")[-1]]
    data = base64.b64encode((ROOT / "assets" / file).read_bytes()).decode()
    return f"data:{kind};base64,{data}"


def landing(meta, body, standalone=False):
    css = (ROOT / "src/landing.css").read_text()
    fonts = ""
    for subset, ranges in [("latin", "U+0000-00FF,U+2000-206F,U+2190-21FF"), ("ext", "U+0100-024F")]:
        url = embedded(f"fonts/inter-{subset}.woff2")
        fonts += f"@font-face{{font-family:Inter;font-weight:400 600;font-display:swap;src:url({url});unicode-range:{ranges}}}\n"
    icon = "assets/img/icon.png"
    if standalone:
        for path in set(re.findall(r'src="(assets/img/[^"]+)"', body)):
            body = body.replace(path, embedded(path.removeprefix("assets/")))
        icon = embedded("img/icon.png")
        for page, _ in MENU:
            body = body.replace(f'href="{page}', f'href="https://sinan2114.github.io/kondifit/{page}')
    js = (ROOT / "src/landing.js").read_text()
    return f"""<!doctype html>
<html lang="tr" id="top"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6846173702">
<meta name="theme-color" content="#000000">
<title>{meta['title']}</title>
<meta name="description" content="{meta['desc']}">
<link rel="icon" href="{icon}">
<style>{fonts}{css}</style></head><body>
{body}
<script>
{js}
</script></body></html>
"""


def build(standalone_path=None):
    for src in sorted(PAGES.glob("*.html")):
        text = src.read_text(encoding="utf-8")
        meta = dict(re.findall(r"^<!--\s*(\w+):\s*(.*?)\s*-->$", text, re.M))
        body = re.sub(r"^<!--\s*\w+:.*?-->\n", "", text, flags=re.M)
        body = body.replace("{STORE}", STORE).replace("{MAIL}", MAIL).replace("{REPO}", REPO).replace("{APPLE}", APPLE)
        if src.name == "index.html":
            body += foot()
            (ROOT / src.name).write_text(landing(meta, body), encoding="utf-8")
            if standalone_path:
                standalone_path.write_text(landing(meta, body, standalone=True), encoding="utf-8")
            continue
        script = '<script src="assets/site.js"></script>\n' if meta.get("script") == "yes" else ""
        out = head(meta["title"], meta["desc"], src.name, meta.get("lang", "tr")) + body + foot() + script + "</body></html>\n"
        (ROOT / src.name).write_text(out, encoding="utf-8")
        print("built", src.name)


if __name__ == "__main__":
    import sys
    build(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None)
