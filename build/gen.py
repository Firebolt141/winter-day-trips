# -*- coding: utf-8 -*-
# Generates the static site. Usage: python3 gen.py <outdir>
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import IMG, TRIPS
from ideas import IDEAS, PHOTOS
from stops import PH, STOP, FOOD, PLACE
from book import BOOK

MOVIE = dict(
    title="Avengers: Doomsday", date="Sun Dec 20",
    when="9:00 to 11:50", seat="Seat K29", where="TOHO Cinemas Ikebukuro, Screen 6, Infinity Vision, subtitled (English audio)",
    how="Enter with the 2D code in TOHO's confirmation mail.",
    map="https://www.google.com/maps/search/?api=1&query=TOHOシネマズ池袋",
)
import json

OUT = sys.argv[1]
e = html.escape
CHECKED = ("Train times from and back to Myogadani were checked on Jorudan on Dec 22, 2026, each for its own date. Other prices and hours were checked Dec 13 to 22. Times marked typical are a guide: "
           "check Jorudan or Navitime on the day. Over New Year (about Dec 30 to Jan 3) many lines run holiday timetables.")

ACCENT = "#b5573a"

# Per-trip muted colour and short label
THEME = {
    "hakone": ("#4f7a5e", "Hakone"),
    "manazuru": ("#2f6f73", "Manazuru"),
    "nikko": ("#a9503a", "Nikko"),
    "ashikaga": ("#7a5876", "Ashikaga"),
    "kichijoji": ("#8a6a2f", "Kichijoji"),
    "kamakura-enoshima": ("#47687f", "Enoshima"),
    "nokogiri": ("#a4742a", "Nokogiri"),
    "hodosan": ("#5b7b3f", "Hodosan"),
    "kawagoe": ("#8c5a3e", "Kawagoe"),
    "nagoya": ("#7a4a78", "Nagoya"),
}

MODE = {"bike": "E-bike", "taxi": "Taxi", "car": "Stable's car", "train": "Train", "bus": "Bus", "boat": "Boat", "cable": "Cable car", "walk": "Walk", "ticket": "Ticket"}

# Transport legs: (slug, time) -> (mode, duration, fare)
LEGS = {
    ("hakone", "07:00"): ("train", "1h30", "Freepass ¥7,100"),
    ("hakone", "08:35"): ("train", "55 min", "In Freepass"),
    ("hakone", "09:40"): ("cable", "10 min", "In Freepass"),
    ("hakone", "10:00"): ("cable", "10 min", "In Freepass"),
    ("hakone", "11:15"): ("cable", "15–20 min", "In Freepass"),
    ("hakone", "11:40"): ("boat", "25–40 min", "In Freepass"),
    ("hakone", "15:15"): ("bus", "35–40 min", "In Freepass"),
    ("hakone", "17:30"): ("train", "1h50", "In Freepass"),
    ("nikko", "06:30"): ("train", "about 1h55", "Booked, ¥1,850 + ¥1,400 fare"),
    ("nikko", "08:30"): ("ticket", "", "¥2,300"),
    ("nikko", "08:45"): ("bus", "50 min", "In bus pass"),
    ("nikko", "10:55"): ("bus", "40 min", "In bus pass"),
    ("nikko", "15:50"): ("walk", "30 min", "Free (bus ¥350)"),
    ("nikko", "18:41"): ("train", "1h54", "Booked, ¥1,850 + ¥1,400 fare"),
    ("ashikaga", "10:00"): ("train", "1h46", "¥1,000"),
    ("ashikaga", "11:50"): ("walk", "10 min", "Free"),
    ("ashikaga", "15:30"): ("train", "6 min", ""),
    ("ashikaga", "18:45"): ("train", "About 2h", "≈ ¥1,500–2,000"),
    ("kamakura-enoshima", "08:00"): ("train", "1h", "Freepass ¥1,640"),
    ("kamakura-enoshima", "09:10"): ("train", "30 min", "In Freepass"),
    ("kamakura-enoshima", "13:00"): ("train", "25 min + 15 min walk", "In Freepass"),
    ("kamakura-enoshima", "18:30"): ("train", "1h15", "In Freepass"),
    ("manazuru", "10:32"): ("train", "1h28", "¥1,790"),
    ("manazuru", "12:00"): ("walk", "about 33 min, 2.5 km", "Free"),
    ("manazuru", "13:15"): ("walk", "about 20 min, 1.3 km", "Free"),
    ("manazuru", "14:40"): ("walk", "about 1h05, 4.3 km", "Free"),
    ("manazuru", "15:58"): ("train", "about 35 min with a change", "≈ ¥560 (estimate)"),
    ("manazuru", "17:50"): ("walk", "about 15 min", "Free"),
    ("manazuru", "21:14"): ("train", "1h53 with a change", "¥1,955"),
    ("kawagoe", "08:00"): ("train", "30 min", "≈ ¥490"),
    ("kawagoe", "08:40"): ("bus", "Walk 20 min", ""),
    ("kawagoe", "16:00"): ("train", "", "≈ ¥490"),
}

import kichijoji
kichijoji.apply(TRIPS, STOP, LEGS)
import nagoya
nagoya.apply(TRIPS, STOP, LEGS)
import home_routes
home_routes.apply(TRIPS, STOP, LEGS)
home_routes.apply_v2(TRIPS, STOP, LEGS)
home_routes.apply_v3(TRIPS, STOP, LEGS)
home_routes.apply_v4(TRIPS, STOP, LEGS)
home_routes.apply_v5(TRIPS, STOP, LEGS)
home_routes.apply_v6(TRIPS, STOP, LEGS)
home_routes.apply_v7(TRIPS, STOP, LEGS)
import nikko_options
nikko_options.apply(TRIPS, STOP, LEGS)
TS = sorted(TRIPS, key=lambda t: t["order"])
import rides
from rides import RIDES, SLUGS, rides_html, points_html
import ride_data
import enoshima
enoshima.apply(TRIPS, STOP, LEGS)
import nokogiri_jan2
nokogiri_jan2.apply(TRIPS, STOP, LEGS)
SLOW = nokogiri_jan2.SLOW
import hodosan
hodosan.apply(TRIPS, STOP, LEGS)
# Jan 2: the user made Jan 3 a rest day, "Kawagoe for another day". Kept as a saved plan with no date.
for _t in TRIPS:
    if _t["slug"] == "kawagoe":
        _t.update(date="Date not set", backup="", order=8.5, why_title="Saved for another day",
                  why=("You kept this for another day. The plan below was timed for Sun Jan 3, the only day of Kitain's daruma market, "
                       "so on any other date the market and its extra buses won't be there, and the train times need checking again."))
TS = sorted(TRIPS, key=lambda t: t["order"])

ICON_MAP = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&amp;family=Source+Serif+4:opsz,wght@8..60,400;8..60,500;8..60,600&amp;display=swap">')

ALLPHOTOS = dict(IMG)
ALLPHOTOS.update(PHOTOS)
ALLPHOTOS.update(PH)


def ph(k):
    return ALLPHOTOS[k]


def maplink(q):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + e(q).replace(" ", "+")


def mapbtn(q, label="Map"):
    if q and q.startswith("https://"):
        return f'<a class="mapbtn" href="{e(q)}" target="_blank" rel="noopener">{ICON_MAP}{label if label != "Map" else "Directions"}</a>'
    return f'<a class="mapbtn" href="{maplink(q)}" target="_blank" rel="noopener">{ICON_MAP}{label}</a>' if q else ""


NODATE = "Date not set"  # a plan kept for later: no calendar day, listed last


import datetime as _dt
TODAY = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=9)).date().isoformat()  # Japan date at build time
_MON = {"Dec": ("2026", "12"), "Jan": ("2027", "01")}


def iso(t):
    # "Fri Dec 25" -> "2026-12-25"; None for a plan with no date
    if t["date"] == NODATE:
        return None
    _, mo, d = t["date"].split()
    y, m = _MON[mo]
    return f"{y}-{m}-{int(d):02d}"


def dattr(d):
    # data-d attribute plus a "past" class if the day is over in Japan; the page script re-checks each visit
    if not d:
        return ""
    return f' data-d="{d}"' + (' data-past="1"' if d < TODAY else "")


# Moves finished days out of view: any element with data-d earlier than today's date in Japan gets data-past.
PAST_JS = ("<script>(function(){var t=new Date(Date.now()+324e5).toISOString().slice(0,10),n={up:0,old:0};"
           "document.querySelectorAll('[data-d]').forEach(function(e){var p=e.getAttribute('data-d')<t;"
           "if(p)e.setAttribute('data-past','1');else e.removeAttribute('data-past');"
           "if(e.hasAttribute('data-count'))n[p?'old':'up']++;});"
           "document.querySelectorAll('[data-n]').forEach(function(e){e.textContent=n[e.getAttribute('data-n')];});"
           "var z=document.getElementById('oldnone');if(z)z.hidden=n.old>0;})();</script>")


def daynum(t):
    # "Fri Dec 25" -> ("Fri", "Dec", "25")
    return t["date"].split()


def credit(i):
    return (f'Photo: {e(i["author"])}, <a href="{i["licurl"]}" rel="license noopener">{e(i["lic"])}</a> · '
            f'<a href="{i["page"]}">source</a>')


def img(k, cls="", eager=False):
    i = ph(k)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{i["src"]}" alt="{e(i["cap"])}" {load} referrerpolicy="no-referrer">'


def daynav(cur):
    chips = []
    for t in TS:
        wd, mo, d = daynum(t)
        col, short = THEME[t["slug"]]
        on = ' aria-current="page" class="on"' if cur == t["slug"] else ""
        chips.append(f'<a href="/{t["slug"]}.html" style="--c:{col}"{on}{dattr(iso(t))}><b>{"Saved" if t["date"] == NODATE else f"{mo} {d}"}</b><span>{short}</span></a>')
    home = ' aria-current="page" class="on"' if cur == "home" else ""
    roll = ' aria-current="page" class="on"' if cur == "roll" else ""
    old = ' aria-current="page" class="on"' if cur == "old" else ""
    return (f'<nav class="daynav" aria-label="Trips"><a href="/"{home} style="--c:#2b2a27">'
            f'<b>All</b><span>Overview</span></a>'
            f'<a href="/roll.html"{roll} style="--c:{ACCENT}"><b>Roll</b><span>Ideas</span></a>'
            f'<a href="/old.html"{old} style="--c:#6b6a65"><b>Old</b><span>Done trips</span></a>{"".join(chips)}</nav>')


def page(title, body, desc, cur, color=ACCENT, preload=None, checked=CHECKED):
    pre = f'<link rel="preload" as="image" href="{preload}">' if preload else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#faf9f5">
{FONTS}
{pre}
<link rel="stylesheet" href="/style.css">
</head>
<body style="--c:{color}">
<header class="bar"><a href="/" class="brand">Winter Day Trips</a>{daynav(cur)}</header>
{body}
<footer class="foot">
<p>{e(checked)}</p>
<p>Photos from Wikimedia Commons under their own licenses. <a href="/credits.html">Photo credits</a></p>
</footer>
{PAST_JS}
</body>
</html>
"""


def leg(t, step):
    tm, title, ja, detail, mq, kind = step
    mode, dur, fare = LEGS.get((t["slug"], tm), ("train", "", ""))
    meta = [MODE[mode]] + [x for x in (dur, fare) if x]
    jah = f'<span class="ja">{e(ja)}</span>' if ja else ""
    metah = f'<p class="legmeta">{" · ".join(e(m) for m in meta)}</p>'
    if t["slug"] in SLUGS:
        rs = RIDES.get((t["slug"], tm))
        pts = points_html(t["slug"], tm, detail)
        if rs:
            # A single ride carries its own heading and map link.
            head = f"<h3>{e(title)}</h3>" if len(rs) > 1 else ""
            return f"""<li class="leg"><time>{e(tm)}</time><div class="legbox">
{metah}{head}{rides_html(rs)}{pts}</div></li>"""
        if mode == "walk":
            return f"""<li class="leg"><time>{e(tm)}</time><div class="legbox"><div class="walkhead"><span class="lb walk">{rides.WALK}</span><div>
{metah}<h3>{e(title)}</h3>{jah}{pts}{mapbtn(mq)}</div></div></div></li>"""
        return f"""<li class="leg"><time>{e(tm)}</time><div class="legbox">
{metah}<h3>{e(title)}</h3>{jah}{pts}{mapbtn(mq)}</div></li>"""
    return f"""<li class="leg"><time>{e(tm)}</time><div class="legbox">
{metah}<h3>{e(title)}</h3>{jah}
<p>{e(detail)}</p>{mapbtn(mq)}</div></li>"""


def body_text(t, tm, detail):
    if t["slug"] not in SLUGS:
        return f"<p>{e(detail)}</p>"
    rs = RIDES.get((t["slug"], tm))
    return (rides_html(rs) if rs else "") + points_html(t["slug"], tm, detail)


def stop(t, step):
    tm, title, ja, detail, mq, kind = step
    lab = {"see": "See", "eat": "Eat", "tip": "Tip"}[kind]
    jah = f'<span class="ja">{e(ja)}</span>' if ja else ""
    k = STOP.get(t["slug"], {}).get(tm)
    pic, cr = "", ""
    shots = t.get("shots", {}).get(tm)
    if shots:
        return shotstop(t, step, lab, jah, shots)
    if k:
        i = ph(k)
        pic = f'<div class="stimg">{img(k)}</div>'
        note = " Not a photo of this restaurant." if kind == "eat" and k not in PLACE and k in PH else ""
        cr = f'<p class="phcredit">{e(i["cap"])}.{note} {credit(i)}</p>'
    return f"""<li class="stop {kind}"><time>{e(tm)}</time><div class="stopcard">{pic}<div class="stbody">
<span class="kind">{lab}</span><h3>{e(title)}</h3>{jah}{body_text(t, tm, detail)}{mapbtn(mq, "Photos on Google Maps")}{cr}</div></div></li>"""


def shotstop(t, step, lab, jah, shots):
    # A stop with several photos: one large, the rest in a grid, each with its own caption and credit.
    tm, title, ja, detail, mq, kind = step

    def fig(k):
        i = ph(k)
        note = " Not a photo of this restaurant." if kind == "eat" and k not in PLACE else ""
        return f'<figure>{img(k)}<figcaption>{e(i["cap"])}.{note} <span>{credit(i)}</span></figcaption></figure>'
    tip = t.get("phototips", {}).get(tm)
    tiph = f'<p class="phototip"><b>Photo tip</b> {e(tip)}</p>' if tip else ""
    rest = "".join(fig(k) for k in shots[1:])
    grid = f'<div class="shots">{rest}</div>' if rest else ""
    return f"""<li class="stop {kind}"><time>{e(tm)}</time><div class="stopcard shotcard"><div class="shotlead">{fig(shots[0])}</div><div class="stbody">
<span class="kind">{lab}</span><h3>{e(title)}</h3>{jah}{body_text(t, tm, detail)}{tiph}{mapbtn(mq, "Photos on Google Maps")}</div>{grid}</div></li>"""


def highlights(t, n=3):
    if t.get("highlights"):
        return t["highlights"][:n]
    out = []
    for s in t["timeline"]:
        if s[5] == "see":
            out.append(re.sub(r"\s*\((?!not confirmed).*?\)", "", s[1]))
    return out[:n]


LEVEL = {"booked": "Booked", "advisable": "Book ahead", "optional": "Optional", "none": "No booking"}


def bookbox(t):
    rows = BOOK.get(t["slug"], [])
    if not rows:
        return ""
    lis = "".join(f'<li class="{lv}"><span class="lvl">{LEVEL[lv]}</span><div><b>{e(what)}</b><p>{e(note)}</p></div></li>'
                  for what, lv, note in rows)
    needs = any(lv == "advisable" for _, lv, _ in rows)
    booked = any(lv == "booked" for _, lv, _ in rows)
    head = "Book ahead" if needs else ("Bookings" if booked else "Nothing you have to book")
    ck = t.get("checked", "Dec 13, 2026")
    note = f"Checked {ck}. Bookings added {t.get('booked_on', 'Dec 14')}." if booked else f"Checked {ck}. Nothing has been booked for you."
    return f'<section class="book" id="book"><h2>{head}</h2><p class="note">{note}</p><ul>{lis}</ul></section>'


def foodcard(t, idx, f):
    n, ja, w, dsc, h, mq = f
    k = FOOD[t["slug"]][idx]
    i = ph(k)
    if k in PLACE:
        note = " Shows the area, not this restaurant."
    else:
        note = " A photo of the dish, not of this restaurant."
    return f"""<article class="food"><div class="fimg">{img(k)}</div><div class="fbody"><h3>{e(n)}</h3><span class="ja">{e(ja)}</span>
<p class="where">{e(w)}</p><p>{e(dsc)}</p><p class="hours">{e(h)}</p>{mapbtn(mq, "Photos on Google Maps")}
<p class="phcredit">{e(i["cap"])}.{note} {credit(i)}</p></div></article>"""


ROUTES = {
    "manazuru": dict(
        file="manazuru_route.json",
        title="Peninsula route",
        note=("Solid line: walking route on OpenStreetMap paths. Dashed line: the forest paths and steps down to the shore, "
              "drawn straight because the map has no detail there. The plan takes a taxi to the cape first, walks through the forest down to Unisei, then walks back up to the station. The stable is in the hills north-west of the station, off this map."),
        pts=[("1", "Manazuru station", 35.156809, 139.13234),
             ("2", "Unisei (lunch)", 35.1463889, 139.1516667),
             ("3", "Ohayashi forest", 35.1420539, 139.1588355),
             ("4", "Cape Manazuru", 35.1409876, 139.1605902),
             ("5", "Mitsuishi rocks", 35.1374606, 139.1636448)],
        dashed=[[35.14219, 139.158877], [35.1409876, 139.1605902], [35.1374606, 139.1636448]],
        legs=[("Station to Unisei", "2.5 km", "about 33 min on foot", "Downhill through town to the port. On the day you walk this the other way, back up after lunch (about 40 min uphill)."),
              ("Unisei to the Ohayashi forest", "1.3 km", "about 20 min on foot", "On the day you walk this the other way, from the cape through the forest down to Unisei (about 1.5 km and 25 min from the cape, estimate)."),
              ("Forest to Cape Manazuru", "about 0.2 km", "about 5 min", "Forest paths down to the cape (estimate)."),
              ("Cape to the Mitsuishi rocks", "about 0.5 km", "about 10 min", "Stone steps down to the shore (estimate)."),
              ("Mitsuishi back to the station", "about 4.3 km", "about 1h05", "Back up the steps, then the road along the peninsula (estimate). On the day you take the 11:00 taxi this way instead, from the station to the cape.")],
        total="About 8.8 km in all, the cape steps on foot.",
        gmaps=("https://www.google.com/maps/dir/?api=1&amp;travelmode=walking"
               "&amp;origin=35.156809,139.13234&amp;destination=35.156809,139.13234"
               "&amp;waypoints=35.1463889,139.1516667%7C35.1420539,139.1588355%7C35.1374606,139.1636448"),
    ),
}


def routebox(t):
    r = ROUTES.get(t["slug"])
    if not r:
        return ""
    geo = json.load(open(os.path.join(os.path.dirname(__file__), r["file"]), encoding="utf-8"))
    data = json.dumps(dict(lines=[geo["a"], geo["b"], geo["c"]], dashed=r["dashed"],
                           pts=[[n, lab, la, lo] for n, lab, la, lo in r["pts"]]), separators=(",", ":"))
    rows = "".join(f'<li><span class="rn">{i}</span><div><b>{e(a)}</b><p>{e(d)}</p></div><em>{e(km)}<br>{e(tm)}</em></li>'
                   for i, (a, km, tm, d) in enumerate(r["legs"], 1))
    return f"""<section id="route"><h2>{e(r['title'])}</h2><p class="note">{e(r['note'])}</p>
<div id="routemap" class="routemap" role="img" aria-label="Map of the route on the Manazuru peninsula"></div>
<ol class="routelegs">{rows}</ol><p class="note">{e(r['total'])}</p>
<a class="mapbtn" href="{r['gmaps']}" target="_blank" rel="noopener">{ICON_MAP}Walking directions in Google Maps</a>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin=""></script>
<script>(function(){{var d={data};if(!window.L)return;
var m=L.map('routemap',{{scrollWheelZoom:false,zoomControl:false}});L.control.zoom({{position:'topright'}}).addTo(m);
L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}}).addTo(m);
var c=getComputedStyle(document.body).getPropertyValue('--c')||'#2f6f73',all=[];
d.lines.forEach(function(l){{L.polyline(l,{{color:c,weight:5,opacity:.85}}).addTo(m);all=all.concat(l);}});
L.polyline(d.dashed,{{color:c,weight:4,dashArray:'6 8'}}).addTo(m);
d.pts.forEach(function(p){{L.marker([p[2],p[3]],{{icon:L.divIcon({{className:'rpin',html:'<span>'+p[0]+'</span>',iconSize:[26,26],iconAnchor:[13,13]}})}}).bindTooltip(p[1]).addTo(m);all.push([p[2],p[3]]);}});
m.fitBounds(all,{{padding:[18,18]}});}})();</script></section>"""


def weatherbox(t):
    # Forecast table near the top. t["weatherbox"]: title, cols, rows, lead, wear, source, links.
    w = t.get("weatherbox")
    if not w:
        return ""
    head = "".join(f'<th scope="col">{e(c)}</th>' for c in w["cols"])
    rows = "".join(f'<tr><th scope="row">{e(r[0])}</th>' + "".join(f"<td>{e(c)}</td>" for c in r[1:]) + "</tr>" for r in w["rows"])
    links = " · ".join(f'<a href="{u}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in w["links"])
    return f"""<section id="weather" class="wx"><style>.wx{{margin:1.4rem 0 0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);padding:1rem 1.1rem}}.wx h2{{margin:0 0 .3rem;font-size:1.15rem}}.wx p{{margin:.45rem 0 0}}.wx table{{width:100%;border-collapse:collapse;margin:.7rem 0 .2rem;font-size:.88rem}}.wx th,.wx td{{text-align:left;vertical-align:top;padding:.45rem .5rem .45rem 0;border-top:1px solid var(--line);line-height:1.35}}.wx thead th{{border-top:0;font-size:.78rem;color:var(--mute);font-weight:500}}.wx tbody th{{font-weight:500;color:var(--mute);font-size:.8rem;width:24%}}.wx .src{{font-size:.76rem;color:var(--mute)}}</style>
<h2>{e(w["title"])}</h2><p>{e(w["lead"])}</p>
<table><thead><tr><th scope="col"></th>{head}</tr></thead><tbody>{rows}</tbody></table>
<p><b>{e(w["wear_title"])}</b> {e(w["wear"])}</p><p class="src">{e(w["source"])} {links}</p></section>"""


def soakbox(t):
    # Onsen options as cards plus a numbered map. t["soaks"]: title, note, cards, pins.
    s = t.get("soaks")
    if not s:
        return ""
    cards = ""
    for n, c in enumerate(s["cards"], 1):
        i = ph(c["photo"])
        facts = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in c["facts"])
        cards += f"""<article class="food soak"><div class="fimg">{img(c["photo"])}</div><div class="fbody"><p class="verdict"><span class="sn">{n}</span><em>{e(c["verdict"])}</em></p><h3>{e(c["name"])}</h3><span class="ja">{e(c["ja"])}</span>
<dl>{facts}</dl>{mapbtn(c["map"], "Photos on Google Maps")}<p class="phcredit">{e(i["cap"])}. {credit(i)}</p></div></article>"""
    legend = "".join(f'<li><span class="sn{" g" if not p[0].isdigit() else ""}">{p[0]}</span><b>{e(p[1])}</b></li>' for p in s["pins"])
    data = json.dumps(s["pins"], ensure_ascii=False, separators=(",", ":"))
    return f"""<section id="onsen"><style>.soak dl{{margin:.6rem 0 .8rem;font-size:.86rem}}.soak dl div{{padding:.4rem 0;border-top:1px solid var(--line)}}.soak dt{{font-size:.74rem;color:var(--mute)}}.soak dd{{margin:.05rem 0 0;line-height:1.4}}.soak .verdict{{display:flex;align-items:center;gap:.45rem;margin:0 0 .4rem;font-size:.8rem;font-weight:500;color:var(--c)}}.soak .verdict em{{font-style:normal}}.maplegend{{list-style:none;margin:-.3rem 0 1.1rem;padding:0;display:flex;flex-wrap:wrap;gap:.45rem .9rem;font-size:.84rem}}.maplegend li{{display:flex;align-items:center;gap:.35rem}}.maplegend b{{font-weight:500}}.sn.g{{background:#5c5a54!important}}.sn{{flex:none;display:inline-flex;align-items:center;justify-content:center;width:22px;height:22px;border-radius:50%;background:var(--c);color:#fff;font-size:12px;font-weight:600}}.soak .mapbtn{{margin-top:auto;align-self:flex-start}}</style>
<h2>{e(s["title"])}</h2><p class="note">{e(s["note"])}</p>
<div id="soakmap" class="routemap" role="img" aria-label="{e(s["maplabel"])}"></div>
<ul class="maplegend">{legend}</ul>
<div class="foods">{cards}</div>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" crossorigin="">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" crossorigin=""></script>
<script>(function(){{var d={data};if(!window.L)return;
var m=L.map('soakmap',{{scrollWheelZoom:false,zoomControl:false}});L.control.zoom({{position:'topright'}}).addTo(m);
L.tileLayer('https://tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}}).addTo(m);
var all=[];d.forEach(function(p){{var g=isNaN(p[0]);L.marker([p[2],p[3]],{{icon:L.divIcon({{className:'rpin',html:'<span'+(g?' style="background:#5c5a54"':'')+'>'+p[0]+'</span>',iconSize:[26,26],iconAnchor:[13,13]}})}}).bindTooltip(p[1]).addTo(m);all.push([p[2],p[3]]);}});
m.fitBounds(all,{{padding:[18,18]}});}})();</script></section>"""


def fold(t, fid, inner, title=None, cls=""):
    # One closed section on pages with t["fold"]: {id: (title, hint)}. Links to #id open it (FOLD_JS).
    a, hint = t["fold"][fid]
    return (f'<details class="fold{cls}" id="{fid}"><summary><h2>{e(title or a)}</h2><span>{e(hint)}</span></summary>'
            f'<div class="foldin">{inner}</div></details>')


FOLD_JS = """<script>(function(){function o(h,s){var x=h&&h.length>1&&document.getElementById(decodeURIComponent(h.slice(1)));if(!x)return;
for(var n=x;n;n=n.parentElement)if(n.tagName==='DETAILS')n.open=true;if(s)x.scrollIntoView();}
o(location.hash,1);addEventListener('hashchange',function(){o(location.hash,1)});
document.addEventListener('click',function(v){var a=v.target.closest&&v.target.closest('a[href^="#"]');if(a)o(a.getAttribute('href'))});})();</script>"""


def folded(t, body, aft, pb, parts):
    # Rebuild everything between the stats and the pager as closed sections; the jump links move above them.
    noh = lambda h: re.sub(r'(<section[^>]*?) id="\w+"', r"\1", re.sub(r"<h2>.*?</h2>", "", h, count=1, flags=re.S), count=1)
    nav = body[body.index('<nav class="jump">'):body.index("</nav>") + 6]
    a = body.index("</dl>") + 5
    b = body.index('<p class="pager">')
    tl = lambda ss: '<ol class="tl">' + "".join(leg(t, s) if s[5] == "go" else stop(t, s) for s in ss) + "</ol>"
    n = t["split"]  # steps before you part; the rest is the solo section
    nav = nav.replace('<a href="#after">', '<a href="#solo">Solo</a><a href="#after">', 1)
    mid = (nav + '<div class="folds">' + fold(t, "weather", noh(weatherbox(t))) + fold(t, "book", noh(bookbox(t)))
           + fold(t, "how", f"<p>{e(t['why'])}</p>", t.get("why_title")) + fold(t, "events", f'<ul class="eventlist">{parts["events"]}</ul>')
           + fold(t, "plan", f'<p class="note">{e(t["plan_note"])}</p>' + tl(t["timeline"][:n]))
           + fold(t, "solo", tl(t["timeline"][n:]) + parts["extra"].get("museum", "")) + '</div>'
           + aft + pb
           + fold(t, "food", f'<p class="note">Where no free photo of a restaurant exists, the card shows its dish or area instead.</p><div class="foods">{parts["food"]}</div>')
           + fold(t, "costs", f'<ul class="fees">{parts["sights"]}</ul><h3 class="fh">Budget</h3><div class="budget"><div class="btotal"><span>Total for the day</span><b>{e(t["budget"])}</b></div><ul>{parts["budget"]}</ul></div>')
           + fold(t, "tips", f'<ul class="foldlist">{parts["watch"]}</ul>') + parts["next"])
    return body[:a] + mid + body[b:] + FOLD_JS


def trip_page(t, prev, nxt):
    col, short = THEME[t["slug"]]
    pagehero = t.get("page_hero", t["hero"])
    hero = IMG[pagehero]
    steps = "".join(leg(t, s) if s[5] == "go" else stop(t, s) for s in t["timeline"])
    optshtml = ""
    if t.get("options"):
        rows = "".join(f'<tr><th scope="row">{e(o["title"])}</th><td>{e(o["leave"])}</td><td>{e(o["includes"])}</td><td>{e(o["cost"])}</td><td>{e(o["home"])}</td></tr>' for o in t["options"])
        optshtml = ('<div class="optwrap"><table class="opts"><thead><tr><th scope="col">Option</th><th scope="col">Leave Myogadani</th>'
                    '<th scope="col">What\'s in it</th><th scope="col">Per person</th><th scope="col">Home</th></tr></thead><tbody>' + rows + '</tbody></table></div>')
        for o in t["options"]:
            pt = dict(t, slug=t["slug"] + "-" + o["key"])
            ost = "".join(leg(pt, s) if s[5] == "go" else stop(pt, s) for s in o["steps"])
            extra = f'<p class="note"><b>Bikes due at 15:00?</b> {e(o["if15"])}</p>' if o["if15"] else ""
            optshtml += (f'<details class="planb option"{" open" if o["open"] else ""}><summary>{e(o["title"])} · leave {e(o["leave"])}</summary>'
                         f'<p class="optstatus">{e(o["status"])}</p>{extra}<ol class="tl">{ost}</ol></details>')
    # t["after"]: starts for the rest of the day, one drop-down each. A start holds its shared steps, then its branches as nested drop-downs.
    # t["after_end"]: the ending that every plan shares, shown once below them.
    aft = ""
    if t.get("after"):
        def tl(o):
            pt = dict(t, slug=t["slug"] + "-" + o["key"], shots=o["shots"], phototips=o.get("tips", {}))
            h = '<ol class="tl">' + "".join(leg(pt, s) if s[5] == "go" else stop(pt, s) for s in o["steps"]) + '</ol>'
            return h + (f'<a class="tohome" href="#end"><time>{e(o["home"][0])}</time><b>{e(o["home"][1])}</b><span>See the way home</span></a>' if o.get("home") else "")

        def drop(o, cls, inner):
            meet = f'<span><i>Meet at</i> <em>{e(o["meet"])}</em></span>' if o.get("meet") else ""
            return (f'<details class="planb after{cls}" id="{o["key"]}"><summary>{img(o["photo"])}<span class="ab"><span class="an">{"Plan" if "branches" not in o else "Start"} {o["no"]}</span><b>{e(o["title"])}</b>'
                    f'<span class="aw">{e(o["what"])}</span></span><span class="am">{meet}<span><i>{"After you meet" if o.get("meet") else "In total"}</i> <em>{e(o["cost"])}</em></span></span></summary>{inner}</details>')
        for o in t["after"]:
            sub = "".join(drop(b, " branch", tl(b)) for b in o.get("branches", []))
            aft += drop(o, "", tl(o) + (f'<div class="branches"><h3>{e(o["next"])}</h3>{sub}</div>' if sub else ""))
        z = t["after_end"]
        aft = (f'<div id="after"><h2>{e(t["after_title"])}</h2><p class="note">{e(t["after_note"])}</p>{aft}</div>'
               + (fold(t, "end", f'<p class="note">{e(z["note"])}</p>{tl(z)}', z["title"]) if t.get("fold") else
                  f'<div id="end"><h2>{e(z["title"])}</h2><p class="note">{e(z["note"])}</p>{tl(z)}</div>'))
    pb, extra = "", {}
    for b in (t.get("plans") or ([t["plan_b"]] if t.get("plan_b") else [])):
        rows = "".join(f'<li class="stop see"><time>{e(a)}</time><div class="stopcard"><div class="stbody"><h3>{e(c)}</h3>' + (f'<p>{e(dd)}</p>' if dd else '') + (f'<p><a href="{e(ml[0])}" target="_blank" rel="noopener">Map</a></p>' if ml else '') + '</div></div></li>' for a, c, dd, *ml in b["steps"])
        fig = f'<figure class="planfig">{img(b["photo"])}<figcaption>{e(IMG[b["photo"]]["cap"])}. {credit(IMG[b["photo"]])}</figcaption></figure>' if b.get("photo") else ""
        lead = f'<p class="planlead">{e(b["lead"])}</p>' if b.get("lead") else ""
        pid = f' id="{b["id"]}"' if b.get("id") else ""
        if t.get("fold"):
            if b["fid"] in t["fold"]:
                pb += fold(t, b["fid"], f'{lead}{fig}<ol class="tl">{rows}</ol>', b["title"])
            else:  # shown inside another section, see folded()
                extra[b["fid"]] = f'<h3 class="fh">{e(b["title"])}</h3><ol class="tl">{rows}</ol>'
            continue
        pb += f'<details class="planb{" alt" if b.get("open") else ""}"{pid}{" open" if b.get("open") else ""}><summary>{e(b["title"])}</summary>{lead}{fig}<ol class="tl">{rows}</ol></details>'
    events = "".join(f"<li>{e(x)}</li>" for x in t["events"])
    watch = "".join(f"<li>{e(x)}</li>" for x in t["watch"])
    food = "".join(foodcard(t, i, f) for i, f in enumerate(t["food"]))
    sights = "".join(f'<li><div><b>{e(a)}</b><span>{e(b)}</span></div><em>{e(c)}</em></li>' for a, b, c in t["sights"])
    budget = "".join(f'<li><span>{e(a)}</span><b>{e(b)}</b></li>' for a, b in t["budget_lines"])
    gallery = "".join(f'<figure>{img(k)}<figcaption><b>{e(IMG[k]["cap"])}</b>{credit(IMG[k])}</figcaption></figure>' for k in t["gallery"])
    nextcard = ""
    if nxt:
        nc, _ = THEME[nxt["slug"]]
        nextcard = f"""<a class="nextcard" href="/{nxt['slug']}.html" style="--c:{nc}">{img(nxt['hero'])}
<div><span>Next trip · {e(nxt['date'])}</span><b>{e(nxt['name'])} <span class="ja">{e(nxt['ja'])}</span></b></div></a>"""
    prevlink = f'<a href="/{prev["slug"]}.html">← {e(prev["name"])}</a>' if prev else ''
    body = f"""<main class="trip">
<div class="wrap">
<header class="intro"><p class="eyebrow">{e(t['date'])} · {e(t.get('kind', 'Day trip'))}</p>
<h1>{e(t['name'])} <span class="ja">{e(t['ja'])}</span></h1><p class="lede">{e(t['tagline'])}</p></header>
<figure class="heroimg">{img(pagehero, eager=True)}<figcaption>{e(hero['cap'])}. {credit(hero)}</figcaption></figure>
<dl class="stats">
<div><dt>Leave</dt><dd>{e(t['leave'])}</dd></div>
<div><dt>Back</dt><dd>{e(t['home'])}</dd></div>
{f"<div><dt>Budget</dt><dd>{e(t['budget'])}</dd></div>" if t["backup"] else f'<div class="wide"><dt>Budget</dt><dd>{e(t["budget"])}</dd></div>'}{f"""
<div><dt>Backup day</dt><dd>{e(t['backup'])}</dd></div>""" if t["backup"] else ""}
</dl>
{weatherbox(t)}{bookbox(t)}
<nav class="jump"><a href="#plan">Plan</a>{'<a href="#after">Options</a>' if t.get("after") else ""}{"".join(f'<a href="#{b["id"]}">{e(b["nav"])}</a>' for b in t.get("plans") or [] if b.get("id"))}{'<a href="#route">Route</a>' if t["slug"] in ROUTES else ""}{'<a href="#onsen">Onsen</a>' if t.get("soaks") else ""}{'<a href="#weather">Weather</a>' if t.get("weatherbox") else ""}<a href="#events">Events</a><a href="#food">Food</a><a href="#costs">Costs</a><a href="#tips">Tips</a></nav>
<aside class="callout why"><b>{e(t.get("why_title", "Why this date"))}</b><p>{e(t['why'])}</p></aside>
<section id="events"><h2>Festivals &amp; events</h2><ul class="eventlist">{events}</ul></section>
<section id="plan"><h2>{"Options for the day" if t.get("options") else "Hour by hour"}</h2><p class="note">{e(t.get("plan_note", "Times are typical unless they say exact. Check the next departure on the day."))}</p>
{optshtml if optshtml else '<ol class="tl">' + steps + '</ol>'}{aft}{pb}</section>
{routebox(t)}{soakbox(t)}
<section class="gallery" aria-label="More photos">{gallery}</section>
<section id="food"><h2>Where to eat</h2><p class="note">Where no free photo of a restaurant exists, the card shows its dish or area instead.</p><div class="foods">{food}</div></section>
<section id="costs"><h2>Hours &amp; fees</h2><ul class="fees">{sights}</ul>
<h2>Budget</h2><div class="budget"><div class="btotal"><span>Total for the day</span><b>{e(t['budget'])}</b></div><ul>{budget}</ul></div></section>
<section id="tips"><aside class="callout warn"><b>Watch out for</b><ul>{watch}</ul></aside>
<aside class="callout cold"><b>Weather &amp; packing</b><p>{e(t['weather'])}</p></aside></section>
{nextcard}
<p class="pager">{prevlink}<a href="/">All trips</a></p>
</div>
</main>"""
    if t.get("fold"):
        body = folded(t, body, aft, pb, dict(extra=extra, events=events, food=food, sights=sights, budget=budget, watch=watch, next=nextcard))
    return page(f"{t['name']} {t.get('kind', 'day trip').lower()} · {t['date']}", body, t["tagline"], t["slug"], col, hero["src"], t.get("foot_note") or CHECKED + ride_data.FOOT.get(t["slug"], ""))


def index():
    hero = IMG["hakone_torii"]
    bydate = {daynum(t)[1] + " " + daynum(t)[2]: t for t in TS}
    days = [("Fri", "Dec", "25"), ("Sat", "Dec", "26"), ("Sun", "Dec", "27"), ("Mon", "Dec", "28"), ("Tue", "Dec", "29"),
            ("Wed", "Dec", "30"), ("Thu", "Dec", "31"), ("Fri", "Jan", "1"), ("Sat", "Jan", "2"), ("Sun", "Jan", "3"), ("Mon", "Jan", "4")]
    cal = [f'<a class="day trip movie" href="#booked" style="--c:#9a3b2f"{dattr("2026-12-20")}><small>Sun</small><b>20</b><span>Movie</span></a>',
           f'<div class="day gap" aria-hidden="true"{dattr("2026-12-21")}><span>…</span></div>']
    for wd, mo, d in days:
        t = bydate.get(f"{mo} {d}")
        da = dattr(f"{_MON[mo][0]}-{_MON[mo][1]}-{int(d):02d}")
        if t:
            col, short = THEME[t["slug"]]
            cal.append(f'<a class="day trip" href="/{t["slug"]}.html" style="--c:{col}"{da}><small>{wd}</small><b>{d}</b><span>{short}</span></a>')
        else:
            lab = SLOW.get(f"{mo} {d}", "Free")
            cal.append(f'<div class="day free"{da}><small>{wd}</small><b>{d}</b><span>{lab}</span></div>')
    cards = []
    for t in TS:
        i = IMG[t.get("page_hero", t["hero"])]
        col, short = THEME[t["slug"]]
        hl = "".join(f"<li>{e(h)}</li>" for h in highlights(t))
        cards.append(f"""<a class="tcard" href="/{t['slug']}.html" style="--c:{col}"{dattr(iso(t))}{' data-count="1"' if iso(t) else ""}>
<div class="tcimg">{img(t.get('page_hero', t['hero']))}</div>
<div class="tcbody"><p class="eyebrow">{e(t['date'])} · {e(t['budget'])}</p><h2>{e(t['name'])} <span class="ja">{e(t['ja'])}</span></h2><p>{e(t['tagline'])}</p>
<ul class="hl">{hl}</ul>
<p class="meta">Leave {e(t['leave'])}{" · Backup " + e(t['backup']) if t['backup'] else ""}</p>
<p class="credit">Photo: {e(i['author'])}, {e(i['lic'])}</p></div></a>""")
    tobook = []
    for t in TS:
        for what, lv, note in BOOK.get(t["slug"], []):
            if lv == "advisable":
                col, _ = THEME[t["slug"]]
                tobook.append(f'<li style="--c:{col}"{dattr(iso(t))}><a href="/{t["slug"]}.html#book"><b>{e(t["name"])} · {e(t["date"])}</b><span>{e(what)}. {e(note.split(". ")[0])}.</span></a></li>')
    booked = []
    for t in TS:
        for what, lv, note in BOOK.get(t["slug"], []):
            if lv == "booked":
                col, _ = THEME[t["slug"]]
                if t["slug"] != "nikko":
                    booked.append(f'<li style="--c:{col}"{dattr(iso(t))}><a href="/{t["slug"]}.html#book"><b>{e(t["name"])} · {e(t["date"])}</b><span>{e(what)}: {e(note)}</span></a></li>')
                    continue
                booked.append(f'<li style="--c:{col}"{dattr(iso(t))}><a href="/{t["slug"]}.html#book"><b>{e(t["name"])} · {e(t["date"])}</b><span>Revaty Kegon 1 at 6:30 from Asakusa, Revaty Kegon 46 at 17:22 back, car 1, seat 9A (Asakusa 19:15). Show Tobu’s confirmation mail to board, plus a regular fare ticket.</span></a></li>')
    mv = MOVIE
    booked.insert(0, f'<li style="--c:#9a3b2f"{dattr("2026-12-20")}><a href="{e(mv["map"])}" target="_blank" rel="noopener"><b>{e(mv["title"])} · {e(mv["date"])}</b><span>{e(mv["when"])}, {e(mv["where"])}. {e(mv["seat"])}. {e(mv["how"])}</span></a></li>')
    body = f"""<main class="home">
<div class="wrap">
<header class="intro"><p class="eyebrow">Dec 20, 2026 to Jan 4, 2027</p>
<h1>Your winter break, what's next</h1>
<p class="lede">Back home every night. Hour-by-hour plans with trains, fares, food and festivals. Only today's and coming days show here; finished trips move to the Old tab by themselves.</p>
<p class="herostats"><span><b data-n="up">{sum(1 for t in TS if iso(t) and iso(t) >= TODAY)}</b> coming up</span><span><b>{sum(1 for t in TS if not iso(t))}</b> saved for later</span><a href="/old.html"><b data-n="old">{sum(1 for t in TS if iso(t) and iso(t) < TODAY)}</b> done, in Old</a></p></header>
<figure class="heroimg">{img('hakone_torii', eager=True)}<figcaption>{e(hero['cap'])}. {credit(hero)}</figcaption></figure>
<section><h2>Your break at a glance</h2><div class="cal">{''.join(cal)}</div>
<p class="note">Free days double as backup dates if the weather turns.</p></section>
<section class="book home-book" id="booked"><h2>Already booked</h2><p class="note">Added Dec 14, 16, 24, 27 and 31. Booking codes stay in your mail, not on this page.</p><ul class="tobook">{''.join(booked)}</ul></section>
{('<section class="book home-book"><h2>Worth booking ahead</h2><p class="note">Everything else is buy-on-the-day. Each trip page has the full list.</p><ul class="tobook">' + ''.join(tobook) + '</ul></section>') if tobook else '<p class="note">Nothing else needs booking ahead. Every other ticket is bought on the day, and each trip page says so.</p>'}
<section class="cards">{''.join(cards)}</section>
<a class="rollcta" href="/roll.html"><span class="minidie" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>
<span><b>Feeling spontaneous?</b><br>Roll the dice for a day trip or overnight idea that fits what's on any date or week of the year.</span></a>
<section><h2>For every trip</h2><dl class="essentials">
<div><dt>Paying</dt><dd>A Suica or PASMO card covers every train and most buses. Day passes (Hakone, Nikko bus) are bought separately.</dd></div>
<div><dt>New Year</dt><dd>From about Dec 30 to Jan 3 many lines run holiday timetables, and some shops close or shorten hours.</dd></div>
<div><dt>Weather</dt><dd>Late December looks mild, with near-normal or above-normal rain. Sunset is about 16:30 to 16:40.</dd></div>
<div><dt>Packing</dt><dd>Warm layers, gloves, hat, hand warmers, a small towel, a power bank and shoes with grip (Nikko can be icy, and Nokogiriyama is all stone steps).</dd></div>
<div><dt>Maps</dt><dd>Every stop has a Map button that opens Google Maps with the Japanese name.</dd></div>
</dl></section>
</div>
</main>"""
    return page("Winter day trips from Tokyo", body,
                "Hour-by-hour winter day trips from Tokyo: Hakone, Manazuru and Hakone-Yumoto, Nikko, Ashikaga, Enoshima Aquarium, Nokogiriyama, Kawagoe, Nagoya.",
                "home", ACCENT, hero["src"])


def used_stop_photos():
    keys = []
    for s in [t["slug"] for t in TS]:
        for k in list(STOP.get(s, {}).values()) + FOOD.get(s, []):
            if k in PH and k not in keys:
                keys.append(k)
    for t in TS:
        for k in [k for v in t.get("shots", {}).values() for k in v] + [c["photo"] for c in (t.get("soaks") or {}).get("cards", [])] + [k for o in t.get("after", []) for x in [o] + o.get("branches", []) for v in x["shots"].values() for k in v] + [k for v in t.get("after_end", {}).get("shots", {}).values() for k in v]:
            if k in PH and k not in keys:
                keys.append(k)
    return keys


def credits():
    allp = list(IMG.values()) + [PH[k] for k in used_stop_photos()] + [PHOTOS[k] for k in sorted(used_idea_photos()) if k in PHOTOS]
    rows = "".join(f"<li><a href='{i['page']}'>{e(i['cap'])}</a><span>by {e(i['author'])}, <a href='{i['licurl']}'>{e(i['lic'])}</a>. Shown resized, otherwise unchanged.</span></li>" for i in allp)
    body = f'<main class="wrap plain"><h1>Photo credits</h1><p class="note">All photos come from Wikimedia Commons and load from Wikimedia\'s servers. Dish photos on the food cards show the local specialty, not the restaurant itself.</p><ul class="creditlist">{rows}</ul></main>'
    return page("Photo credits", body, "Photo credits", "credits")


def used_idea_photos():
    keys = set()
    for i in IDEAS:
        keys.add(i["img"])
        for w in i["wins"]:
            if w.get("img"):
                keys.add(w["img"])
    return keys


def roll_data():
    photos = {k: ALLPHOTOS[k] for k in used_idea_photos()}
    missing = [k for k in used_idea_photos() if k not in ALLPHOTOS]
    assert not missing, missing
    return json.dumps({"ideas": IDEAS, "photos": photos}, ensure_ascii=False).replace("</", "<\\/")


ROLL_JS = r"""
(function(){
var D=JSON.parse(document.getElementById('rolldata').textContent);
var TAG={Festival:'🎆',Flowers:'🌸',Leaves:'🍁',Snow:'❄️',Winter:'🧊',Illumination:'✨',Hatsumode:'⛩️',Fireworks:'🎇',Market:'🏮',Summer:'☀️',Season:'🗓️',Anytime:'📍'};
var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
var $=function(id){return document.getElementById(id)};
var st={span:'day',len:'day',last:null,pool:[]};
function tokyoToday(){try{return new Date().toLocaleDateString('en-CA',{timeZone:'Asia/Tokyo'})}catch(e){var d=new Date();return d.toISOString().slice(0,10)}}
function doy(md){var p=md.split('-');var d=new Date(Date.UTC(2026,+p[0]-1,+p[1]));return Math.round((d-Date.UTC(2026,0,1))/864e5)}
function inWin(w,n){var a=doy(w.frm),b=doy(w.to);return a<=b?(n>=a&&n<=b):(n>=a||n<=b)}
function fmtMD(md){var p=md.split('-');return MON[+p[0]-1]+' '+(+p[1])}
function fmtWin(w){return w.frm===w.to?'Usually on '+fmtMD(w.frm):'Usually '+fmtMD(w.frm)+' to '+fmtMD(w.to)}
function days(){var v=$('when').value||tokyoToday();var p=v.split('-');var base=new Date(Date.UTC(+p[0],+p[1]-1,+p[2]));var n=st.span==='week'?7:1;var out=[];
 for(var i=0;i<n;i++){var d=new Date(base.getTime()+i*864e5);var md=('0'+(d.getUTCMonth()+1)).slice(-2)+'-'+('0'+d.getUTCDate()).slice(-2);out.push({n:doy(md),y:d.getUTCFullYear(),label:MON[d.getUTCMonth()]+' '+d.getUTCDate()})}return out}
function build(){var ds=days();var ev=[],any=[];
 D.ideas.forEach(function(it){var ok=st.len==='day'?it.day:!!it.over;if(!ok)return;
  it.wins.forEach(function(w){if(ds.some(function(d){return inWin(w,d.n)}))ev.push({it:it,w:w})});
  if(it.any)any.push({it:it,w:null})});
 var evIds={};ev.forEach(function(x){evIds[x.it.id]=1});
 var pool=ev.slice();if(pool.length<3)any.forEach(function(x){if(!evIds[x.it.id])pool.push(x)});
 st.pool=pool;st.ev=ev.length;st.ds=ds;
 var r=ds.length>1?ds[0].label+' to '+ds[ds.length-1].label:ds[0].label;
 $('ctx').textContent=(ev.length?ev.length+' seasonal '+(ev.length===1?'idea':'ideas')+' for ':'Nothing seasonal on the list for ')+r+(ev.length<3?(ev.length?', plus a few anytime favourites.':', so the dice picks from anytime favourites.'):'.');
}
function pick(){var p=st.pool;if(!p.length)return null;var c=p.filter(function(x){return !st.last||x.it.id+(x.w?x.w.why:'')!==st.last});if(!c.length)c=p;
 var x=c[Math.floor(Math.random()*c.length)];st.last=x.it.id+(x.w?x.w.why:'');return x}
function el(t,c,txt){var e=document.createElement(t);if(c)e.className=c;if(txt!=null)e.textContent=txt;return e}
function link(href,txt,cls){var a=el('a',cls||'btn',txt);a.href=href;a.target='_blank';a.rel='noopener';return a}
function render(x){var it=x.it,w=x.w,ph=D.photos[(w&&w.img)||it.img];var tag=w?w.tag:'Anytime';var y=st.ds[0].y;
 var card=$('result');card.innerHTML='';
 var fig=el('div','rimg');var img=el('img');img.src=ph.src;img.alt=ph.cap;img.referrerPolicy='no-referrer';fig.appendChild(img);
 fig.appendChild(el('span','pill',(TAG[tag]||'📍')+' '+tag));
 var cost=st.len==='day'?it.cost:it.over.cost;fig.appendChild(el('span','cost',cost.split(', ')[0].split(' (')[0]));card.appendChild(fig);
 var b=el('div','rbody');var h=el('h2',null,it.name);var ja=el('span','ja',it.ja+' · '+it.area);h.appendChild(ja);b.appendChild(h);
 var why=el('div','why');why.appendChild(el('b',null,w?'Why then':'Good any time'));why.appendChild(el('p',null,w?w.why:it.any));
 if(w)why.appendChild(el('p','when','📅 '+fmtWin(w)+' (typical). Confirm this year’s dates.'));b.appendChild(why);
 if(w&&it.any)b.appendChild(el('p','also',it.any));
 var f=el('div','facts');[['⏱ Travel','One way, '+it.time],['💴 Rough solo cost',cost+(st.len==='day'?' for the day':'')],['🚆 How to get there',it.how]].forEach(function(r){var d=el('div');d.appendChild(el('small',null,r[0]));d.appendChild(el('p',null,r[1]));f.appendChild(d)});b.appendChild(f);
 if(st.len==='over'){var o=el('div','over');o.appendChild(el('h3',null,'🛏️ Overnight plan'));
  [['Stay',it.over.stay],['Day 1',it.over.d1],['Day 2',it.over.d2]].forEach(function(r){var d=el('div','orow');d.appendChild(el('b',null,r[0]));d.appendChild(el('p',null,r[1]));o.appendChild(d)});b.appendChild(o)}
 var acts=el('div','acts');acts.appendChild(link('https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(it.map),'📍 Map'));
 acts.appendChild(link('https://www.google.com/search?q='+encodeURIComponent(it.q+' '+y),'🔎 Check '+y+' dates'));
 if(it.link)acts.appendChild(link(it.link[1],'ℹ️ '+it.link[0]));b.appendChild(acts);
 var cr=el('p','credit');cr.appendChild(document.createTextNode('Photo: '+ph.cap+', '+ph.author+', '));cr.appendChild(link(ph.licurl,ph.lic,'plain'));cr.appendChild(document.createTextNode(' · '));cr.appendChild(link(ph.page,'source','plain'));b.appendChild(cr);
 card.appendChild(b);card.hidden=false;card.classList.remove('show');void card.offsetWidth;card.classList.add('show');
 others(x);
}
function others(cur){var box=$('others');box.innerHTML='';var seen={};seen[cur.it.id]=1;var list=[];
 st.pool.forEach(function(x){if(!x.w||seen[x.it.id])return;seen[x.it.id]=1;list.push(x)});
 if(!list.length){box.hidden=true;return}box.hidden=false;box.appendChild(el('h3',null,'Also on around then'));
 var ul=el('div','chips');list.slice(0,8).forEach(function(x){var c=el('button','chip',(TAG[x.w.tag]||'')+' '+x.it.name);c.type='button';c.onclick=function(){st.last=x.it.id+x.w.why;render(x);$('result').scrollIntoView({behavior:'smooth',block:'start'})};ul.appendChild(c)});box.appendChild(ul)}
var PIPS={1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
function face(n){var d=$('die');var s='';for(var i=0;i<9;i++)s+='<i'+(PIPS[n].indexOf(i)>-1?' class="on"':'')+'></i>';d.innerHTML=s}
var rolling=false;
function roll(){if(rolling)return;build();if(!st.pool.length){$('ctx').textContent='No ideas match. Try the other trip length.';return}
 rolling=true;var btn=$('rollbtn');btn.classList.add('rolling');btn.setAttribute('aria-busy','true');if(navigator.vibrate)try{navigator.vibrate(25)}catch(e){}
 var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;var t=0,steps=reduce?1:9;
 var iv=setInterval(function(){face(1+Math.floor(Math.random()*6));if(++t>=steps){clearInterval(iv);var x=pick();var n=1+Math.floor(Math.random()*6);face(n);
  setTimeout(function(){btn.classList.remove('rolling');btn.removeAttribute('aria-busy');rolling=false;render(x);$('rolllabel').textContent='Roll again';
   if(window.innerWidth<720)$('result').scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})},reduce?0:180)}},90)}
function seg(name,val){document.querySelectorAll('[data-'+name+']').forEach(function(b){var on=b.getAttribute('data-'+name)===val;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});}
document.querySelectorAll('[data-span]').forEach(function(b){b.onclick=function(){st.span=b.getAttribute('data-span');seg('span',st.span);$('whenlabel').textContent=st.span==='week'?'Week starting':'Date';build()}});
document.querySelectorAll('[data-len]').forEach(function(b){b.onclick=function(){st.len=b.getAttribute('data-len');seg('len',st.len);build()}});
$('when').value=tokyoToday();$('when').onchange=build;$('rollbtn').onclick=roll;face(5);build();
})();
"""


def old_page():
    cards = []
    for t in sorted([t for t in TS if iso(t)], key=iso, reverse=True):
        i = IMG[t.get("page_hero", t["hero"])]
        col, short = THEME[t["slug"]]
        ja = ' <a class="oldja" href="/manazuru-ja.html" lang="ja">日本語</a>' if t["slug"] == "manazuru" else ""
        cards.append(f"""<div class="tcard oldcard" style="--c:{col}"{dattr(iso(t))} data-count="1">
<a class="tcimg" href="/{t['slug']}.html">{img(t.get('page_hero', t['hero']))}</a>
<div class="tcbody"><p class="eyebrow">{e(t['date'])}</p><h2><a href="/{t['slug']}.html">{e(t['name'])}</a> <span class="ja">{e(t['ja'])}</span></h2><p>{e(t['tagline'])}</p>
<p class="meta"><a href="/{t['slug']}.html">Open the plan</a>{ja}</p>
<p class="credit">Photo: {e(i['author'])}, {e(i['lic'])}</p></div></div>""")
    body = f"""<main class="home oldpage">
<div class="wrap">
<header class="intro"><p class="eyebrow">Old</p><h1>Finished trips</h1>
<p class="lede">Trips whose day has passed, newest first. Each plan is kept as it was on the day.</p></header>
<p class="note" id="oldnone" hidden>No finished trips yet.</p>
<section class="cards">{''.join(cards)}</section>
</div>
</main>"""
    return page("Old trips · finished winter day trips", body, "Finished winter day trips, kept for reference.", "old", "#6b6a65")


def roll_page():
    n = len(IDEAS)
    body = f"""<main class="roll">
<section class="rollhead"><div class="wrap">
<span class="pill">🎲 Idea generator</span>
<h1>Roll a trip</h1>
<p class="tag">Pick a date or a week, choose a day trip or a night away, and roll. The dice picks from {n} places near Tokyo, favouring festivals, flowers, leaves, snow and lights that usually happen then.</p>
</div></section>
<div class="wrap">
<section class="panel" aria-label="Roll settings">
<div class="ctl"><small>When</small><div class="segs"><button type="button" class="on" data-span="day" aria-pressed="true">One day</button><button type="button" data-span="week" aria-pressed="false">A week</button></div></div>
<label class="ctl"><small id="whenlabel">Date</small><input type="date" id="when"></label>
<div class="ctl"><small>Trip length</small><div class="segs"><button type="button" class="on" data-len="day" aria-pressed="true">Day trip</button><button type="button" data-len="over" aria-pressed="false">Overnight</button></div></div>
<p class="ctx" id="ctx" aria-live="polite"></p>
<button type="button" class="rollbtn" id="rollbtn" aria-label="Roll the dice"><span class="die" id="die" aria-hidden="true"></span><span id="rolllabel">Roll the dice</span></button>
</section>
<article class="result" id="result" hidden aria-live="polite"></article>
<section class="others" id="others" hidden></section>
<p class="note rollnote">Dates are the usual yearly windows from official and travel guides, not this year's confirmed dates. Tap "Check dates" before you go. Costs are rough solo estimates for trains or buses, entry and simple meals.</p>
</div>
</main>
<script type="application/json" id="rolldata">{roll_data()}</script>
<script>{ROLL_JS}</script>"""
    return page("Roll a trip · random day trip and overnight ideas from Tokyo", body,
                "Roll the dice for a random day trip or overnight idea from Tokyo that fits what usually happens on a date or week.",
                "roll", ACCENT)


ROLL_CSS = r"""
.optwrap{overflow-x:auto;margin:.8rem 0 1rem}
.opts{border-collapse:collapse;width:100%;font-size:.9rem;min-width:560px}
.opts th,.opts td{border-bottom:1px solid var(--line);padding:.5rem .45rem;text-align:left;vertical-align:top}
.opts thead th{font-weight:600;color:var(--muted,#6b6a65)}
.opts tbody th{font-weight:600}
.planb.option summary{font-size:1.02rem}
.optstatus{margin:.7rem 0 .3rem;font-weight:500}
.shotcard{display:block!important}
.shotcard figure{margin:0}
.shotcard img{display:block;width:100%;object-fit:cover;background:var(--soft)}
.shotlead img{aspect-ratio:3/2}
.shotcard figcaption{font-size:.74rem;line-height:1.4;color:#4a4740;padding:.4rem .1rem 0}
.shotlead figcaption{padding:.45rem 1rem 0}
.shotcard figcaption span{display:block;font-size:.66rem;color:var(--mute)}
.shotcard figcaption a{color:var(--mute)}
.shots{display:grid;grid-template-columns:1fr 1fr;gap:.8rem .6rem;padding:.2rem 1rem 1rem}
.shots img{aspect-ratio:4/3;border-radius:8px}
.shots figure:last-child:nth-child(odd){grid-column:1/-1}
.shots figure:last-child:nth-child(odd) img{aspect-ratio:16/9}
.phototip{background:var(--soft);border-radius:8px;padding:.6rem .75rem;font-size:.86rem!important}
.phototip b{display:block;font-size:.74rem;color:var(--c);font-weight:600;margin-bottom:.1rem}
@media (min-width:720px){.shots{grid-template-columns:repeat(3,1fr)}.shots figure:last-child:nth-child(odd){grid-column:auto}.shots figure:last-child:nth-child(odd) img{aspect-ratio:4/3}}

/* Roll page */
.rollhead{padding:2.2rem 0 1.2rem}
.rollhead h1{margin:.4rem 0 .4rem}
.panel{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:1.1rem;display:grid;gap:1rem}
.ctl{display:grid;gap:.4rem}.ctl small{font-size:.75rem;font-weight:500;color:var(--mute)}
.segs{display:grid;grid-template-columns:1fr 1fr;background:var(--soft);border:1px solid var(--line);border-radius:12px;padding:3px;gap:3px}
.segs button{font:inherit;font-weight:500;font-size:.92rem;border:0;background:transparent;color:var(--mute);padding:.55rem;border-radius:9px;cursor:pointer}
.segs button.on{background:var(--card);color:var(--ink);box-shadow:0 1px 2px rgba(40,30,10,.1)}
.ctl input[type=date]{font:inherit;font-size:1rem;padding:.6rem .8rem;border:1px solid var(--line);border-radius:12px;background:var(--card);color:var(--ink);width:100%;min-height:2.8rem}
.ctx{margin:0;font-size:.88rem;color:var(--mute)}
.rollbtn{font:inherit;display:flex;align-items:center;justify-content:center;gap:.8rem;width:100%;border:0;border-radius:14px;padding:.8rem 1rem;background:var(--ink);color:#faf9f5;font-size:1.05rem;font-weight:500;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s,background .2s}
.rollbtn:hover{background:#3d3b36}.rollbtn:active{transform:scale(.98)}
.die{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:2px;width:2.5rem;height:2.5rem;padding:.38rem;background:#faf9f5;border-radius:10px}
.die i{display:block;border-radius:50%}.die i.on{background:var(--c)}
.rollbtn.rolling .die{animation:tumble .9s cubic-bezier(.3,.7,.4,1)}
@keyframes tumble{0%{transform:rotate(0) translateY(0)}20%{transform:rotate(-120deg) translateY(-12px) scale(1.06)}45%{transform:rotate(-260deg) translateY(2px)}70%{transform:rotate(-340deg) translateY(-5px)}100%{transform:rotate(-360deg) translateY(0)}}
@media (prefers-reduced-motion:reduce){.rollbtn.rolling .die{animation:none}.result.show{animation:none}}
.result{margin-top:1.2rem;background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;scroll-margin-top:5.5rem}
.result.show{animation:reveal .45s cubic-bezier(.2,.8,.2,1)}
@keyframes reveal{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.rimg{position:relative;aspect-ratio:16/10;background:var(--soft)}
.rimg img{width:100%;height:100%;object-fit:cover;display:block}
.rimg .pill{position:absolute;left:.75rem;top:.75rem;background:rgba(250,249,245,.92);color:var(--ink)}
.rimg .cost{position:absolute;right:.75rem;bottom:.75rem;max-width:62%;text-align:right;background:rgba(250,249,245,.92);color:var(--ink);font-weight:500;font-size:.8rem;padding:.28rem .65rem;border-radius:999px}
.rbody{padding:1.1rem 1.15rem 1.2rem}
.rbody h2{margin:0 0 .9rem;font-size:1.6rem}
.rbody .why{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:.75rem .9rem}
.rbody .why b{font-size:.75rem;font-weight:600;color:var(--c)}.rbody .why p{margin:.25rem 0 0}
.why .when{font-size:.86rem;color:var(--mute);margin-top:.45rem}
.also{color:var(--mute);font-size:.92rem;margin:.75rem 0 0}
.facts{display:grid;gap:.5rem;margin-top:.9rem}
.facts div{border-top:1px solid var(--line);padding:.55rem 0 0}
.facts small{font-size:.75rem;color:var(--mute)}.facts p{margin:.1rem 0 0;font-size:.94rem}
.over{margin-top:1rem;border:1px solid var(--line);border-radius:14px;padding:.85rem .95rem;background:var(--soft)}
.over h3{margin:0 0 .4rem}.orow{display:grid;grid-template-columns:3.4rem 1fr;gap:.5rem;padding:.4rem 0;border-top:1px solid var(--line)}
.orow b{font-size:.82rem;font-weight:600;color:var(--c)}.orow p{margin:0;font-size:.92rem}
.acts{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}
.acts .btn{text-decoration:none;font-weight:500;font-size:.85rem;padding:.45rem .85rem;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink)}
.result .credit{font-size:.7rem;color:var(--mute);margin:1rem 0 0}.result .credit a{color:var(--mute)}
.others{margin-top:1.4rem}.others h3{margin:0 0 .6rem}
.others .chips{display:flex;flex-wrap:wrap;gap:.45rem}
.others .chip{font:inherit;font-size:.86rem;font-weight:500;border:1px solid var(--line);background:var(--card);border-radius:999px;padding:.42rem .8rem;cursor:pointer;color:var(--ink)}
.rollnote{margin:1.4rem 0 0}
.rollcta{display:flex;align-items:center;gap:1rem;margin:2.4rem 0 0;padding:1.1rem 1.2rem;border-radius:20px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line)}
.rollcta b{font-family:var(--serif);font-weight:500;font-size:1.2rem}
.minidie{flex:none;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);width:2.8rem;height:2.8rem;padding:.42rem;background:var(--soft);border:1px solid var(--line);border-radius:11px;transform:rotate(-8deg)}
.minidie i{width:.45rem;height:.45rem;border-radius:50%;background:var(--accent)}
.minidie i:nth-child(1){grid-area:1/1}.minidie i:nth-child(2){grid-area:1/3}.minidie i:nth-child(3){grid-area:2/2}.minidie i:nth-child(4){grid-area:3/1}.minidie i:nth-child(5){grid-area:3/3}
@media (min-width:720px){.panel{grid-template-columns:1fr 1fr 1fr;align-items:end}.ctx,.rollbtn{grid-column:1/-1}
.result{display:grid;grid-template-columns:1fr 1fr}.rimg{aspect-ratio:auto;min-height:100%}.facts{grid-template-columns:1fr 1fr}.facts div:last-child{grid-column:1/-1}}

.routemap{height:340px;border-radius:14px;border:1px solid #e6e2d8;margin:.6rem 0 1rem;background:#eef0ea;z-index:0}
.rpin span{display:flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;background:var(--c);color:#fff;font:600 13px/1 system-ui,sans-serif;border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.3)}
.routelegs{list-style:none;padding:0;margin:0 0 .6rem;display:grid;gap:.5rem}
.routelegs li{display:flex;gap:.7rem;align-items:flex-start;background:#fff;border:1px solid #e6e2d8;border-radius:12px;padding:.7rem .8rem}
.routelegs .rn{flex:none;width:24px;height:24px;border-radius:50%;background:var(--c);color:#fff;display:flex;align-items:center;justify-content:center;font-size:.8rem;font-weight:600}
.routelegs div{flex:1}.routelegs p{margin:.15rem 0 0;color:#6b675e;font-size:.9rem}
.routelegs em{font-style:normal;text-align:right;font-size:.85rem;color:#3d3a33;white-space:nowrap}
"""


CSS = r"""
:root{--bg:#faf9f5;--card:#fffefb;--soft:#f3f0e8;--ink:#2b2a27;--mute:#6e6a60;--line:#e5e0d3;--accent:#b5573a;--r:18px;
--serif:"Source Serif 4","Iowan Old Style","Palatino Linotype",Georgia,serif;
--sans:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans","Noto Sans JP",Roboto,sans-serif}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:6rem}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--sans);-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%}
h1,h2,h3{font-family:var(--serif);font-weight:500;letter-spacing:-.01em;line-height:1.2}
h1{font-size:clamp(2.2rem,8.5vw,3.4rem);margin:.3rem 0 .6rem;letter-spacing:-.02em}
h2{font-size:1.55rem;margin:3rem 0 .9rem}
h3{font-size:1.12rem;margin:0}
.ja{display:block;color:var(--mute);font-family:var(--sans);font-size:.82rem;font-weight:400;letter-spacing:0}
h1 .ja{display:inline;font-size:.45em;margin-left:.35rem}
.note{color:var(--mute);font-size:.88rem;margin:-.4rem 0 1.1rem}
.eyebrow{margin:0;font-size:.8rem;font-weight:500;color:var(--c)}
.lede{margin:0;font-size:1.1rem;color:#4a4740;max-width:36rem}

/* Top bar */
.bar{position:sticky;top:0;z-index:20;padding:.55rem 0 .5rem;padding-top:max(.55rem,env(safe-area-inset-top));
background:rgba(250,249,245,.92);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.brand{display:block;max-width:960px;margin:0 auto;padding:0 1.1rem .35rem;font-family:var(--serif);font-size:1.05rem;text-decoration:none}
.daynav{display:flex;gap:.35rem;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;max-width:960px;margin:0 auto;padding:0 1.1rem}
.daynav::-webkit-scrollbar{display:none}
.daynav a{flex:none;display:flex;gap:.3rem;align-items:baseline;line-height:1;padding:.42rem .7rem;border-radius:999px;text-decoration:none;border:1px solid var(--line);background:var(--card)}
.daynav a b{font-size:.78rem;font-weight:600;color:var(--c)}.daynav a span{font-size:.78rem;color:var(--mute)}
.daynav a.on{background:var(--ink);border-color:var(--ink)}.daynav a.on b,.daynav a.on span{color:#faf9f5}

.wrap{max-width:760px;margin:0 auto;padding:0 1.1rem 1rem}
.plain{padding-top:2rem}
.intro{padding:2.4rem 0 1.4rem}
.herostats{display:flex;flex-wrap:wrap;gap:.4rem 1.2rem;margin:1rem 0 0;font-size:.9rem;color:var(--mute)}
.herostats b{color:var(--ink);font-weight:600}.herostats a{color:inherit}
.daynav a[data-past]:not(.on){display:none}
.home:not(.oldpage) [data-past]{display:none}
.oldpage .tcard:not([data-past]){display:none}
.oldcard{text-decoration:none}.oldcard h2 a{color:inherit;text-decoration:none}.oldcard .meta a{color:var(--c);font-weight:500}.oldja{margin-left:.8rem}
.heroimg{margin:0;border-radius:22px;overflow:hidden;border:1px solid var(--line);background:var(--soft)}
.heroimg img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
.heroimg figcaption{font-size:.7rem;color:var(--mute);padding:.5rem .85rem;background:var(--card)}
.heroimg figcaption a{color:var(--mute)}
.pill{display:inline-block;font-weight:500;font-size:.78rem;padding:.28rem .7rem;border-radius:999px;background:var(--soft);border:1px solid var(--line);color:var(--ink)}

/* Stats */
.stats{display:grid;grid-template-columns:1fr 1fr;margin:1.4rem 0 0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.stats div{padding:.8rem 1rem;border-bottom:1px solid var(--line)}
.stats div:nth-child(odd){border-right:1px solid var(--line)}
.stats div:nth-last-child(-n+2){border-bottom:0}
.stats div.wide:nth-child(n){grid-column:span 2;border-right:0;border-top:1px solid var(--line);margin-top:-1px}
.stats dt{font-size:.75rem;color:var(--mute)}
.stats dd{margin:.15rem 0 0;font-size:.95rem;font-weight:500;line-height:1.35}

/* Book ahead */
.book h2{margin-top:2.2rem}
.book ul{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.book li{display:grid;grid-template-columns:auto 1fr;gap:.8rem;padding:.9rem 1rem;border-bottom:1px solid var(--line)}
.book li:last-child{border:0}
.book li b{display:block;font-weight:600;font-size:.95rem}
.book li p{margin:.2rem 0 0;font-size:.9rem;color:#4a4740}
.lvl{align-self:start;font-size:.72rem;font-weight:600;padding:.22rem .55rem;border-radius:999px;white-space:nowrap;margin-top:.1rem}
.advisable .lvl{background:#f6e4dc;color:#8f3b22}
.booked .lvl{background:#dfe8f3;color:#24476e}
.optional .lvl{background:#efe9da;color:#6b5a2e}
.none .lvl{background:#e6ece4;color:#3f5a44}
.tobook li a{display:block;text-decoration:none;padding:.1rem 0}
.tobook li{display:block;border-left:3px solid var(--c)}
.tobook b{font-weight:600}.tobook span{display:block;font-size:.9rem;color:#4a4740;margin-top:.15rem}

.jump{display:flex;gap:.35rem;overflow-x:auto;margin:1.8rem 0 0;scrollbar-width:none}
.jump::-webkit-scrollbar{display:none}
.jump a{flex:none;text-decoration:none;font-weight:500;font-size:.86rem;padding:.4rem .85rem;border-radius:999px;border:1px solid var(--line);background:var(--card)}

/* Callouts */
.callout{border-radius:var(--r);padding:1rem 1.1rem;margin:1.4rem 0;border:1px solid var(--line);background:var(--card)}
.callout b{display:block;margin-bottom:.3rem;font-family:var(--serif);font-weight:600;font-size:1.02rem}
.callout p{margin:0;color:#4a4740}.callout ul{margin:.2rem 0 0;padding-left:1.1rem;color:#4a4740}.callout li{margin:.35rem 0}
.why{border-left:3px solid var(--c)}
.warn{background:#fbf5ea}
.cold{background:#f2f4ef}
.eventlist{list-style:none;margin:0;padding:0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.eventlist li{padding:.85rem 1rem;border-bottom:1px solid var(--line);font-size:.95rem}
.eventlist li:last-child{border:0}

/* Timeline */
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:3.15rem;top:.6rem;bottom:.6rem;width:1px;background:var(--line)}
.tl>li{display:grid;grid-template-columns:2.6rem 1fr;gap:1.1rem;position:relative;margin-bottom:.9rem}
.tl time{font-weight:500;font-size:.82rem;font-variant-numeric:tabular-nums;padding-top:.75rem;text-align:right;color:var(--mute)}
.tl>li::after{content:"";position:absolute;left:2.95rem;top:1.05rem;width:.45rem;height:.45rem;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px var(--bg)}
.stop time{color:var(--ink)}
.stopcard{background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.stimg{background:var(--soft)}
.stimg img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.stbody{padding:.9rem 1rem 1rem}
.stbody>p{margin:.45rem 0 0;font-size:.94rem;color:#4a4740}
.kind{display:block;font-size:.74rem;font-weight:600;color:var(--c);margin-bottom:.2rem}
.phcredit{font-size:.68rem!important;color:var(--mute)!important;margin:.7rem 0 0!important;line-height:1.45}
.phcredit a{color:var(--mute)}
.leg::after{background:var(--bg)!important;border:1px solid var(--mute)}
.legbox{padding:.55rem 0 .2rem}
.legmeta{margin:0 0 .15rem;font-size:.75rem;font-weight:500;color:var(--mute)}
.legbox h3{font-family:var(--sans);font-size:.95rem;font-weight:600}
.legbox>p{margin:.3rem 0 0;font-size:.88rem;color:#5a564d}
.mapbtn{display:inline-flex;align-items:center;gap:.25rem;margin-top:.6rem;font-size:.8rem;font-weight:500;text-decoration:none;color:var(--ink);border:1px solid var(--line);background:var(--bg);padding:.3rem .7rem;border-radius:999px}
.mapbtn svg{width:.85rem;height:.85rem;fill:var(--c)}
.planb{margin-top:1.2rem;background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:.9rem 1rem}
.planb summary{font-weight:600;cursor:pointer}
.planb .tl{margin-top:1rem}
.planb.alt{border:2px solid var(--c);scroll-margin-top:6rem}
.planb.alt summary{font-family:var(--serif);font-size:1.25rem;font-weight:500}
#after{margin-top:2.2rem;scroll-margin-top:4rem}
.after{padding:0;overflow:hidden;scroll-margin-top:6rem}
.after[open]{border:2px solid var(--c);overflow:visible}
.after summary{display:grid;grid-template-columns:6.2rem 1fr 1.2rem;gap:.1rem .85rem;align-items:center;padding:.8rem;list-style:none;font-weight:400}
.after summary::-webkit-details-marker{display:none}
.after summary::after{content:"";width:.6rem;height:.6rem;border-right:2.5px solid var(--c);border-bottom:2.5px solid var(--c);transform:rotate(45deg);grid-column:3;grid-row:1;justify-self:center}
.after[open]>summary::after{transform:rotate(225deg)}
.after summary img{width:6.2rem;height:5.4rem;object-fit:cover;border-radius:12px;background:var(--soft)}
.ab{display:flex;flex-direction:column;gap:.15rem}
.an{font-size:.74rem;font-weight:600;color:var(--c)}
.ab b{font-family:var(--serif);font-size:1.12rem;font-weight:500;line-height:1.25}
.aw{font-size:.84rem;color:#5a564d;line-height:1.35}
.am{grid-column:1/-1;display:grid;gap:.15rem;margin-top:.55rem;padding-top:.55rem;border-top:1px solid var(--line);font-size:.86rem}
.am>span{display:grid;grid-template-columns:6.2rem 1fr;gap:.85rem}
.am i{font-style:normal;color:var(--mute)}.am em{font-style:normal;font-weight:600}
.after .tl{padding:0 1rem 1rem;margin-top:.6rem}
#end{margin-top:2.2rem;scroll-margin-top:4rem}
.branches{padding:.2rem .7rem .8rem;border-top:1px solid var(--line);background:var(--soft);border-radius:0 0 var(--r) var(--r)}
.branches>h3{margin:.9rem .2rem 0}
.branch{margin-top:.8rem}
.branch .tl{padding:0 .7rem .4rem}
.tohome{display:grid;grid-template-columns:auto 1fr;gap:.1rem .8rem;margin:0 1rem 1rem;padding:.75rem .9rem;border:1px dashed var(--c);border-radius:var(--r);text-decoration:none;color:var(--ink);font-size:.94rem}
.tohome time{font-weight:600;font-variant-numeric:tabular-nums}.tohome span{grid-column:2;font-size:.8rem;color:var(--c);font-weight:500}
.branch .tohome{margin:.2rem .7rem .8rem}
.fold{margin-top:.7rem;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:clip;scroll-margin-top:6rem}
.fold>summary{display:grid;grid-template-columns:1fr 1.2rem;gap:.1rem .8rem;align-items:center;padding:.85rem 1rem;cursor:pointer;list-style:none}
.fold>summary::-webkit-details-marker{display:none}
.fold>summary::after{content:"";width:.55rem;height:.55rem;border-right:2.5px solid var(--c);border-bottom:2.5px solid var(--c);transform:rotate(45deg);grid-column:2;grid-row:1/3;justify-self:center}
.fold[open]>summary::after{transform:rotate(225deg)}
.fold>summary h2{margin:0;font-size:1.15rem;line-height:1.25}
.fold>summary span{font-size:.84rem;color:#5a564d;line-height:1.35}
.fold[open]>summary{border-bottom:1px solid var(--line)}
.foldin{padding:1rem 1.1rem 1.1rem}
.foldin>:first-child{margin-top:0}.foldin>p{margin:.4rem 0 0}
.foldin .wx{margin:0;border:0;padding:0;background:none}
.foldin>.foods{scroll-padding-left:1.1rem}.foldin>.note{margin-bottom:.9rem}
.foldlist{margin:0;padding-left:1.1rem;color:#4a4740}.foldlist li{margin:.4rem 0}
.fh{margin:1.6rem 0 .7rem}
.folds{margin-top:1.1rem}
.planlead{margin:.6rem 0 .8rem;font-size:.94rem}
.planfig{margin:0}.planfig img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:12px}.planfig figcaption{font-size:.72rem;color:var(--mute);margin-top:.35rem}

/* Gallery */
.gallery{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;margin:2.6rem -1.1rem 0;padding:0 1.1rem .4rem;scrollbar-width:none}
.gallery::-webkit-scrollbar{display:none}
.gallery figure{flex:0 0 84%;max-width:460px;scroll-snap-align:start;margin:0;background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.gallery img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:var(--soft)}
.gallery figcaption{font-size:.7rem;color:var(--mute);padding:.55rem .85rem}
.gallery figcaption b{display:block;color:var(--ink);font-weight:500;font-size:.85rem}
.gallery figcaption a{color:var(--mute)}

/* Food */
.foods{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -1.1rem;padding:0 1.1rem .6rem;scrollbar-width:none}
.foods::-webkit-scrollbar{display:none}
.food{flex:0 0 80%;max-width:320px;scroll-snap-align:start;background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column}
.fimg{background:var(--soft)}
.fimg img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover}
.fbody{padding:.9rem 1rem 1rem;display:flex;flex-direction:column;flex:1}
.fbody>p{margin:.4rem 0 0;font-size:.9rem;color:#4a4740}
.fbody .where{color:var(--mute);font-size:.8rem;margin-top:.5rem}
.fbody .hours{font-size:.82rem;font-weight:500;color:var(--ink);margin-top:auto;padding-top:.6rem}
.fbody .mapbtn{align-self:flex-start}

/* Fees and budget */
.fees{list-style:none;margin:0;padding:0;background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.fees li{display:flex;justify-content:space-between;gap:.8rem;padding:.8rem 1rem;border-bottom:1px solid var(--line)}
.fees li:last-child{border:0}
.fees b{display:block;font-size:.93rem;font-weight:600}.fees span{display:block;font-size:.82rem;color:var(--mute)}
.fees em{font-style:normal;font-weight:500;font-size:.85rem;text-align:right;max-width:45%}
.budget{background:var(--card);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.btotal{display:flex;justify-content:space-between;align-items:baseline;padding:1rem;border-bottom:1px solid var(--line);background:var(--soft)}
.btotal span{font-size:.85rem;color:var(--mute)}.btotal b{font-family:var(--serif);font-weight:500;font-size:1.35rem}
.budget ul{list-style:none;margin:0;padding:.2rem 0}
.budget li{display:flex;justify-content:space-between;gap:1rem;padding:.65rem 1rem;font-size:.88rem;border-bottom:1px solid var(--line)}
.budget li:last-child{border:0}.budget li b{white-space:nowrap;font-weight:500}

/* Next trip */
.nextcard{display:grid;grid-template-columns:7rem 1fr;align-items:center;gap:1rem;margin-top:2.6rem;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;background:var(--card);text-decoration:none}
.nextcard img{display:block;width:100%;height:100%;aspect-ratio:1;object-fit:cover}
.nextcard span{font-size:.8rem;color:var(--mute)}.nextcard b{display:block;font-family:var(--serif);font-weight:500;font-size:1.5rem}
.nextcard .ja{display:inline;margin-left:.3rem;font-size:.85rem}
.pager{display:flex;justify-content:space-between;margin:1.4rem 0 0;font-weight:500;font-size:.9rem}
.pager a{text-decoration:none;color:var(--mute)}

/* Home */
.cal{display:grid;grid-template-columns:repeat(6,1fr);gap:.4rem}
.day.gap{border:0;background:none;display:flex;align-items:center;justify-content:center;color:var(--mute)}
.day.gap span{font-size:1.2rem}
.day{border-radius:14px;padding:.55rem .3rem;text-align:center;text-decoration:none;line-height:1.15;background:var(--card);border:1px solid var(--line)}
.day small{display:block;font-size:.68rem;color:var(--mute)}
.day b{display:block;font-family:var(--serif);font-weight:500;font-size:1.35rem;margin:.1rem 0}
.day span{display:block;font-size:.68rem;font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.day.trip{border-color:var(--c);box-shadow:inset 0 -3px 0 var(--c)}.day.trip span{color:var(--c)}
.day.free span,.day.rest span{color:var(--mute);font-weight:400}.day.rest{background:var(--soft)}
.home-book .tobook{border:0;background:none;border-radius:0;display:grid;gap:.6rem}
.home-book .tobook li{border:1px solid var(--line);border-left:3px solid var(--c);border-radius:14px;background:var(--card);padding:.8rem 1rem}
.cards{display:grid;gap:1.2rem;margin-top:3rem}
.tcard{display:block;background:var(--card);border:1px solid var(--line);border-radius:22px;overflow:hidden;text-decoration:none;transition:border-color .2s}
.tcard:hover{border-color:#cfc8b6}
.tcimg img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:var(--soft)}
.tcbody{padding:1rem 1.15rem 1.15rem}
.tcbody h2{margin:.25rem 0 0;font-size:1.7rem}
.tcbody h2 .ja{display:inline;margin-left:.35rem;font-size:.85rem}
.tcbody>p{margin:.4rem 0 0;color:#4a4740;font-size:.94rem}
.tcbody>p.eyebrow{margin:0;font-size:.8rem}
.hl{list-style:none;display:flex;flex-wrap:wrap;gap:.35rem;margin:.8rem 0 0;padding:0}
.hl li{font-size:.76rem;font-weight:500;color:var(--ink);background:var(--soft);border:1px solid var(--line);padding:.2rem .6rem;border-radius:999px}
.tcbody .meta{font-size:.82rem;color:var(--mute);margin-top:.85rem}
.tcbody .credit{font-size:.66rem;color:var(--mute);margin:.3rem 0 0;opacity:.8}
.essentials{margin:0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.essentials div{padding:.85rem 1rem;border-bottom:1px solid var(--line)}
.essentials div:last-child{border:0}
.essentials dt{font-family:var(--serif);font-weight:600}
.essentials dd{margin:.15rem 0 0;font-size:.92rem;color:#4a4740}
.creditlist{list-style:none;padding:0;margin:0;border:1px solid var(--line);border-radius:var(--r);background:var(--card);overflow:hidden}
.creditlist li{padding:.75rem 1rem;border-bottom:1px solid var(--line)}
.creditlist li:last-child{border:0}
.creditlist li>a{font-weight:500;text-decoration:none}.creditlist span{display:block;font-size:.85rem;color:var(--mute)}

.foot{max-width:760px;margin:3rem auto 0;padding:1.4rem 1.1rem 3rem;color:var(--mute);font-size:.78rem;border-top:1px solid var(--line)}

@media (min-width:720px){
.stats{grid-template-columns:repeat(4,1fr)}
.stats div{border-bottom:0;border-right:1px solid var(--line)}.stats div:last-child{border-right:0}.stats div.wide:nth-child(n){border-top:0;margin-top:0}
.cards{grid-template-columns:1fr 1fr}
.cal{grid-template-columns:repeat(10,1fr)}
.foods{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));overflow:visible;margin:0;padding:0}
.food{max-width:none}
.gallery figure{flex-basis:48%}
.stopcard{display:grid;grid-template-columns:38% 1fr}.stimg img{height:100%;aspect-ratio:auto;min-height:11rem}
.stopcard:not(:has(.stimg)){display:block}
.tl>li{grid-template-columns:3.2rem 1fr}.tl::before{left:3.75rem}.tl>li::after{left:3.55rem}
}
"""

os.makedirs(OUT, exist_ok=True)
DATED = [t for t in TS if t["date"] != NODATE]
for t in TS:
    k = DATED.index(t) if t in DATED else None
    with open(os.path.join(OUT, t["slug"] + ".html"), "w") as f:
        f.write(trip_page(t, DATED[k - 1] if k else None, DATED[k + 1] if k is not None and k + 1 < len(DATED) else None))
open(os.path.join(OUT, "index.html"), "w").write(index())
open(os.path.join(OUT, "credits.html"), "w").write(credits())
open(os.path.join(OUT, "roll.html"), "w").write(roll_page())
open(os.path.join(OUT, "old.html"), "w").write(old_page())
open(os.path.join(OUT, "style.css"), "w").write(CSS.strip() + "\n" + ROLL_CSS.strip() + "\n" + rides.CSS.strip() + "\n")
open(os.path.join(OUT, "README.md"), "w").write(
    "# Winter day trips from Tokyo\n\nStatic site: eight hour-by-hour winter day trips (Dec 25, 2026 to Jan 4, 2027). "
    "Plain HTML and CSS, no build step on Vercel.\n\nTo regenerate: `python3 build/gen.py .`\n\n"
    "Photos are hotlinked from Wikimedia Commons; credits are on credits.html.\n")
import ja
ja.run(OUT)
print("ok", sorted(os.listdir(OUT)))
