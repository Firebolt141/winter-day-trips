"""Make the -ja.html copy of each page in PAGES and add a JA / EN switch to both."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import ja_manazuru, ja_nagoya

# slug: the page's Japanese text, keyed by its English text
PAGES = {"manazuru": ja_manazuru.T, "nagoya": ja_nagoya.T}

# labels inside page scripts (map pins)
MAPKEYS = {"manazuru": ("Manazuru station", "Unisei (lunch)", "Ohayashi forest", "Cape Manazuru", "Mitsuishi rocks"),
           "nagoya": ("Sato no Yu + lights", "Urban Quar", "Crown Hotel", "Yuami no Shima", "Owari Onsen", "Nagoya Station", "Atsuta Shrine")}

SW_CSS = ('<style>.langsw{display:inline-flex;float:right;margin:.1rem 0 .4rem .6rem;border:1px solid var(--line);border-radius:999px;overflow:hidden;font-size:.82rem}'
          '.langsw a{padding:.3rem .8rem;color:var(--ink);text-decoration:none;line-height:1.2}.langsw a.on{background:var(--ink);color:var(--bg)}'
          'html[lang=ja] span.ja{display:none}html[lang=ja] body{line-break:strict}</style>')

def switch(slug, ja):
    return ('<div class="langsw" role="group" aria-label="Language / 言語">'
            f'<a href="/{slug}.html?lang=en" lang="en"{" class=\"on\" aria-current=\"true\"" if not ja else ""}>EN</a>'
            f'<a href="/{slug}-ja.html" lang="ja"{" class=\"on\" aria-current=\"true\"" if ja else ""}>日本語</a></div>')

def en_js(slug):
    return ("<script>(function(){try{var q=new URLSearchParams(location.search).get('lang');"
         "if(q==='en'){localStorage.setItem('tripLang','en');return}"
         "if(q==='ja'||localStorage.getItem('tripLang')==='ja'){location.replace('/" + slug + "-ja.html'+location.hash)}}catch(e){}})();</script>")
JA_JS = "<script>try{localStorage.setItem('tripLang','ja')}catch(e){}</script>"

def translate_text(m, missing, T):
    raw = m.group(1)
    t = html.unescape(raw).strip()
    if not t:
        return m.group(0)
    if t in T:
        lead = raw[:len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return ">" + lead + html.escape(T[t], quote=False) + trail + "<"
    if re.search(r"[A-Za-z]{3,}", t) and not re.fullmatch(r"(CC[\w .-]*|\d[\d.]* km|HORSE BASE.*)", t):
        missing.append(t)
    return m.group(0)

def run(out):
    return [x for slug, T in PAGES.items() for x in run_page(out, slug, T)]

def run_page(out, slug, T):
    p = os.path.join(out, slug + ".html")
    en = open(p, encoding="utf-8").read()
    missing = []
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", en, flags=re.S)
    ja_parts = []
    for part in parts:
        if part.startswith("<script") or part.startswith("<style"):
            for k in MAPKEYS.get(slug, ()):
                part = part.replace(f'"{k}"', f'"{T[k]}"')
            ja_parts.append(part)
            continue
        part = re.sub(r">([^<]+)<", lambda m: translate_text(m, missing, T), part)
        def attr(m):
            v = html.unescape(m.group(2)).strip()
            if v in T:
                return f'{m.group(1)}="{html.escape(T[v])}"'
            if re.search(r"[A-Za-z]{3,}", v) and m.group(1) != "content":
                missing.append("@" + v)
            return m.group(0)
        part = re.sub(r'\b(alt|aria-label|title|content)="([^"]*)"', attr, part)
        ja_parts.append(part)
    ja = "".join(ja_parts)
    ja = ja.replace('<html lang="en">', '<html lang="ja">', 1)
    # the title tag text goes through the same text pass; add hreflang alternates
    alt = ('<link rel="alternate" hreflang="en" href="/' + slug + '.html">'
           '<link rel="alternate" hreflang="ja" href="/' + slug + '-ja.html">')
    en = en.replace("</head>", alt + SW_CSS + en_js(slug) + "</head>", 1)
    ja = ja.replace("</head>", alt + SW_CSS + JA_JS + "</head>", 1)
    en = en.replace('<header class="intro">', '<header class="intro">' + switch(slug, False), 1)
    ja = ja.replace('<header class="intro">', '<header class="intro">' + switch(slug, True), 1)
    open(p, "w", encoding="utf-8").write(en)
    open(os.path.join(out, slug + "-ja.html"), "w", encoding="utf-8").write(ja)
    if missing:
        print(f"JA missing on {slug}:", *sorted(set(missing)), sep="\n  ")
    return missing

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
