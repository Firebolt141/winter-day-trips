# -*- coding: utf-8 -*-
import html, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(__file__))
from data import IMG, TRIPS

OUT = sys.argv[1]
e = html.escape
CHECKED = "Prices, hours and times were checked on Dec 13, 2026. Times marked typical are a guide: check Jorudan or Navitime on the day. Over New Year (about Dec 30 to Jan 3) many lines run holiday timetables."

def maplink(q):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + e(q).replace(" ", "+")

def page(title, body, desc):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="top"><a href="/" class="brand">Winter Day Trips <span>冬の日帰り旅</span></a></header>
{body}
<footer class="foot">
<p>{e(CHECKED)}</p>
<p>Photos from Wikimedia Commons under their own licenses. <a href="/credits.html">Photo credits</a></p>
</footer>
</body>
</html>
"""

def fig(key, cls="", eager=False):
    i = IMG[key]
    load = "eager" if eager else "lazy"
    return f"""<figure class="{cls}"><img src="{i['src']}" alt="{e(i['cap'])}" loading="{load}" referrerpolicy="no-referrer">
<figcaption>{e(i['cap'])}. Photo: {e(i['author'])}, <a href="{i['licurl']}" rel="license noopener">{e(i['lic'])}</a>, <a href="{i['page']}">source</a></figcaption></figure>"""

KIND = {"go": ("🚃", "Travel"), "see": ("📍", "Sight"), "eat": ("🍜", "Food"), "tip": ("💡", "Tip")}

def trip_page(t, prev, nxt):
    tl = []
    for (tm, title, ja, detail, mq, kind) in t["timeline"]:
        icon, label = KIND[kind]
        m = f' <a class="map" href="{maplink(mq)}">Map</a>' if mq else ""
        jah = f' <span class="ja">{e(ja)}</span>' if ja else ""
        tl.append(f"""<li class="step {kind}"><div class="time">{e(tm)}</div><div class="what"><div class="st"><span class="ic" title="{label}">{icon}</span> {e(title)}{jah}</div><p>{e(detail)}{m}</p></div></li>""")
    pb = ""
    if t.get("plan_b"):
        b = t["plan_b"]
        rows = "".join(f'<li class="step see"><div class="time">{e(a)}</div><div class="what"><div class="st">{e(c)}</div><p>{e(d)}</p></div></li>' for a, c, d in b["steps"])
        pb = f'<section class="card"><h2>{e(b["title"])}</h2><ol class="timeline">{rows}</ol></section>'
    sights = "".join(f"<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>" for a, b, c in t["sights"])
    food = "".join(f"""<div class="food"><h3>{e(n)} <span class="ja">{e(ja)}</span></h3><p class="where">{e(w)} · <a href="{maplink(mq)}">Map</a></p><p>{e(d)}</p><p class="hours">{e(h)}</p></div>""" for n, ja, w, d, h, mq in t["food"])
    budget = "".join(f"<tr><td>{e(a)}</td><td class='num'>{e(b)}</td></tr>" for a, b in t["budget_lines"])
    events = "".join(f"<li>{e(x)}</li>" for x in t["events"])
    watch = "".join(f"<li>{e(x)}</li>" for x in t["watch"])
    gallery = "".join(fig(k, "g") for k in t["gallery"])
    nav = '<nav class="pager">'
    nav += f'<a href="/{prev["slug"]}.html">← {e(prev["name"])}</a>' if prev else "<span></span>"
    nav += f'<a href="/{nxt["slug"]}.html">{e(nxt["name"])} →</a>' if nxt else "<span></span>"
    nav += "</nav>"
    body = f"""<main class="trip">
<section class="hero">{fig(t['hero'], 'heroimg', True)}
<div class="herotext"><p class="date">{e(t['date'])} · backup {e(t['backup'])}</p><h1>{e(t['name'])} <span class="ja">{e(t['ja'])}</span></h1><p class="tag">{e(t['tagline'])}</p></div></section>
<section class="facts">
<div><span>Leave</span><b>{e(t['leave'])}</b></div>
<div><span>Home</span><b>{e(t['home'])}</b></div>
<div><span>Budget</span><b>{e(t['budget'])}</b></div>
</section>
<section class="card why"><h2>Why this date</h2><p>{e(t['why'])}</p></section>
<section class="card"><h2>Festivals, lights and events</h2><ul>{events}</ul></section>
<section class="card"><h2>Hour by hour</h2><p class="note">Train times are typical unless they say exact. Check the next departure on the day.</p><ol class="timeline">{''.join(tl)}</ol></section>
{pb}
<section class="gallery">{gallery}</section>
<section class="card"><h2>Food options</h2><div class="foods">{food}</div></section>
<section class="card"><h2>Hours and fees</h2><div class="tw"><table><thead><tr><th>Place</th><th>Hours</th><th>Fee</th></tr></thead><tbody>{sights}</tbody></table></div></section>
<section class="card"><h2>Budget</h2><div class="tw"><table><tbody>{budget}</tbody></table></div></section>
<section class="card warn"><h2>Watch out for</h2><ul>{watch}</ul></section>
<section class="card"><h2>Weather and packing</h2><p>{e(t['weather'])}</p></section>
{nav}
</main>"""
    return page(f"{t['name']} day trip · {t['date']}", body, t["tagline"])

def index():
    cards = []
    for t in TRIPS:
        i = IMG[t["hero"]]
        cards.append(f"""<a class="tripcard" href="/{t['slug']}.html"><img src="{i['src']}" alt="{e(i['cap'])}" loading="lazy" referrerpolicy="no-referrer">
<div class="tc"><p class="date">{e(t['date'])}</p><h2>{e(t['name'])} <span class="ja">{e(t['ja'])}</span></h2><p>{e(t['tagline'])}</p>
<p class="meta">Budget {e(t['budget'])} · backup {e(t['backup'])}</p></div></a>""")
    rows = "".join(f"<tr><td>{e(t['date'])}</td><td><a href='/{t['slug']}.html'>{e(t['name'])}</a></td><td>{e(t['leave'])}</td><td>{e(t['budget'])}</td><td>{e(t['backup'])}</td></tr>" for t in TRIPS)
    body = f"""<main>
<section class="intro"><h1>Six winter day trips from Tokyo</h1>
<p>Dec 25, 2026 to Jan 3, 2027. Solo, on a budget, back home every night. Each page has an hour-by-hour plan, trains, fares, food, events and photos.</p></section>
<section class="card"><h2>At a glance</h2><div class="tw"><table><thead><tr><th>Date</th><th>Trip</th><th>Leave</th><th>Budget</th><th>Backup</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">Dec 30 is a rest day. Total for all six: about ¥45,000.</p></section>
<section class="grid">{''.join(cards)}</section>
<section class="card"><h2>For every trip</h2><ul>
<li>A Suica or PASMO card covers every train and most buses here. Special passes (Hakone, Enoshima-Kamakura, Nikko bus) are bought separately.</li>
<li>Over New Year (about Dec 30 to Jan 3) many lines run holiday timetables, and some shops close or shorten hours.</li>
<li>The weather outlook for late December is mild with near-normal or above-normal rain. Sunset is about 16:30 to 16:40.</li>
<li>Pack: warm layers, gloves, hat, hand warmers, a small towel, a power bank and shoes with grip (Nikko and Takao can be icy).</li>
<li>Each stop has a Map link that opens Google Maps with the Japanese name.</li>
</ul></section>
</main>"""
    return page("Six winter day trips from Tokyo", body, "Hour-by-hour winter day trips from Tokyo: Hakone, Nikko, Ashikaga, Kamakura and Enoshima, Mt Takao, Kawagoe.")

def credits():
    rows = "".join(f"<li><a href='{i['page']}'>{e(i['cap'])}</a> by {e(i['author'])}, <a href='{i['licurl']}'>{e(i['lic'])}</a>. Shown resized, otherwise unchanged.</li>" for i in IMG.values())
    body = f'<main><section class="card"><h1>Photo credits</h1><p>All photos come from Wikimedia Commons and are loaded from Wikimedia\'s servers.</p><ul>{rows}</ul></section></main>'
    return page("Photo credits", body, "Photo credits")

CSS = r"""
:root{--bg:#f6f4ef;--card:#fff;--ink:#1d232b;--mute:#5b6570;--acc:#b8322a;--acc2:#1f5f7a;--line:#e4e0d6}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans","Noto Sans JP",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
a{color:var(--acc2)}
.top{position:sticky;top:0;z-index:5;background:#1d232b;padding:.6rem 1rem}
.brand{color:#fff;text-decoration:none;font-weight:700}.brand span{font-weight:400;opacity:.7;margin-left:.4rem;font-size:.9em}
main{max-width:860px;margin:0 auto;padding:1rem}
h1{font-size:1.8rem;line-height:1.2;margin:.2rem 0 .5rem}h2{font-size:1.2rem;margin:0 0 .6rem}h3{font-size:1rem;margin:0 0 .2rem}
.ja{font-weight:400;color:var(--mute);font-size:.85em}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:1rem 1.1rem;margin:1rem 0}
.card ul{padding-left:1.2rem;margin:.2rem 0}.card li{margin:.35rem 0}
.note{color:var(--mute);font-size:.9rem;margin:.2rem 0 .8rem}
.intro p{color:var(--mute)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:1rem}
.tripcard{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;text-decoration:none;color:inherit}
.tripcard img{width:100%;height:170px;object-fit:cover;display:block;background:#ddd}
.tc{padding:.8rem 1rem}.tc h2{font-size:1.15rem;margin:.1rem 0 .3rem}.tc p{margin:.2rem 0}
.date{color:var(--acc);font-weight:700;font-size:.85rem;text-transform:uppercase;letter-spacing:.03em;margin:0}
.meta{color:var(--mute);font-size:.85rem}
.hero{position:relative;border-radius:16px;overflow:hidden;margin:0 0 1rem;background:#222}
.hero figure{margin:0}.heroimg img{width:100%;height:min(56vw,380px);object-fit:cover;display:block;opacity:.92}
.heroimg figcaption{position:absolute;right:.5rem;top:.4rem;font-size:.65rem;color:#fff;background:rgba(0,0,0,.45);padding:.1rem .4rem;border-radius:6px;max-width:70%}
.heroimg figcaption a{color:#fff}
.herotext{position:absolute;left:0;right:0;bottom:0;padding:2.5rem 1rem 1rem;background:linear-gradient(transparent,rgba(0,0,0,.75));color:#fff}
.herotext h1{color:#fff;margin:.1rem 0}.herotext .ja{color:#ddd}.herotext .date{color:#ffd2cc}.herotext .tag{margin:.2rem 0 0;font-size:.95rem}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:.6rem}
.facts div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:.6rem .7rem}
.facts span{display:block;font-size:.75rem;color:var(--mute);text-transform:uppercase}.facts b{font-size:.95rem}
.why{border-left:4px solid var(--acc)}
.timeline{list-style:none;margin:0;padding:0}
.step{display:grid;grid-template-columns:3.6rem 1fr;gap:.6rem;padding:.6rem 0;border-top:1px dashed var(--line)}
.step:first-child{border-top:0}
.time{font-weight:700;font-variant-numeric:tabular-nums;color:var(--acc)}
.st{font-weight:600}.what p{margin:.2rem 0 0;color:#333;font-size:.95rem}
.step.go .time{color:var(--acc2)}
.map{display:inline-block;margin-left:.3rem;font-size:.8rem;padding:.05rem .45rem;border:1px solid var(--acc2);border-radius:999px;text-decoration:none;white-space:nowrap}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:.8rem}
.gallery figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.gallery img{width:100%;height:220px;object-fit:cover;display:block;background:#ddd}
.gallery figcaption{font-size:.75rem;color:var(--mute);padding:.4rem .6rem}
.foods{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.8rem}
.food{border:1px solid var(--line);border-radius:10px;padding:.7rem}
.food p{margin:.2rem 0;font-size:.93rem}.where{color:var(--mute);font-size:.85rem}.hours{font-size:.85rem;color:var(--acc)}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.92rem}
th,td{text-align:left;padding:.45rem .4rem;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--mute);font-weight:600;font-size:.8rem;text-transform:uppercase}
.num{text-align:right;white-space:nowrap}
.warn{border-left:4px solid #d9971c}
.pager{display:flex;justify-content:space-between;margin:1.2rem 0}.pager a{font-weight:600;text-decoration:none}
.foot{max-width:860px;margin:0 auto;padding:1rem 1rem 2rem;color:var(--mute);font-size:.8rem}
@media (max-width:520px){h1{font-size:1.5rem}.facts{grid-template-columns:1fr 1fr}.facts div:last-child{grid-column:1/-1}.step{grid-template-columns:3.1rem 1fr}}
"""

os.makedirs(OUT, exist_ok=True)
ts = sorted(TRIPS, key=lambda t: t["order"])
for k, t in enumerate(ts):
    with open(os.path.join(OUT, t["slug"] + ".html"), "w") as f:
        f.write(trip_page(t, ts[k-1] if k else None, ts[k+1] if k+1 < len(ts) else None))
open(os.path.join(OUT, "index.html"), "w").write(index())
open(os.path.join(OUT, "credits.html"), "w").write(credits())
open(os.path.join(OUT, "style.css"), "w").write(CSS.strip() + "\n")
open(os.path.join(OUT, "README.md"), "w").write("# Winter day trips from Tokyo\n\nStatic site: six hour-by-hour winter day trips (Dec 25, 2026 to Jan 3, 2027). Plain HTML and CSS, no build step.\n\nPhotos are hotlinked from Wikimedia Commons; credits are on credits.html.\n")
print("ok", sorted(os.listdir(OUT)))
