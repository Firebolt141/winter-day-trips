# -*- coding: utf-8 -*-
# Timeline rows for upcoming trips: one line per train or bus, with a line badge, direction and platform,
# and short points instead of paragraphs. Badges are simple CSS shapes drawn here, not copied logos.
import html
import re

e = html.escape

# key: (shape, colour, letters, line name)
LINES = {
    "M": ("ring", "#e5171f", "M", "Marunouchi Line"),
    "E": ("ring", "#b6007a", "E", "Oedo Line"),
    "G": ("ring", "#f39700", "G", "Ginza Line"),
    "TS": ("sq", "#0f6cc3", "TS", "Tobu limited express"),
    "TN": ("sq", "#d9660a", "TN", "Tobu limited express"),
    "BUS": ("bus", "#2b2a27", "", "Tobu Bus"),
    "JA": ("sq", "#00ac9a", "JA", "JR Saikyo Line"),
    "JU": ("sq", "#f68b1e", "JU", "JR Utsunomiya Line"),
    "JY": ("sq", "#80c241", "JY", "JR Yamanote Line"),
    "JO": ("sq", "#0070b9", "JO", "JR Sobu rapid line"),
    "RYO": ("sq", "#e0b400", "JR", "JR Ryomo Line"),
    "UCH": ("sq", "#00a7db", "JR", "JR Uchibo Line"),
    "TI": ("sq", "#ed1a3d", "TI", "Tobu Isesaki Line"),
    "TJ": ("sq", "#004098", "TJ", "Tobu Tojo Line"),
    "OH": ("sq", "#2288cc", "OH", "Odakyu Line"),
    "OE": ("sq", "#2288cc", "OE", "Odakyu Enoshima Line"),
    "EN": ("sq", "#00723c", "EN", "Enoden 江ノ電"),
}
BUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h12a2 2 0 0 1 2 2v12a2 2 0 0 1-1 1.7V20a1 1 0 0 1-1 1h-1a1 1 0 0 1-1-1v-1H8v1a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-1.3A2 2 0 0 1 4 17V5a2 2 0 0 1 2-2zm0 3v6h12V6zm1.5 8a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6zm9 0a1.3 1.3 0 1 0 0 2.6 1.3 1.3 0 0 0 0-2.6z"/></svg>'
WALK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="13" cy="4" r="2"/><path d="M12 7.2 8.6 9v4h1.9v-2.8l1-.5L9.8 16 7 20.6l1.7 1.1 3-5 .7-2.6 2.2 2.4.8 5.1 2-.3-.9-5.8-2.4-2.7.6-2.6c.9 1 2.1 1.6 3.4 1.7V10c-1.1-.1-2-.7-2.5-1.6l-.8-1c-.5-.5-1.5-.7-2.8-.2z"/></svg>'

RIDES = {}   # (slug, time) -> [ride]
POINTS = {}  # (slug, time) -> [point] or [(label, point)]
SLUGS = set()


def ride(line, dep, a, b, arr, bound, plat, num="", note="", name=None):
    """a, b: (English, Japanese). bound: (English, Japanese). plat: "Platform 1", "Stop 2A" or None when not confirmed."""
    return dict(line=line, dep=dep, a=a, b=b, arr=arr, bound=bound, plat=plat, num=num, note=note, name=name)


def badge(line, num=""):
    shape, col, let, name = LINES[line]
    inner = BUS if shape == "bus" else f"<b>{let}</b>"
    n = f"<i>{e(num)}</i>" if num else ""
    return f'<span class="lb {shape}" style="--l:{col}" role="img" aria-label="{e(name)}{(" " + e(num)) if num else ""}">{inner}{n}</span>'


def gmap(r):
    if r.get("map"):
        return r["map"]
    st = lambda x: x if x.endswith(("駅", "停")) else x + "駅"
    return ("https://www.google.com/maps/dir/?api=1&origin=" + st(r["a"][1]) + "&destination=" + st(r["b"][1]) + "&travelmode=transit")


def rides_html(rs):
    out = ""
    for r in rs:
        name = r["name"] or LINES[r["line"]][3]
        plat = f'<span class="plat">{e(r["plat"])}</span>' if r["plat"] and "check" not in r["plat"] else f'<span class="plat ask">{e(r["plat"] or "Platform: check the board")}</span>'
        note = f'<p class="rnote">{e(r["note"])}</p>' if r["note"] else ""
        out += (f'<div class="ride">{badge(r["line"], r["num"])}<div class="rb">'
                f'<h3><span class="t">{e(r["dep"])}</span> {e(r["a"][0])} → {e(r["b"][0])} <span class="t">{e(r["arr"])}</span></h3>'
                f'<span class="ja">{e(r["a"][1])} → {e(r["b"][1])}</span>'
                f'<p class="rmeta">{plat}<span><b>{e(r["bound"][0])}</b> <span class="ja">{e(r["bound"][1])}</span></span></p>'
                f'<p class="rline">{e(name)} · <a href="{e(gmap(r))}" target="_blank" rel="noopener">Map</a></p>{note}</div></div>')
    return f'<div class="rides">{out}</div>'


def split_points(text):
    # Sentence ends only: a full stop followed by a space and a capital letter or digit, but not "Mt. Nantai".
    parts = re.split(r"(?<!\bMt)(?<=[.!?])\s+(?=[A-Z0-9¥])", text)
    return [p for p in parts if p]


def points_html(slug, tm, text):
    ps = POINTS.get((slug, tm))
    if ps is None:
        ps = split_points(text)
    if not ps:
        return ""
    # A point is a string, (label, text), or (label, text, map link).
    def pin(p):
        return f' <a href="{e(p[2])}" target="_blank" rel="noopener">Map</a>' if len(p) > 2 else ""
    li = "".join(f"<li><b>{e(p[0])}</b> {e(p[1])}{pin(p)}</li>" if isinstance(p, tuple) else f"<li>{e(p)}</li>" for p in ps)
    return f'<ul class="pts">{li}</ul>'


CSS = r"""
.rides{display:grid;gap:.8rem;margin:.35rem 0 .2rem}
.ride{display:grid;grid-template-columns:2.7rem 1fr;gap:.7rem;align-items:start}
.lb{display:flex;flex-direction:column;align-items:center;justify-content:center;width:2.7rem;height:2.7rem;box-sizing:border-box;line-height:1;font-family:var(--sans);color:#1d1c1a;background:#fff}
.lb b{font-size:.95rem;font-weight:700}.lb i{font-style:normal;font-size:.72rem;font-weight:700;margin-top:.08rem;font-variant-numeric:tabular-nums}
.lb.ring{border:.32rem solid var(--l);border-radius:50%}
.lb.ring b{font-size:.8rem}.lb.ring i{font-size:.68rem}
.lb.sq{border:.24rem solid var(--l);border-radius:.55rem}
.lb.bus,.lb.walk{background:var(--l);border-radius:.55rem;color:#fff}
.lb.walk{background:var(--soft);width:2rem;height:2rem;margin:0 .35rem}
.lb svg{width:1.35rem;height:1.35rem;fill:currentColor}.lb.walk svg{fill:#5a564d}
.lb.bus i{font-size:.66rem;margin-top:.05rem}
.rb h3{font-family:var(--sans);font-size:.98rem;font-weight:600;line-height:1.35;margin:0}
.rb .t{font-variant-numeric:tabular-nums;color:var(--c);font-weight:700}
.rb .ja{font-size:.8rem}
.rmeta{display:flex;flex-wrap:wrap;gap:.3rem .55rem;align-items:center;margin:.35rem 0 0;font-size:.88rem;color:#3d3a33}
.rmeta b{font-weight:600}
.plat{font-size:.8rem;font-weight:600;background:#2b2a27;color:#fff;border-radius:.4rem;padding:.18rem .5rem;white-space:nowrap}
.plat.ask{background:#fff;color:#6b5a2e;border:1px dashed #b9a46a}
.rline,.rnote{margin:.25rem 0 0;font-size:.82rem;color:var(--mute)}
.rnote{color:#5a564d}
.pts{list-style:disc;margin:.5rem 0 0;padding-left:1.05rem;font-size:.92rem;color:#4a4740}
.pts li{margin:.28rem 0;padding-left:.1rem}.pts li::marker{color:var(--c)}
.pts b{font-weight:600;color:var(--ink)}
.legbox .pts{font-size:.88rem;color:#5a564d}
.walkhead{display:grid;grid-template-columns:2.7rem 1fr;gap:.7rem;align-items:start}
"""
