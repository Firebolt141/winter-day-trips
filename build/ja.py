"""Make manazuru-ja.html from manazuru.html and add a JA / EN switch to both."""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from ja_manazuru import T

SW_CSS = ('<style>.langsw{display:inline-flex;float:right;margin:.1rem 0 .4rem .6rem;border:1px solid var(--line);border-radius:999px;overflow:hidden;font-size:.82rem}'
          '.langsw a{padding:.3rem .8rem;color:var(--ink);text-decoration:none;line-height:1.2}.langsw a.on{background:var(--ink);color:var(--bg)}'
          'html[lang=ja] span.ja{display:none}html[lang=ja] body{line-break:strict}</style>')

def switch(ja):
    return ('<div class="langsw" role="group" aria-label="Language / 言語">'
            f'<a href="/manazuru.html?lang=en" lang="en"{" class=\"on\" aria-current=\"true\"" if not ja else ""}>EN</a>'
            f'<a href="/manazuru-ja.html" lang="ja"{" class=\"on\" aria-current=\"true\"" if ja else ""}>日本語</a></div>')

EN_JS = ("<script>(function(){try{var q=new URLSearchParams(location.search).get('lang');"
         "if(q==='en'){localStorage.setItem('tripLang','en');return}"
         "if(q==='ja'||localStorage.getItem('tripLang')==='ja'){location.replace('/manazuru-ja.html'+location.hash)}}catch(e){}})();</script>")
JA_JS = "<script>try{localStorage.setItem('tripLang','ja')}catch(e){}</script>"

def translate_text(m, missing):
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
    p = os.path.join(out, "manazuru.html")
    en = open(p, encoding="utf-8").read()
    missing = []
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", en, flags=re.S)
    ja_parts = []
    for part in parts:
        if part.startswith("<script") or part.startswith("<style"):
            for k in ("Manazuru station", "Unisei (lunch)", "Ohayashi forest", "Cape Manazuru", "Mitsuishi rocks"):
                part = part.replace(f'"{k}"', f'"{T[k]}"')
            ja_parts.append(part)
            continue
        part = re.sub(r">([^<]+)<", lambda m: translate_text(m, missing), part)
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
    alt = ('<link rel="alternate" hreflang="en" href="/manazuru.html">'
           '<link rel="alternate" hreflang="ja" href="/manazuru-ja.html">')
    en = en.replace("</head>", alt + SW_CSS + EN_JS + "</head>", 1)
    ja = ja.replace("</head>", alt + SW_CSS + JA_JS + "</head>", 1)
    en = en.replace('<header class="intro">', '<header class="intro">' + switch(False), 1)
    ja = ja.replace('<header class="intro">', '<header class="intro">' + switch(True), 1)
    open(p, "w", encoding="utf-8").write(en)
    open(os.path.join(out, "manazuru-ja.html"), "w", encoding="utf-8").write(ja)
    if missing:
        print("JA missing:", *sorted(set(missing)), sep="\n  ")
    return missing

if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else ".")
