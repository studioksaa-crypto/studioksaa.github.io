#!/usr/bin/env python3
"""Genera el sitio estático de Studio KSAA a partir de content/projects.json.

Uso:  python3 build.py
- Imágenes de cada proyecto en assets/img/<slug>/NN.jpg (máx. 2400 px).
- Si falta la versión chica NN-s.jpg, se crea automáticamente.
"""
import json, os, html
from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(ROOT, "content/projects.json"), encoding="utf-8"))
S, PR, ORDER = C["studio"], C["projects"], C["order"]
e = html.escape


def img_info(slug, src):
    full = os.path.join(ROOT, "assets/img", slug, src)
    small = full.replace(".jpg", "-s.jpg")
    im = Image.open(full)
    if not os.path.exists(small):
        t = im.convert("RGB"); t.thumbnail((1100, 1100), Image.LANCZOS)
        t.save(small, quality=82, optimize=True, progressive=True)
    return im.size


def picture(pre, slug, src, sizes, alt="", cls="", lazy=True, zoom=True):
    w, h = img_info(slug, src)
    b = f"{pre}assets/img/{slug}/"
    s = src.replace(".jpg", "-s.jpg")
    return (f'<img class="{cls}" src="{b}{s}" srcset="{b}{s} 1100w, {b}{src} 2400w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""}'
            f'{f" data-full={chr(34)}{b}{src}{chr(34)}" if zoom else ""}>')


def page(pre, title, body, cls="", desc=None):
    desc = desc or S["statement"]
    return f"""<!doctype html>
<html lang="es"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{pre}assets/img/{S['hero']['project']}/{S['hero']['image']}">
<link rel="icon" href="{pre}assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:opsz,wght@6..12,300;6..12,400;6..12,700;6..12,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pre}assets/site.css">
</head><body class="{cls}">
<header class="top grid">
  <a class="brand" href="{pre}index.html" aria-label="Studio KSAA, inicio"><img src="{pre}assets/logo.png" alt="Studio KSAA" width="900" height="305"></a>
  <nav class="nav"><a href="{pre}index.html#proyectos">Proyectos</a>, <a href="{pre}estudio/index.html">Estudio</a>, <a href="{pre}estudio/index.html#contacto">Contacto</a></nav>
  <div class="top-aux" id="top-aux"></div>
</header>
<main>{body}</main>
<footer class="foot grid">
  <div class="f1">Studio KSAA<br><span class="mute">Arquitectura · Santiago, Chile</span></div>
  <div class="f2"><a href="mailto:{S['contact']['email']}">{S['contact']['email']}</a><br>{'<br>'.join(S['contact']['phones'])}</div>
  <div class="f3"><a href="https://instagram.com/{S['contact']['instagram']}" target="_blank" rel="noopener">@{S['contact']['instagram']}</a></div>
  <div class="f4 mute">© 2026</div>
</footer>
<div class="lb" id="lb" hidden><button class="lb-x" aria-label="Cerrar">Cerrar</button><img alt=""><div class="lb-c"></div></div>
<script src="{pre}assets/site.js"></script>
</body></html>"""


def meta_line(p):
    return ", ".join(x for x in [p["location"]] if x) + f". {p['year']}"


# ---------------------------------------------------------------- home
def home():
    pre = ""
    h = S["hero"]
    hp = PR[h["project"]]
    rows = []
    starts = [1, 7, 4]
    for i, slug in enumerate(ORDER):
        p = PR[slug]
        st = starts[i % 3]
        cap_left = st == 7
        n = f"{i+1:02d}"
        rows.append(f"""
  <a class="pj grid" href="proyectos/{slug}/index.html" data-slug="{slug}">
    <figure class="pj-img" style="grid-column:{st} / span 6">{picture(pre, slug, p['images'][0]['src'], '(max-width:800px) 100vw, 50vw', p['title'], zoom=False)}</figure>
    <div class="pj-cap{' left' if cap_left else ''}" style="grid-column:{(st-3) if cap_left else st+6} / span 3">
      <span class="num">{n}.</span> <strong>{e(p['title'])}</strong><br>{e(p['location'])}<br><span class="mute">{e(p['type'])} — {e(p['status'])}, {p['year']}</span>
    </div>
  </a>""")
    idx = "".join(
        f'<a class="ix-row" href="proyectos/{s}/index.html" data-slug="{s}"><span>{i+1:02d}</span><span>{e(PR[s]["title"])}</span>'
        f'<span>{e(PR[s]["location"])}</span><span>{e(PR[s]["type"])}</span><span>{e(PR[s]["status"])}</span><span>{PR[s]["year"]}</span></a>'
        for i, s in enumerate(ORDER))
    sel = json.dumps(C.get("selections", {}), ensure_ascii=False)
    filters = '<a href="#" data-sel="">Todos</a>' + "".join(
        f', <a href="#" data-sel="{k}">{k.capitalize().replace("Chiloe","Chiloé")}</a>' for k in C.get("selections", {}))
    body = f"""
<section class="hero grid">
  <figure class="hero-img">{picture(pre, h['project'], h['image'], '(max-width:800px) 100vw, 66vw', hp['title'], lazy=False, zoom=False)}</figure>
  <div class="hero-txt">
    <p class="statement">{e(S['statement'])}</p>
    <p class="cap">{e(hp['title'])}, {e(hp['location'])}. {hp['year']}</p>
  </div>
</section>
<section id="proyectos" class="list">
  <div class="grid sec-head"><h2 class="label">Proyectos</h2><div class="filters" id="filters">{filters}</div><div class="count mute" id="count"></div></div>
  {''.join(rows)}
</section>
<section class="index">
  <div class="grid sec-head"><h2 class="label">Índice</h2></div>
  <div class="ix"><div class="ix-row ix-h mute"><span>Nº</span><span>Proyecto</span><span>Ubicación</span><span>Tipología</span><span>Estado</span><span>Año</span></div>{idx}</div>
</section>
<script>window.KSAA_SEL={sel};</script>"""
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(
        page(pre, "Studio KSAA — Arquitectura", body, "home"))


# ---------------------------------------------------------------- project
def project(i, slug):
    pre = "../../"
    p = PR[slug]
    imgs = p["images"]
    N = len(imgs)
    facts = [("Ubicación", p["location"]), ("Año", p["year"]), ("Superficie", p.get("area", "")),
             ("Tipología", p["type"]), ("Estado", p["status"]), ("Colaboración", p.get("credits", "")), ("Fotografía", p.get("photo", ""))]
    facts_html = "".join(f'<div class="fact"><span class="mute">{k}</span>{e(v)}</div>' for k, v in facts if v)
    lead = f'<p class="lead">{e(p["lead"])}</p>' if p.get("lead") else ""
    text = "".join(f"<p>{e(t)}</p>" for t in p["text"])
    strat = ""
    if p.get("strategies"):
        items = "".join(
            f'<div class="st grid"><span class="num">{k+1:02d}</span><h3>{e(s["title"])}</h3>'
            f'<ul>{"".join(f"<li>{e(x)}</li>" for x in s["points"])}</ul></div>'
            for k, s in enumerate(p["strategies"]))
        strat = f'<section class="strategies"><div class="grid sec-head"><h2 class="label">Estrategias</h2></div>{items}</section>'

    # galería: ritmo de láminas — sola a la izquierda, díptico, sola a la derecha
    frames, k, pat = [], 1, 0
    def cap(n, c):
        return f'<figcaption><span class="mute">({n}/{N})</span><br>{e(c or p["title"])}</figcaption>'
    while k < N:
        a = imgs[k]
        wa, ha = img_info(slug, a["src"])
        mode = ["left", "pair", "right"][pat % 3]
        if mode == "pair" and k + 1 < N:
            b = imgs[k + 1]
            frames.append(f'<div class="fr pair grid"><figure class="a">{picture(pre, slug, a["src"], "(max-width:800px) 100vw, 42vw", a.get("caption",""))}</figure>'
                          f'<figure class="b">{picture(pre, slug, b["src"], "(max-width:800px) 100vw, 42vw", b.get("caption",""))}</figure>'
                          f'<div class="fr-cap">{cap(f"{k+1}–{k+2}", " / ".join(x for x in [a.get("caption"), b.get("caption")] if x))}</div></div>')
            k += 2
        else:
            if mode == "pair": mode = "left"
            port = ha > wa
            frames.append(f'<figure class="fr {mode}{" port" if port else ""} grid"><div class="im">{picture(pre, slug, a["src"], "(max-width:800px) 100vw, 66vw", a.get("caption",""))}</div>{cap(k+1, a.get("caption"))}</figure>')
            k += 1
        pat += 1
    drw = ""
    if p.get("drawings"):
        d = "".join(f'<figure class="dw">{picture(pre, slug, x["src"], "(max-width:800px) 100vw, 60vw", x.get("caption",""))}<figcaption class="mute">{e(x.get("caption",""))}</figcaption></figure>' for x in p["drawings"])
        drw = f'<section class="drawings"><div class="grid sec-head"><h2 class="label">Planimetría</h2></div>{d}</section>'
    nxt = ORDER[(i + 1) % len(ORDER)]
    np = PR[nxt]
    body = f"""
<article class="project">
  <figure class="cover">{picture(pre, slug, imgs[0]['src'], '100vw', imgs[0].get('caption', p['title']), lazy=False)}</figure>
  <div class="facts grid">{facts_html}</div>
  <div class="intro grid">
    <h1>{e(p['title'])}</h1>
    <div class="txt">{lead}{text}</div>
  </div>
  {strat}
  <section class="gallery"><div class="grid sec-head"><h2 class="label">Vistas</h2></div>{''.join(frames)}</section>
  {drw}
  <a class="next grid" href="../{nxt}/index.html">
    <span class="mute">Siguiente proyecto</span>
    <span class="next-t">{e(np['title'])}</span>
    <figure>{picture(pre, nxt, np['images'][0]['src'], '30vw', np['title'], zoom=False)}</figure>
  </a>
</article>"""
    out = os.path.join(ROOT, "proyectos", slug)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(
        page(pre, f"{p['title']} — Studio KSAA", body, "proj", p["text"][0][:180]))


# ---------------------------------------------------------------- estudio
def estudio():
    pre = "../"
    po = S["portrait"]
    partners = "".join(f'<div class="partner"><h3>{e(x["name"])}</h3><p>{e(x["bio"])}</p></div>' for x in S["partners"])
    about = "".join(f"<p>{e(t)}</p>" for t in S["about"])
    c = S["contact"]
    body = f"""
<section class="studio grid">
  <h1 class="st-title">Estudio</h1>
  <div class="st-txt">{about}</div>
  <figure class="st-img">{picture(pre, po['project'], po['image'], '(max-width:800px) 100vw, 50vw', 'Andrés Sanfuentes y Tomás Keymer', zoom=False)}</figure>
  <div class="st-partners">{partners}</div>
</section>
<section id="contacto" class="contact grid">
  <h2 class="label">Contacto</h2>
  <div class="c-big"><a href="mailto:{c['email']}">{c['email']}</a></div>
  <div class="c-sm">{'<br>'.join(c['phones'])}<br><a href="https://instagram.com/{c['instagram']}" target="_blank" rel="noopener">@{c['instagram']}</a></div>
</section>"""
    out = os.path.join(ROOT, "estudio"); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page(pre, "Estudio — Studio KSAA", body, "studio-pg"))


if __name__ == "__main__":
    home()
    for i, s in enumerate(ORDER):
        project(i, s)
    estudio()
    print("ok:", len(ORDER), "proyectos")
