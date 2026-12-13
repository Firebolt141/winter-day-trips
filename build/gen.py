# -*- coding: utf-8 -*-
# Generates the static site. Usage: python3 gen.py <outdir>
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import IMG, TRIPS
from ideas import IDEAS, PHOTOS
import json

OUT = sys.argv[1]
e = html.escape
CHECKED = ("Prices, hours and times were checked on Dec 13, 2026. Times marked typical are a guide: "
           "check Jorudan or Navitime on the day. Over New Year (about Dec 30 to Jan 3) many lines run holiday timetables.")

TS = sorted(TRIPS, key=lambda t: t["order"])

# Per-trip colour and short label
THEME = {
    "hakone": ("#047857", "Hakone"),
    "nikko": ("#b91c1c", "Nikko"),
    "ashikaga": ("#7c3aed", "Ashikaga"),
    "kamakura-enoshima": ("#1d4ed8", "Kamakura"),
    "takao": ("#c2410c", "Takao"),
    "kawagoe": ("#9a3412", "Kawagoe"),
}

MODE = {"train": ("🚆", "Train"), "bus": ("🚌", "Bus"), "boat": ("⛴️", "Boat"), "cable": ("🚡", "Cable car / ropeway"),
        "walk": ("🚶", "Walk"), "ticket": ("🎫", "Ticket")}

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
    ("nikko", "07:10"): ("train", "1h50", "¥3,340 (locals ¥1,400)"),
    ("nikko", "09:00"): ("ticket", "", "¥2,300"),
    ("nikko", "09:10"): ("bus", "50 min", "In bus pass"),
    ("nikko", "11:20"): ("bus", "40 min", "In bus pass"),
    ("nikko", "16:15"): ("walk", "30 min", "Free (bus ¥350)"),
    ("nikko", "17:30"): ("train", "1h50–2h30", "¥1,400 to ¥3,340"),
    ("ashikaga", "10:00"): ("train", "1h46", "¥1,000"),
    ("ashikaga", "11:50"): ("walk", "10 min", "Free"),
    ("ashikaga", "15:30"): ("train", "Short ride", ""),
    ("ashikaga", "18:45"): ("train", "About 2h", "≈ ¥1,500–2,000"),
    ("kamakura-enoshima", "08:00"): ("train", "1h", "Freepass ¥1,640"),
    ("kamakura-enoshima", "09:10"): ("train", "30 min", "In Freepass"),
    ("kamakura-enoshima", "13:00"): ("train", "25 min + 15 min walk", "In Freepass"),
    ("kamakura-enoshima", "18:30"): ("train", "1h15", "In Freepass"),
    ("takao", "02:00"): ("train", "47 min", "≈ ¥500 + ¥400 seat"),
    ("takao", "03:00"): ("cable", "Queue 60–90 min", "¥490 one way"),
    ("takao", "08:30"): ("cable", "", "¥490 one way"),
    ("takao", "10:45"): ("train", "50–60 min", "≈ ¥500"),
    ("kawagoe", "08:00"): ("train", "30 min", "≈ ¥490"),
    ("kawagoe", "08:40"): ("bus", "Walk 20 min", ""),
    ("kawagoe", "16:00"): ("train", "", "≈ ¥490"),
}

ICON_MAP = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6a2.5 2.5 0 0 1 0 5.5z"/></svg>')


def maplink(q):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + e(q).replace(" ", "+")


def mapbtn(q, label="Map"):
    return f'<a class="mapbtn" href="{maplink(q)}" target="_blank" rel="noopener">{ICON_MAP}{label}</a>' if q else ""


def daynum(t):
    # "Fri Dec 25" -> ("Fri", "Dec", "25")
    return t["date"].split()


def credit(i):
    return (f'Photo: {e(i["author"])}, <a href="{i["licurl"]}" rel="license noopener">{e(i["lic"])}</a> · '
            f'<a href="{i["page"]}">source</a>')


def daynav(cur):
    chips = []
    for t in TS:
        wd, mo, d = daynum(t)
        col, short = THEME[t["slug"]]
        on = ' aria-current="page" class="on"' if cur == t["slug"] else ""
        chips.append(f'<a href="/{t["slug"]}.html" style="--c:{col}"{on}><b>{mo} {d}</b><span>{short}</span></a>')
    home = ' aria-current="page" class="on"' if cur == "home" else ""
    roll = ' aria-current="page" class="on"' if cur == "roll" else ""
    return (f'<nav class="daynav" aria-label="Trips"><a href="/"{home} class="homechip" style="--c:#111827">'
            f'<b>All</b><span>Overview</span></a>'
            f'<a href="/roll.html"{roll} class="rollchip" style="--c:#e11d48"><b>🎲 Roll</b><span>Ideas</span></a>{"".join(chips)}</nav>')


def page(title, body, desc, cur, color="#111827", preload=None):
    pre = f'<link rel="preload" as="image" href="{preload}">' if preload else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="{color}">
<link rel="preconnect" href="https://thumb.wikimedia.org">
{pre}
<link rel="stylesheet" href="/style.css">
</head>
<body style="--c:{color}">
<header class="bar"><a href="/" class="brand">冬<span>Winter Day Trips</span></a>{daynav(cur)}</header>
{body}
<footer class="foot">
<p>{e(CHECKED)}</p>
<p>Photos from Wikimedia Commons under their own licenses. <a href="/credits.html">Photo credits</a></p>
</footer>
</body>
</html>
"""


def leg(t, step):
    tm, title, ja, detail, mq, kind = step
    mode, dur, fare = LEGS.get((t["slug"], tm), ("train", "", ""))
    ic, lab = MODE[mode]
    chips = ""
    if dur:
        chips += f'<span class="chip">⏱ {e(dur)}</span>'
    if fare:
        chips += f'<span class="chip">¥ {e(fare.replace("¥", "", 1)) if fare.startswith("¥") else e(fare)}</span>'
    jah = f'<span class="ja">{e(ja)}</span>' if ja else ""
    return f"""<li class="leg"><time>{e(tm)}</time><div class="legbox">
<div class="mode" title="{lab}">{ic}</div>
<div class="legmain"><h3>{e(title)}</h3>{jah}<div class="chips">{chips}</div>
<p>{e(detail)}</p>{mapbtn(mq)}</div></div></li>"""


def stop(step):
    tm, title, ja, detail, mq, kind = step
    lab = {"see": "See", "eat": "Eat", "tip": "Tip"}[kind]
    ic = {"see": "📍", "eat": "🍜", "tip": "💡"}[kind]
    jah = f'<span class="ja">{e(ja)}</span>' if ja else ""
    return f"""<li class="stop {kind}"><time>{e(tm)}</time><div class="stopcard">
<span class="kind">{ic} {lab}</span><h3>{e(title)}</h3>{jah}<p>{e(detail)}</p>{mapbtn(mq, "Open in Maps")}</div></li>"""


def highlights(t, n=3):
    out = []
    for s in t["timeline"]:
        if s[5] == "see":
            out.append(re.sub(r"\s*\(.*?\)", "", s[1]))
    return out[:n]


def trip_page(t, prev, nxt):
    col, short = THEME[t["slug"]]
    hero = IMG[t["hero"]]
    wd, mo, d = daynum(t)
    steps = "".join(leg(t, s) if s[5] == "go" else stop(s) for s in t["timeline"])
    pb = ""
    if t.get("plan_b"):
        b = t["plan_b"]
        rows = "".join(f'<li class="stop see"><time>{e(a)}</time><div class="stopcard"><h3>{e(c)}</h3><p>{e(dd)}</p></div></li>' for a, c, dd in b["steps"])
        pb = f'<details class="planb"><summary>{e(b["title"])}</summary><ol class="tl">{rows}</ol></details>'
    events = "".join(f"<li>{e(x)}</li>" for x in t["events"])
    watch = "".join(f"<li>{e(x)}</li>" for x in t["watch"])
    food = "".join(f"""<article class="food"><h3>{e(n)}</h3><span class="ja">{e(ja)}</span>
<p class="where">{e(w)}</p><p>{e(dsc)}</p><p class="hours">🕒 {e(h)}</p>{mapbtn(mq)}</article>""" for n, ja, w, dsc, h, mq in t["food"])
    sights = "".join(f'<li><div><b>{e(a)}</b><span>{e(b)}</span></div><em>{e(c)}</em></li>' for a, b, c in t["sights"])
    budget = "".join(f'<li><span>{e(a)}</span><b>{e(b)}</b></li>' for a, b in t["budget_lines"])
    gallery = "".join(f'<figure><img src="{IMG[k]["src"]}" alt="{e(IMG[k]["cap"])}" loading="lazy" referrerpolicy="no-referrer"><figcaption><b>{e(IMG[k]["cap"])}</b>{credit(IMG[k])}</figcaption></figure>' for k in t["gallery"])
    nextcard = ""
    if nxt:
        ni = IMG[nxt["hero"]]
        nc, _ = THEME[nxt["slug"]]
        nextcard = f"""<a class="nextcard" href="/{nxt['slug']}.html" style="--c:{nc}"><img src="{ni['src']}" alt="" loading="lazy" referrerpolicy="no-referrer">
<div><span>Next trip · {e(nxt['date'])}</span><b>{e(nxt['name'])} <span class="ja">{e(nxt['ja'])}</span></b></div></a>"""
    prevlink = f'<a class="prevlink" href="/{prev["slug"]}.html">← {e(prev["name"])}</a>' if prev else '<a class="prevlink" href="/">← All trips</a>'
    body = f"""<main class="trip">
<section class="hero"><img src="{hero['src']}" alt="{e(hero['cap'])}" fetchpriority="high" referrerpolicy="no-referrer">
<div class="heroin"><span class="pill">{e(t['date'])}</span>
<h1>{e(t['name'])}</h1><p class="hja">{e(t['ja'])}</p><p class="tag">{e(t['tagline'])}</p></div>
<p class="herocredit">{e(hero['cap'])}. {credit(hero)}</p></section>
<section class="stats">
<div><span>Leave</span><b>{e(t['leave'])}</b></div>
<div><span>Back</span><b>{e(t['home'])}</b></div>
<div><span>Budget</span><b>{e(t['budget'])}</b></div>
<div><span>Backup day</span><b>{e(t['backup'])}</b></div>
</section>
<nav class="jump"><a href="#plan">Plan</a><a href="#events">Events</a><a href="#food">Food</a><a href="#costs">Costs</a><a href="#tips">Tips</a></nav>
<div class="wrap">
<aside class="callout why"><b>Why this date</b><p>{e(t['why'])}</p></aside>
<section id="events"><h2>Festivals &amp; events</h2><ul class="eventlist">{events}</ul></section>
<section id="plan"><h2>Hour by hour</h2><p class="note">Times are typical unless they say exact. Check the next departure on the day.</p>
<div class="legend"><span>🚆 Travel leg</span><span>📍 Sight</span><span>🍜 Food</span></div>
<ol class="tl">{steps}</ol>{pb}</section>
<section class="gallery" aria-label="Photos">{gallery}</section>
<section id="food"><h2>Where to eat</h2><div class="foods">{food}</div></section>
<section id="costs"><h2>Hours &amp; fees</h2><ul class="fees">{sights}</ul>
<h2>Budget</h2><div class="budget"><div class="btotal"><span>Total for the day</span><b>{e(t['budget'])}</b></div><ul>{budget}</ul></div></section>
<section id="tips"><aside class="callout warn"><b>⚠️ Watch out for</b><ul>{watch}</ul></aside>
<aside class="callout cold"><b>🧥 Weather &amp; packing</b><p>{e(t['weather'])}</p></aside></section>
{nextcard}
<p class="pager">{prevlink}<a href="/">All trips</a></p>
</div>
</main>"""
    return page(f"{t['name']} day trip · {t['date']}", body, t["tagline"], t["slug"], col, hero["src"])


def index():
    hero = IMG["takao_fuji"]
    # Break calendar Dec 25 .. Jan 3
    bydate = {daynum(t)[1] + " " + daynum(t)[2]: t for t in TS}
    days = [("Fri", "Dec", "25"), ("Sat", "Dec", "26"), ("Sun", "Dec", "27"), ("Mon", "Dec", "28"), ("Tue", "Dec", "29"),
            ("Wed", "Dec", "30"), ("Thu", "Dec", "31"), ("Fri", "Jan", "1"), ("Sat", "Jan", "2"), ("Sun", "Jan", "3")]
    cal = []
    for wd, mo, d in days:
        t = bydate.get(f"{mo} {d}")
        if t:
            col, short = THEME[t["slug"]]
            cal.append(f'<a class="day trip" href="/{t["slug"]}.html" style="--c:{col}"><small>{wd}</small><b>{d}</b><span>{short}</span></a>')
        elif mo == "Dec" and d == "30":
            cal.append(f'<div class="day rest"><small>{wd}</small><b>{d}</b><span>Rest</span></div>')
        else:
            cal.append(f'<div class="day free"><small>{wd}</small><b>{d}</b><span>Free</span></div>')
    cards = []
    for t in TS:
        i = IMG[t["hero"]]
        col, short = THEME[t["slug"]]
        hl = "".join(f"<li>{e(h)}</li>" for h in highlights(t))
        cards.append(f"""<a class="tcard" href="/{t['slug']}.html" style="--c:{col}">
<div class="tcimg"><img src="{i['src']}" alt="{e(i['cap'])}" loading="lazy" referrerpolicy="no-referrer"><span class="pill">{e(t['date'])}</span><span class="cost">{e(t['budget'].replace('about ', '~'))}</span></div>
<div class="tcbody"><h2>{e(t['name'])} <span class="ja">{e(t['ja'])}</span></h2><p>{e(t['tagline'])}</p>
<ul class="hl">{hl}</ul>
<p class="meta">🚆 Leave {e(t['leave'])} · Backup {e(t['backup'])}</p>
<p class="credit">Photo: {e(i['author'])}, {e(i['lic'])}</p></div></a>""")
    body = f"""<main class="home">
<section class="hero homehero"><img src="{hero['src']}" alt="{e(hero['cap'])}" fetchpriority="high" referrerpolicy="no-referrer">
<div class="heroin"><span class="pill">Dec 25, 2026 to Jan 3, 2027</span><h1>Six winter day trips from Tokyo</h1>
<p class="tag">Solo, on a budget, back home every night. Hour-by-hour plans with trains, fares, food and festivals.</p>
<div class="herostats"><span><b>6</b> trips</span><span><b>~¥45,000</b> total</span><span><b>1</b> rest day</span></div></div>
<p class="herocredit">{e(hero['cap'])}. {credit(hero)}</p></section>
<div class="wrap">
<section><h2>Your break at a glance</h2><div class="cal">{''.join(cal)}</div>
<p class="note">Free days double as backup dates if the weather turns.</p></section>
<section class="cards">{''.join(cards)}</section>
<a class="rollcta" href="/roll.html"><span class="minidie" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></span>
<span><b>Feeling spontaneous?</b><br>Roll the dice for a day trip or overnight idea that fits what's on any date or week of the year.</span></a>
<section><h2>For every trip</h2><div class="essentials">
<div><span>💳</span><p>A Suica or PASMO card covers every train and most buses. Day passes (Hakone, Enoshima-Kamakura, Nikko bus) are bought separately.</p></div>
<div><span>🎍</span><p>From about Dec 30 to Jan 3 many lines run holiday timetables, and some shops close or shorten hours.</p></div>
<div><span>🌤️</span><p>Late December looks mild, with near-normal or above-normal rain. Sunset is about 16:30 to 16:40.</p></div>
<div><span>🎒</span><p>Warm layers, gloves, hat, hand warmers, a small towel, a power bank and shoes with grip (Nikko and Takao can be icy).</p></div>
<div><span>📍</span><p>Every stop has a Map button that opens Google Maps with the Japanese name.</p></div>
</div></section>
</div>
</main>"""
    return page("Six winter day trips from Tokyo", body,
                "Hour-by-hour winter day trips from Tokyo: Hakone, Nikko, Ashikaga, Kamakura and Enoshima, Mt Takao, Kawagoe.",
                "home", "#0f172a", hero["src"])


def credits():
    allp = list(IMG.values()) + [PHOTOS[k] for k in sorted(used_idea_photos()) if k in PHOTOS]
    rows = "".join(f"<li><a href='{i['page']}'>{e(i['cap'])}</a><span>by {e(i['author'])}, <a href='{i['licurl']}'>{e(i['lic'])}</a>. Shown resized, otherwise unchanged.</span></li>" for i in allp)
    body = f'<main class="wrap plain"><h1>Photo credits</h1><p class="note">All photos come from Wikimedia Commons and load from Wikimedia\'s servers.</p><ul class="creditlist">{rows}</ul></main>'
    return page("Photo credits", body, "Photo credits", "credits")


ALLPHOTOS = dict(IMG)
ALLPHOTOS.update(PHOTOS)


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
                "roll", "#e11d48")


ROLL_CSS = r"""
/* Roll page */
.rollhead{background:radial-gradient(120% 140% at 0% 0%,#fb7185 0%,#e11d48 45%,#881337 100%);color:#fff;padding:1.6rem 0 3.6rem}
.rollhead h1{font-size:clamp(2.4rem,10vw,3.6rem);margin:.5rem 0 .2rem;font-weight:800;letter-spacing:-.04em}
.rollhead .pill{background:rgba(255,255,255,.2)}
.panel{position:relative;margin-top:-2.4rem;background:var(--card);border-radius:22px;box-shadow:var(--sh);padding:1rem;display:grid;gap:.85rem}
.ctl{display:grid;gap:.35rem}.ctl small{font-size:.72rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--mute)}
.segs{display:grid;grid-template-columns:1fr 1fr;background:#f1f5f9;border-radius:14px;padding:4px;gap:4px}
.segs button{font:inherit;font-weight:700;font-size:.92rem;border:0;background:transparent;color:var(--mute);padding:.6rem;border-radius:11px;cursor:pointer}
.segs button.on{background:#fff;color:var(--c);box-shadow:0 1px 3px rgba(15,23,42,.15)}
.ctl input[type=date]{font:inherit;font-size:1rem;padding:.65rem .8rem;border:1px solid var(--line);border-radius:14px;background:#fff;color:var(--ink);width:100%;min-height:2.9rem}
.ctx{margin:0;font-size:.88rem;color:var(--mute)}
.rollbtn{font:inherit;display:flex;align-items:center;justify-content:center;gap:.9rem;width:100%;border:0;border-radius:18px;padding:.9rem 1rem;background:var(--c);color:#fff;font-size:1.15rem;font-weight:800;cursor:pointer;box-shadow:0 10px 24px color-mix(in srgb,var(--c) 40%,transparent);-webkit-tap-highlight-color:transparent;transition:transform .12s}
.rollbtn:active{transform:scale(.97)}
.die{display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:3px;width:3.1rem;height:3.1rem;padding:.45rem;background:#fff;border-radius:12px;box-shadow:inset 0 -4px 0 rgba(15,23,42,.12),0 4px 10px rgba(0,0,0,.25)}
.die i{display:block;border-radius:50%}.die i.on{background:#e11d48}
.rollbtn.rolling .die{animation:tumble .9s cubic-bezier(.3,.7,.4,1)}
@keyframes tumble{0%{transform:rotate(0) translateY(0)}20%{transform:rotate(-120deg) translateY(-14px) scale(1.08)}45%{transform:rotate(-260deg) translateY(2px)}70%{transform:rotate(-340deg) translateY(-6px)}100%{transform:rotate(-360deg) translateY(0)}}
@media (prefers-reduced-motion:reduce){.rollbtn.rolling .die{animation:none}.result.show{animation:none}}
.result{margin-top:1.2rem;background:var(--card);border-radius:22px;overflow:hidden;box-shadow:var(--sh);scroll-margin-top:4.5rem}
.result.show{animation:reveal .45s cubic-bezier(.2,.8,.2,1)}
@keyframes reveal{from{opacity:0;transform:translateY(18px) scale(.98)}to{opacity:1;transform:none}}
.rimg{position:relative;aspect-ratio:16/10;background:#e2e8f0}
.rimg img{width:100%;height:100%;object-fit:cover;display:block}
.rimg .pill{position:absolute;left:.75rem;top:.75rem}
.rimg .cost{position:absolute;right:.75rem;bottom:.75rem;top:auto;max-width:62%;text-align:right;background:rgba(15,23,42,.78);color:#fff;font-weight:700;font-size:.82rem;padding:.3rem .65rem;border-radius:999px;backdrop-filter:blur(6px)}
.rbody{padding:1rem 1.1rem 1.1rem}
.rbody h2{margin:0 0 .8rem;font-size:1.5rem}
.why{background:color-mix(in srgb,var(--c) 8%,#fff);border-left:4px solid var(--c);border-radius:12px;padding:.7rem .85rem}
.why b{font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;color:var(--c)}.why p{margin:.2rem 0 0}
.why .when{font-size:.86rem;color:var(--mute);margin-top:.45rem}
.also{color:var(--mute);font-size:.92rem;margin:.75rem 0 0}
.facts{display:grid;gap:.6rem;margin-top:.9rem}
.facts div{background:#f8fafc;border:1px solid var(--line);border-radius:14px;padding:.6rem .8rem}
.facts small{font-size:.72rem;font-weight:700;color:var(--mute)}.facts p{margin:.15rem 0 0;font-size:.94rem}
.over{margin-top:.9rem;border:1px dashed color-mix(in srgb,var(--c) 45%,#fff);border-radius:16px;padding:.8rem .9rem}
.over h3{margin:0 0 .5rem}.orow{display:grid;grid-template-columns:3.4rem 1fr;gap:.5rem;padding:.35rem 0;border-top:1px solid var(--line)}
.orow b{font-size:.82rem;color:var(--c)}.orow p{margin:0;font-size:.92rem}
.acts{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}
.acts .btn{text-decoration:none;font-weight:700;font-size:.85rem;padding:.5rem .85rem;border-radius:999px;background:color-mix(in srgb,var(--c) 10%,#fff);color:var(--c)}
.result .credit{font-size:.7rem;color:var(--mute);margin:.9rem 0 0}.result .credit a{color:var(--mute)}
.others{margin-top:1.2rem}.others h3{margin:0 0 .6rem}
.chips{display:flex;flex-wrap:wrap;gap:.45rem}
.chip{font:inherit;font-size:.85rem;font-weight:600;border:1px solid var(--line);background:#fff;border-radius:999px;padding:.45rem .8rem;cursor:pointer;color:var(--ink)}
.rollnote{margin:1.4rem 0 0}
.rollcta{display:flex;align-items:center;gap:1rem;margin:1.4rem 0 0;padding:1rem 1.1rem;border-radius:22px;text-decoration:none;color:#fff;background:linear-gradient(135deg,#f43f5e,#9f1239);box-shadow:var(--sh)}
.rollcta b{font-size:1.1rem}
.minidie{flex:none;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);width:3rem;height:3rem;padding:.45rem;background:#fff;border-radius:12px;transform:rotate(-10deg)}
.minidie i{width:.5rem;height:.5rem;border-radius:50%;background:#e11d48}
.minidie i:nth-child(1){grid-area:1/1}.minidie i:nth-child(2){grid-area:1/3}.minidie i:nth-child(3){grid-area:2/2}.minidie i:nth-child(4){grid-area:3/1}.minidie i:nth-child(5){grid-area:3/3}
@media (min-width:720px){.panel{grid-template-columns:1fr 1fr 1fr;align-items:end}.ctx,.rollbtn{grid-column:1/-1}
.result{display:grid;grid-template-columns:1fr 1fr}.rimg{aspect-ratio:auto;min-height:100%}.facts{grid-template-columns:1fr 1fr}.facts div:last-child{grid-column:1/-1}}
"""


CSS = r"""
:root{--bg:#f5f5f4;--card:#fff;--ink:#0f172a;--mute:#64748b;--line:#e7e5e4;--r:18px;
--sh:0 1px 2px rgba(15,23,42,.06),0 8px 24px rgba(15,23,42,.08)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:4.5rem}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI","Hiragino Sans","Noto Sans JP",Roboto,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%}
h1,h2,h3{letter-spacing:-.02em;line-height:1.15}
h2{font-size:1.35rem;margin:2.2rem 0 .9rem}
h3{font-size:1.02rem;margin:0}
.ja{display:block;color:var(--mute);font-size:.82rem;font-weight:500;letter-spacing:0}
.note{color:var(--mute);font-size:.88rem;margin:-.4rem 0 1rem}

/* Sticky bar with day chips */
.bar{position:sticky;top:0;z-index:20;display:flex;align-items:center;gap:.5rem;padding:.5rem .6rem;padding-top:max(.5rem,env(safe-area-inset-top));
background:rgba(255,255,255,.86);backdrop-filter:saturate(1.6) blur(14px);-webkit-backdrop-filter:saturate(1.6) blur(14px);border-bottom:1px solid rgba(0,0,0,.06)}
.brand{flex:none;display:grid;place-items:center;width:2.3rem;height:2.3rem;border-radius:12px;background:var(--ink);color:#fff;text-decoration:none;font-weight:800;font-size:1.05rem}
.brand span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.daynav{display:flex;gap:.4rem;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;padding:.1rem 0}
.daynav::-webkit-scrollbar{display:none}
.daynav a{flex:none;display:flex;flex-direction:column;line-height:1.1;padding:.35rem .7rem;border-radius:12px;text-decoration:none;background:#f1f5f9;border:1px solid transparent}
.daynav a b{font-size:.78rem;color:var(--c)}.daynav a span{font-size:.72rem;color:var(--mute)}
.daynav a.on{background:var(--c);}.daynav a.on b,.daynav a.on span{color:#fff}

/* Hero */
.hero{position:relative;min-height:min(78vh,620px);display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:#111}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 25%,rgba(0,0,0,.35) 55%,rgba(0,0,0,.82))}
.heroin{position:relative;z-index:1;width:100%;max-width:960px;margin:0 auto;padding:1.25rem 1.25rem 4.2rem}
.hero h1{font-size:clamp(2.6rem,11vw,4.4rem);margin:.6rem 0 0;font-weight:800;letter-spacing:-.04em}
.homehero h1{font-size:clamp(2.1rem,9vw,3.6rem)}
.hja{margin:.1rem 0 .5rem;font-size:1.15rem;opacity:.9}
.tag{margin:.3rem 0 0;font-size:1.05rem;max-width:34rem;opacity:.95}
.pill{display:inline-block;background:var(--c);color:#fff;font-weight:700;font-size:.78rem;letter-spacing:.02em;padding:.32rem .7rem;border-radius:999px}
.herocredit{position:absolute;z-index:1;right:.6rem;top:.45rem;left:.6rem;margin:0;text-align:right;font-size:.62rem;opacity:.8;text-shadow:0 1px 3px rgba(0,0,0,.7)}
.herocredit a{color:#fff}
.herostats{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}
.herostats span{background:rgba(255,255,255,.16);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.25);padding:.45rem .8rem;border-radius:12px;font-size:.85rem}
.herostats b{font-size:1rem}

/* Stats overlapping hero */
.stats{position:relative;z-index:2;display:grid;grid-template-columns:1fr 1fr;gap:.6rem;max-width:960px;margin:-2.6rem auto 0;padding:0 1rem}
.stats div{background:var(--card);border-radius:16px;padding:.75rem .9rem;box-shadow:var(--sh)}
.stats span{display:block;font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--c)}
.stats b{font-size:.95rem;line-height:1.3;display:block;margin-top:.15rem}
.jump{display:flex;gap:.4rem;overflow-x:auto;max-width:960px;margin:1rem auto 0;padding:0 1rem;scrollbar-width:none}
.jump::-webkit-scrollbar{display:none}
.jump a{flex:none;text-decoration:none;font-weight:600;font-size:.88rem;padding:.45rem .9rem;border-radius:999px;background:var(--card);border:1px solid var(--line)}
.wrap{max-width:960px;margin:0 auto;padding:0 1rem 1rem}
.plain{padding-top:1.5rem}

/* Callouts */
.callout{border-radius:var(--r);padding:1rem 1.1rem;margin:1.2rem 0}
.callout b{display:block;margin-bottom:.3rem}
.callout p{margin:0}.callout ul{margin:.2rem 0 0;padding-left:1.1rem}.callout li{margin:.35rem 0}
.why{background:color-mix(in srgb,var(--c) 10%,#fff);border:1px solid color-mix(in srgb,var(--c) 25%,#fff)}
.why b{color:var(--c)}
.warn{background:#fffbeb;border:1px solid #fde68a}.warn b{color:#92400e}
.cold{background:#eff6ff;border:1px solid #bfdbfe}.cold b{color:#1e40af}
.eventlist{list-style:none;margin:0;padding:0;display:grid;gap:.6rem}
.eventlist li{position:relative;background:var(--card);border-radius:14px;padding:.85rem 1rem .85rem 3rem;box-shadow:var(--sh);font-size:.95rem}
.eventlist li::before{content:"🎆";position:absolute;left:.9rem;top:.8rem;font-size:1.2rem}

/* Timeline */
.legend{display:flex;gap:.8rem;flex-wrap:wrap;font-size:.8rem;color:var(--mute);margin:-.4rem 0 1rem}
.tl{list-style:none;margin:0;padding:0;position:relative}
.tl::before{content:"";position:absolute;left:3.05rem;top:.6rem;bottom:.6rem;width:2px;background:repeating-linear-gradient(var(--line) 0 6px,transparent 6px 10px)}
.tl li{display:grid;grid-template-columns:2.6rem 1fr;gap:.9rem;position:relative;margin-bottom:.75rem}
.tl time{font-weight:800;font-size:.85rem;font-variant-numeric:tabular-nums;padding-top:.85rem;text-align:right}
.tl li::after{content:"";position:absolute;left:2.82rem;top:1.05rem;width:.6rem;height:.6rem;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px var(--bg)}
.stop time{color:var(--c)}
.stopcard{background:var(--card);border-radius:var(--r);padding:.9rem 1rem 1rem;box-shadow:var(--sh);margin-left:.6rem}
.stopcard p{margin:.45rem 0 0;font-size:.93rem;color:#334155}
.kind{display:inline-block;font-size:.7rem;font-weight:800;text-transform:uppercase;letter-spacing:.08em;color:var(--c);margin-bottom:.25rem}
.stop.eat .stopcard{background:#fff7ed}
.leg::after{background:#fff!important;border:2px solid #94a3b8;width:.55rem!important;height:.55rem!important}
.leg time{color:#475569}
.legbox{display:flex;gap:.7rem;margin-left:.6rem;padding:.7rem .85rem;border-radius:var(--r);background:#f1f5f9;border:1px dashed #cbd5e1}
.mode{flex:none;width:2.3rem;height:2.3rem;border-radius:12px;display:grid;place-items:center;font-size:1.2rem;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.legmain{min-width:0}
.legmain h3{font-size:.95rem}
.legmain p{margin:.4rem 0 0;font-size:.86rem;color:#475569}
.chips{display:flex;flex-wrap:wrap;gap:.35rem;margin-top:.4rem}
.chip{font-size:.76rem;font-weight:700;background:#fff;border:1px solid #e2e8f0;border-radius:999px;padding:.15rem .55rem;white-space:nowrap}
.mapbtn{display:inline-flex;align-items:center;gap:.25rem;margin-top:.6rem;font-size:.8rem;font-weight:700;text-decoration:none;color:var(--c);background:color-mix(in srgb,var(--c) 9%,#fff);padding:.35rem .7rem;border-radius:999px}
.mapbtn svg{width:.9rem;height:.9rem;fill:currentColor}
.planb{margin-top:1.2rem;background:var(--card);border-radius:var(--r);box-shadow:var(--sh);padding:.9rem 1rem}
.planb summary{font-weight:800;cursor:pointer}
.planb .tl{margin-top:1rem}.planb .stopcard{box-shadow:none;background:#f8fafc}

/* Gallery */
.gallery{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;margin:2rem -1rem 0;padding:0 1rem .4rem;scrollbar-width:none}
.gallery::-webkit-scrollbar{display:none}
.gallery figure{flex:0 0 86%;max-width:520px;scroll-snap-align:start;margin:0;background:var(--card);border-radius:var(--r);overflow:hidden;box-shadow:var(--sh)}
.gallery img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;background:#e2e8f0}
.gallery figcaption{font-size:.72rem;color:var(--mute);padding:.55rem .8rem}
.gallery figcaption b{display:block;color:var(--ink);font-size:.85rem}

/* Food */
.foods{display:flex;gap:.8rem;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -1rem;padding:0 1rem .6rem;scrollbar-width:none}
.foods::-webkit-scrollbar{display:none}
.food{flex:0 0 78%;max-width:320px;scroll-snap-align:start;background:var(--card);border-radius:var(--r);padding:1rem;box-shadow:var(--sh);border-top:4px solid var(--c);display:flex;flex-direction:column}
.food p{margin:.4rem 0 0;font-size:.9rem}
.food .where{color:var(--mute);font-size:.8rem;margin-top:.5rem}
.food .hours{font-size:.8rem;font-weight:600;margin-top:auto;padding-top:.6rem}
.food .mapbtn{align-self:flex-start}

/* Fees and budget */
.fees{list-style:none;margin:0;padding:0;background:var(--card);border-radius:var(--r);box-shadow:var(--sh);overflow:hidden}
.fees li{display:flex;justify-content:space-between;gap:.8rem;padding:.8rem 1rem;border-bottom:1px solid var(--line)}
.fees li:last-child{border:0}
.fees b{display:block;font-size:.93rem}.fees span{display:block;font-size:.82rem;color:var(--mute)}
.fees em{font-style:normal;font-weight:700;font-size:.82rem;text-align:right;max-width:45%}
.budget{background:var(--card);border-radius:var(--r);box-shadow:var(--sh);overflow:hidden}
.btotal{display:flex;justify-content:space-between;align-items:center;padding:1rem;background:var(--c);color:#fff}
.btotal span{font-size:.85rem;opacity:.9}.btotal b{font-size:1.25rem}
.budget ul{list-style:none;margin:0;padding:.2rem 0}
.budget li{display:flex;justify-content:space-between;gap:1rem;padding:.65rem 1rem;font-size:.88rem;border-bottom:1px solid var(--line)}
.budget li:last-child{border:0}.budget li b{white-space:nowrap}

/* Next trip */
.nextcard{position:relative;display:block;margin-top:2rem;border-radius:var(--r);overflow:hidden;height:9rem;color:#fff;text-decoration:none;box-shadow:var(--sh)}
.nextcard img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.nextcard::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.75),rgba(0,0,0,.1))}
.nextcard div{position:absolute;z-index:1;left:1.1rem;bottom:1rem}
.nextcard span{font-size:.78rem;opacity:.9}.nextcard b{display:block;font-size:1.6rem;letter-spacing:-.02em}
.nextcard .ja{display:inline;color:#fff;opacity:.85;font-size:.9rem;margin-left:.3rem}
.pager{display:flex;justify-content:space-between;margin:1.2rem 0 0;font-weight:700;font-size:.9rem}
.pager a{text-decoration:none;color:var(--mute)}

/* Home */
.cal{display:grid;grid-template-columns:repeat(5,1fr);gap:.45rem}
.day{border-radius:14px;padding:.5rem .3rem;text-align:center;text-decoration:none;line-height:1.15;background:var(--card);border:1px solid var(--line)}
.day small{display:block;font-size:.66rem;color:var(--mute);text-transform:uppercase;letter-spacing:.05em}
.day b{display:block;font-size:1.3rem;margin:.1rem 0}
.day span{display:block;font-size:.66rem;font-weight:700;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.day.trip{background:var(--c);border-color:var(--c);color:#fff}.day.trip small{color:rgba(255,255,255,.8)}
.day.free span{color:var(--mute);font-weight:500}.day.rest{background:#f1f5f9}.day.rest span{color:var(--mute)}
.cards{display:grid;gap:1.1rem;margin-top:2rem}
.tcard{display:block;background:var(--card);border-radius:22px;overflow:hidden;box-shadow:var(--sh);text-decoration:none}
.tcimg{position:relative}
.tcimg img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;background:#e2e8f0}
.tcimg .pill{position:absolute;left:.8rem;top:.8rem}
.cost{position:absolute;right:.8rem;top:.8rem;background:rgba(255,255,255,.92);color:var(--ink);font-weight:800;font-size:.8rem;padding:.32rem .65rem;border-radius:999px}
.tcbody{padding:1rem 1.1rem 1.1rem}
.tcbody h2{margin:0;font-size:1.5rem}
.tcbody h2 .ja{display:inline;margin-left:.35rem;font-size:.95rem}
.tcbody>p{margin:.4rem 0 0;color:#334155;font-size:.93rem}
.hl{list-style:none;display:flex;flex-wrap:wrap;gap:.35rem;margin:.75rem 0 0;padding:0}
.hl li{font-size:.75rem;font-weight:700;color:var(--c);background:color-mix(in srgb,var(--c) 10%,#fff);padding:.25rem .6rem;border-radius:999px}
.tcbody .meta{font-size:.82rem;color:var(--mute);margin-top:.8rem}
.tcbody .credit{font-size:.66rem;color:#94a3b8;margin:.3rem 0 0}
.essentials{display:grid;gap:.6rem}
.essentials div{display:flex;gap:.8rem;align-items:flex-start;background:var(--card);border-radius:16px;padding:.85rem 1rem;box-shadow:var(--sh)}
.essentials span{font-size:1.4rem;line-height:1}.essentials p{margin:0;font-size:.92rem}
.creditlist{list-style:none;padding:0;display:grid;gap:.6rem}
.creditlist li{background:var(--card);border-radius:14px;padding:.8rem 1rem;box-shadow:var(--sh)}
.creditlist li>a{font-weight:700;text-decoration:none}.creditlist span{display:block;font-size:.85rem;color:var(--mute)}

.foot{max-width:960px;margin:2rem auto 0;padding:1.2rem 1rem 3rem;color:var(--mute);font-size:.78rem;border-top:1px solid var(--line)}

@media (min-width:720px){
.stats{grid-template-columns:repeat(4,1fr)}
.cards{grid-template-columns:1fr 1fr}
.cal{grid-template-columns:repeat(10,1fr)}
.essentials{grid-template-columns:1fr 1fr}
.foods{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));overflow:visible;margin:0;padding:0}
.food{max-width:none}
.gallery figure{flex-basis:48%}
.tl li{grid-template-columns:3.2rem 1fr}.tl::before{left:3.65rem}.tl li::after{left:3.42rem}
}
"""

os.makedirs(OUT, exist_ok=True)
for k, t in enumerate(TS):
    with open(os.path.join(OUT, t["slug"] + ".html"), "w") as f:
        f.write(trip_page(t, TS[k - 1] if k else None, TS[k + 1] if k + 1 < len(TS) else None))
open(os.path.join(OUT, "index.html"), "w").write(index())
open(os.path.join(OUT, "credits.html"), "w").write(credits())
open(os.path.join(OUT, "roll.html"), "w").write(roll_page())
open(os.path.join(OUT, "style.css"), "w").write(CSS.strip() + "\n" + ROLL_CSS.strip() + "\n")
open(os.path.join(OUT, "README.md"), "w").write(
    "# Winter day trips from Tokyo\n\nStatic site: six hour-by-hour winter day trips (Dec 25, 2026 to Jan 3, 2027). "
    "Plain HTML and CSS, no build step on Vercel.\n\nTo regenerate: `python3 build/gen.py .`\n\n"
    "Photos are hotlinked from Wikimedia Commons; credits are on credits.html.\n")
print("ok", sorted(os.listdir(OUT)))
