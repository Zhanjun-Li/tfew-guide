"""Builds the translated sites (/zh/ Simplified Chinese, /fr/ French) from the finished English pages. Called at the end of build.py.

In-game text (bot names, skills, Supercharge, Talents, Links, Support Units, effect explanations) comes from
<lang>/game.json, which holds the game's OWN text in that language (never a translation of the English site).
French note: the game's French text for Blaster still has old numbers, so they were corrected to the live ones.
Interface words and ChronoMirage's notes are in <lang>/ui.py, effect names in <lang>/glossary.py, About and Privacy in <lang>/*.md,
articles in <lang>/articles/<slug>.md (title, h1 and description in ui.py ART).
Anything without a translation stays English and is listed as "missing" in the build output: add it there, don't guess game text.
"""
import html
import importlib.util
import json
import os
import re
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ['zh', 'fr']
NAMES = {'en': ('EN', 'English', 'en'), 'zh': ('中文', '简体中文', 'zh-CN'), 'fr': ('FR', 'Français', 'fr')}
PAGES = ['', 'tier-maker', 'support-units', 'glossary', 'daily', 'about', 'privacy', 'articles']  # plus every bots/<id> and article
LOCAL = r'(?:support-units|tier-maker|bots|daily|glossary|about|privacy|articles)/'
CJK = 'Montserrat,PingFang SC,Hiragino Sans GB,Microsoft YaHei,Noto Sans SC,'
CSS = {'zh': ('<style>/*lang*/html{font-synthesis-style:none}.sub,.lead,p{text-wrap:pretty}.nl a{letter-spacing:.02em}'
              '.bh h1 small,.dh h2 small{font:700 .42em Montserrat,sans-serif;color:var(--soft);letter-spacing:0;margin-left:8px}.tile.used::after{content:"已上阵"}</style>\n'),
       'fr': '<style>/*lang*/.sub,.lead,p{text-wrap:pretty}@media(min-width:601px){.site .nl a{font-size:13px}}.tile.used::after{content:"En équipe"}</style>\n'}


def _load(lang, name):
    spec = importlib.util.spec_from_file_location(f'{lang}_{name}', os.path.join(HERE, lang, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LANG = U = ZG = G = M = None


def use(lang):
    global LANG, U, ZG, G, M
    LANG, U, ZG = lang, _load(lang, 'ui'), _load(lang, 'glossary')
    G, M = json.load(open(os.path.join(HERE, lang, 'game.json'))), U.MSG


esc = lambda s: html.escape(str(s), quote=True)
missing = {}


def miss(page, what):
    missing.setdefault(what, page)


def nm(n):
    return G['names'].get(n, n)


def star(u):
    m = re.match(r'(\d)\s+(red|yellow|purple)\s+stars?$', u or '')
    return M['star'].format(n=m.group(1), c=U.STAR[m.group(2)], s='s' if m.group(1) != '1' else '') if m else u


def effect(k, old):
    """[name, category, description] of an effect keyword."""
    if k not in ZG.K:
        miss('glossary', 'effect ' + k)
        return old
    name, gid, own = ZG.K[k]
    game = G['K'].get(str(gid), '') if gid else ''
    game = game + M['dot'] if game and game[-1] not in '。.' else game
    return [name, old[1], (game + ('' if LANG == 'zh' else ' ') + own).strip()]


def skill_name(bot, sk):
    for k, v in G['S'].items():
        if k.startswith(f'{bot}|{sk}|'):
            return v[0]
    return None


def sc_text(bot, i, en):
    v = G['SC'].get(bot)
    if not v or i >= len(v):
        miss(bot, f'supercharge {bot} {i}')
        return en
    m = re.search(r'\(Skill: (.*?) takes effect at (Lv\.[^)]*)\)', en)  # the site's note on which skill level it needs
    if m:
        return v[i] + M['sclv'].format(skill_name(bot, m.group(1)) or m.group(1), m.group(2).replace(', ', M['and']).replace('Lv.', 'Lv.' if LANG == 'zh' else 'niv.'))
    return v[i]


def pc(v):  # French puts a space before %
    return v if LANG == 'zh' else re.sub(r'(?<=\d)%', '\u00a0%', v)


def stats(s):
    out = []
    for x in (s or '').split(';'):
        m = re.match(r'\s*(.*?)\s+([\d.]+%?)', x)
        if m:
            out.append(f'{G["stat"].get(m.group(1), m.group(1))} {pc(m.group(2))}')
    return '; '.join(out)


def data(D, slug):
    """The Bot Database JSON in Chinese (bot names stay the keys, D.ID gives id and English name)."""
    Z = {k: v for k, v in D.items()}
    Z['ID'] = {nm(b[0]): {'id': slug(b[0]), 'en': b[0]} for b in D['B']}
    Z['B'] = []
    for b in D['B']:
        r = [nm(b[0]), b[1], U.TRAIT[b[2]], U.CLS[b[3]], U.RAR[b[4]], U.FAC[b[5]], b[6], U.NOTES.get(b[7], b[7])] + b[8:]
        if b[7] and b[7] not in U.NOTES:
            miss(b[0], b[7])
        Z['B'].append(r)
    Z['S'], names = [], {}
    for r in D['S']:
        g = G['S'].get(f'{r[0]}|{r[2]}|{r[4]}')
        if r[1] == 'Mechanic':
            if r[6] not in U.NOTES:
                miss(r[0], r[6])
            Z['S'].append([nm(r[0]), r[1], U.NOTE_NAMES.get(r[2], skill_name(r[0], r[2]) or r[2]), U.TAG.get(r[3], r[3]), r[4], r[5], U.NOTES.get(r[6], r[6])])
            continue
        if not g:
            miss(r[0], f'skill {r[2]} Lv.{r[4]}')
            g = [skill_name(r[0], r[2]) or r[2], r[6]]
        names[f'{r[0]}|{r[2]}'] = f'{nm(r[0])}|{g[0]}'
        Z['S'].append([nm(r[0]), U.TYPE.get(r[1], r[1]), g[0], U.TAG.get(r[3], r[3]), r[4], r[5], g[1]])
    Z['SC'] = {nm(n): {'hp': s['hp'], 'atk': s['atk'], 'def': s['def'], 'stat': G['stat'].get(s['stat'], s['stat']), 'val': s['val'],
                       'e': [sc_text(n, i, e) for i, e in enumerate(s['e'])]} for n, s in D['SC'].items()}
    Z['T'] = {}
    for n, t in D['T'].items():
        g = G['T'].get(n)
        if not g:
            miss(n, 'talent ' + n)
        Z['T'][nm(n)] = dict(t, st=stats(t.get('st')), **({'sk': g[0], 's3': g[1], 's9': g[2]} if g else {}))
    Z['L'], Z['CC'], Z['TB'] = [], [], []  # hidden reference block
    Z['KC'] = [[c, ZG.CATS[c][0] if c in ZG.CATS else n] for c, n in D.get('KC', [])]
    Z['K'] = {k: effect(k, v) for k, v in D['K'].items()}
    Z['E'] = {names.get(k, k): v for k, v in D['E'].items()}
    Z['EC'] = {nm(k): v for k, v in D['EC'].items()}
    links = G['LK']
    Z['LK'] = []
    for l in D['LK']:
        t = links.get('|'.join([l[0]] + sorted(l[1])))
        if not t:
            miss(l[0], f'link {l[0]} + {l[1]}')
        Z['LK'].append([nm(l[0]), [nm(x) for x in l[1]], t or l[2], l[3]])
    return Z


def jdump(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def patterns(names):
    """Texts with a name or number in them. Used after the exact tables."""
    N = '(' + '|'.join(sorted(map(re.escape, names), key=len, reverse=True)) + ')'
    z = lambda m, i=1: nm(m.group(i))
    pl = lambda k, n: M[k].format(n, s='s' if n not in ('0', '1') else '')
    lvl = 'Lv.' if LANG == 'zh' else 'Niv.'
    st = lambda x: G['stat'].get(x, x)
    many = lambda m: M['and2'].join(M['and'].join(nm(x) for x in p.split(', ')) for p in m.group(0).split(' and '))
    return [
        (r'Tier (SS|[SABCD])', lambda m: M['level'].format(m.group(1))),
        (r'(\d+) bots?', lambda m: pl('bots', m.group(1))), (r'(\d+) Links?', lambda m: pl('links', m.group(1))),
        (r'Lv\.(\s?)(\d+\+?)', lambda m: lvl + m.group(1) + m.group(2)), (r'Unlocks at (\d \w+ stars?)', lambda m: M['unlock'].format(star(m.group(1)))),
        (f'Watch the spotlight video for {N}', lambda m: M['watch'].format(z(m))),
        (f'Links {N} starts \\((\\d+)\\)', lambda m: M['starts'].format(z(m), m.group(2))), (f'Links {N} is a member of \\((\\d+)\\)', lambda m: M['member'].format(z(m), m.group(2))),
        (r'More (\w+) tier bots', lambda m: M['more'].format(m.group(1))), (f'{N} in the Bot Database', lambda m: M['indb'].format(z(m))),
        (f'{N} portrait', z), (N, z), (f'\\+ {N}', lambda m: '+ ' + z(m)), (f'{N} \\+', lambda m: z(m) + ' +'), (f'{N} \\+ {N}', lambda m: z(m) + ' + ' + z(m, 2)),
        (f'{N}(?:, {N})* and {N}', many),
        (r'At Charge Lv\.40: Health \+(\S+), Attack \+(\S+), Defense \+(\S+), (.+?) \+(\S+)\. See what each level costs in',
         lambda m: M['charge'].format(pc(m.group(1)), pc(m.group(2)), pc(m.group(3)), st(m.group(4)), pc(m.group(5)))),
        (r'Calibration bonuses at 9/9: (.*)\.', lambda m: M['cal'].format(stats(m.group(1)).replace('; ', '；' if LANG == 'zh' else ' ; '))),
        (r'(\d+) status effects and keywords from bot skills in Transformers: Eternal War, what they do, and which bots have them\. Tap a portrait to open that bot in the', lambda m: M['gloss'].format(m.group(1))),
        (r'(\S+), max (\S+)', lambda m: M['max'].format(pc(m.group(1)), pc(m.group(2)))),
        (r'(' + '|'.join(map(re.escape, G['stat'])) + r') (\d+(?:\.\d+)?%?)', lambda m: f'{st(m.group(1))} {pc(m.group(2))}'),
        (r'· (' + '|'.join(U.CLS) + ') · (' + '|'.join(U.TRAIT) + ') ·', lambda m: f'· {U.CLS[m.group(1)]} · {U.TRAIT[m.group(2)]} ·'),
        (r'(' + '|'.join(U.RAR) + ') · (' + '|'.join(U.CLS) + ') · (' + '|'.join(U.TRAIT) + ') ·', lambda m: f'{U.RAR[m.group(1)]} · {U.CLS[m.group(2)]} · {U.TRAIT[m.group(3)]} ·'),
        (r'Articles / | / Articles', lambda m: m.group(0)),
        (r'/ (.+?) / (.+)', lambda m: f'/ {U.TEXT.get(m.group(1), m.group(1))} / {U.TEXT.get(m.group(2), m.group(2))}'),
    ]


OKTEXT = re.compile(r'^[\W\d_]*$|^(ChronoMirage|YouTube|tfew\.guide|Cloudflare|Google AdSense|www\.aboutads\.info|SS|S|A|B|C|D|3/9|9/9|Esc|TheRealBehemothPlays|中文|EN|FR|Autobot|Decepticon|Transformers:|Eternal War)$')
TOK = re.compile(r'(<title>.*?</title>|<!--body-->.*?<!--/body-->|<ul class="toc".*?</ul>|<!--tr-->.*?<!--/tr-->|<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S)


def translate(h, page, table, pats):
    """Swap every text between tags, and the readable attributes. Scripts and styles are left alone."""
    done = {x for tb in (table, U.TEXT) for x in tb.values()} if LANG != 'zh' else set()  # already translated text

    def one(raw, tables):
        t = html.unescape(raw).strip()
        if not t or re.search('[\u4e00-\u9fff]', t):
            return raw
        for tb in tables:
            if t in tb:
                new = tb[t]
                break
        else:
            for rx, f in pats:
                m = re.fullmatch(rx, t)
                if m:
                    new = f(m)
                    break
            else:
                if not OKTEXT.match(t) and t not in done:
                    miss(page, t)
                return raw
        if LANG != 'zh':
            new = re.sub(r' ([:;?!»])', '\u00a0\\1', new).replace('« ', '«\u00a0')
        lead, tail = re.match(r'\s*', raw).group(0), re.search(r'\s*$', raw).group(0)
        if re.search('[\u4e00-\u9fff。，：（）]$', new):
            tail = tail if '\n' in tail else ''
        if re.match('[\u4e00-\u9fff。，：（）]', new):
            lead = lead if '\n' in lead else ''
        return lead + html.escape(new, quote=False) + tail

    out = []
    for part in TOK.split(h):
        if part.startswith('<'):
            if not part.startswith(('<title', '<script', '<style', '<!--', '<ul class="toc"')):
                part = re.sub(r'\b(title|alt|aria-label|placeholder)="([^"]*)"',
                              lambda m: f'{m.group(1)}="{esc(html.unescape(one(m.group(2), (U.ATTR, table, U.TEXT))))}"', part)
            out.append(part)
        else:
            out.append(one(part, (table, U.TEXT)))
    return re.sub('<!--/?tr-->', '', ''.join(out))


def code(h, page, rules):
    """Exact replacements inside the page's own script."""
    i = h.rindex('<script>')
    a, s = h[:i], h[i:]
    for old, new in rules:
        if old not in s:
            miss(page, 'code: ' + old)
        s = s.replace(old, new)
    return a + s


def finish(h, rel, title, desc):
    h = h.replace('<html lang="en">', f'<html lang="{M["lang"]}">', 1)
    t, d = esc(title), esc(desc)
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', h, count=1, flags=re.S)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t, h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + d, h)
    h = re.sub(rf'href="/({LOCAL}|\?|#|")', rf'href="/{LANG}/\1', h)
    h = re.sub(r'href="/zh/\?effect', f'href="/{LANG}/?effect', h)
    if LANG == 'zh':
        h = re.sub(r'Montserrat, ?(?=sans-serif|system-ui)', CJK, h)
    h = h.replace('r.pathname==="/"', f'r.pathname==="/{LANG}/"')
    return h.replace('</head>', CSS[LANG] + '</head>', 1)


def build(SITE, ctx, lang):
    use(lang)
    missing.clear()
    read, write, D, slug = ctx['read'], ctx['write'], ctx['D'], ctx['slug']
    shutil.rmtree(os.path.join(SITE, lang), ignore_errors=True)
    Z = data(D, slug)
    names = [b[0] for b in D['B']] + sorted({x for l in D['LK'] for x in [l[0]] + l[1]} | set(G['SU']))
    for n in names:
        if n not in G['names'] and n not in G['SU']:
            miss('names', 'name ' + n)
    for n, v in G['SU'].items():
        G['names'].setdefault(n, v[0])
    pats = patterns(sorted(set(names)))
    titles = {}
    for a in ctx['ARTICLES']:
        if a['slug'] in U.ART:
            titles[a['title']], titles[a['desc']] = U.ART[a['slug']][0], U.ART[a['slug']][2]
    out = lambda rel, h: write(os.path.join(SITE, lang, *(rel.split('/') if rel else []), 'index.html'), h)
    src = lambda rel: read(os.path.join(SITE, *(rel.split('/') if rel else []), 'index.html'))
    shared = {}
    for m in (G['stat'], U.TRAIT, U.CLS, U.RAR, U.FAC):
        shared.update(m)
    shared['Support'] = U.CLS['Support']
    for k, v in D['K'].items():
        shared.setdefault(v[0], Z['K'][k][0])
        shared[v[2]] = Z['K'][k][2]
    nav_support = lambda h: h.replace('<span class="ls">Support</span>', f'<span class="ls">{U.TEXT["Support"]}</span>')

    # Bot Database
    h = nav_support(src(''))
    h = re.sub(r'(<script id="data"[^>]*>).*?(</script>)', lambda m: m.group(1) + jdump(Z) + m.group(2), h, count=1, flags=re.S)
    h = code(h, 'db', U.JS_DB)
    out('', finish(translate(h, 'db', {}, pats), '', *U.HEAD['']))

    # Tier Maker + Team Builder
    h = nav_support(src('tier-maker'))
    def bots(m):
        L = json.loads(m.group(2))
        for b in L:
            b.update(en=b['name'], name=nm(b['name']), trait=U.TRAIT[b['trait']], cls=U.CLS[b['cls']], rarity=U.RAR[b['rarity']])
        return m.group(1) + jdump(L) + m.group(3)
    h = re.sub(r'(<script id="bots"[^>]*>)(.*?)(</script>)', bots, h, count=1, flags=re.S)
    h = code(h, 'tier-maker', U.JS_TM)
    out('tier-maker', finish(translate(h, 'tier-maker', {}, pats), 'tier-maker', *U.HEAD['tier-maker']))

    # Daily Checklist
    h = code(nav_support(src('daily')), 'daily', U.JS_DAILY)
    out('daily', finish(translate(h, 'daily', {}, pats), 'daily', *U.HEAD['daily']))

    # Glossary
    h = nav_support(src('glossary'))
    cats = {}
    for c in ctx['GLOSS']['categories']:
        cats[c[1]], cats[c[2]] = ZG.CATS.get(c[0], (c[1], c[2]))
    t = dict(shared, **cats)
    for k, v in D['K'].items():
        t[v[0]] = Z['K'][k][0]
    def terms(m):  # searchable in both languages
        k = m.group(1)
        who = [nm(b[0]) for b in D['B'] if b[0].lower() in html.unescape(m.group(2))]
        return f'id="{k}" data-s="{esc(" ".join([Z["K"][k][0], Z["K"][k][2]] + who).lower())} {m.group(2)}"' if k in Z['K'] else m.group(0)
    h = re.sub(r'id="([a-z-]+)" data-s="([^"]*)"', terms, h)
    out('glossary', finish(translate(h, 'glossary', t, pats), 'glossary', *U.HEAD['glossary']))

    # Support Units
    h = nav_support(src('support-units'))
    em = lambda s: re.sub(r'(\d+(?:[.,]\d+)?(?:\u00a0?%|秒| s\b)|\d+点能量|\d+个增益效果|\d+ points d’énergie|\d+ effets positifs)', r'<em>\1</em>', html.escape(s, quote=False))
    for u in ctx['UNITS']:
        i = h.index(f'<article class="un" id="{u["name"].lower()}"')
        j = h.index('</article>', i)
        card = h[i:j]
        z = G['SU'].get(u['name'])
        if z and [len(s['levels']) for s in u['skills']] == [len(s) - 1 for s in z[1]]:
            sk = ''.join(f'<div class="sk"><h4>{esc(zs[0])}<span>{U.TYPE[s["kind"]]}</span></h4><ol>'
                         + ''.join(f'<li><b>{"Lv." if LANG == "zh" else "Niv."} {lv[0]}</b><span>{em(x)}</span></li>' for lv, x in zip(s['levels'], zs[1:])) + '</ol></div>'
                         for s, zs in zip(u['skills'], z[1]))
            card = re.sub(r'<div class="sk">.*</div>(?=</div>$)', lambda m: '<!--tr-->' + sk + '<!--/tr-->', card, count=1, flags=re.S)
        else:
            miss('support-units', 'unit ' + u['name'])
        take = dict(zip(u['take'], U.TAKES.get(u['name'], [])))
        for en, zz in take.items():
            card = card.replace(f'<p>{html.escape(en, quote=False)}</p>', f'<!--tr--><p>{html.escape(typo(zz), quote=False)}</p><!--/tr-->')
        h = h[:i] + card + h[j:]
    out('support-units', finish(translate(h, 'support-units', shared, pats), 'support-units', *U.HEAD['support-units']))

    # About, Privacy
    for pg, h1 in (('about', M['h1about']), ('privacy', M['h1priv'])):
        body = ctx['md_to_html'](typo(read(os.path.join(HERE, lang, pg + '.md'))))
        h = re.sub(r'<div class="body">.*?\n</div>\n</article>', lambda m: f'<!--tr--><div class="body">\n{body}\n</div><!--/tr-->\n</article>', nav_support(src(pg)), count=1, flags=re.S)
        h = re.sub(r'<h1>.*?</h1>', lambda m: f'<h1><!--tr-->{typo(h1)}<!--/tr--></h1>', h, count=1, flags=re.S)
        h = finish(translate(h, pg, {}, pats), pg, *U.HEAD[pg])
        if pg == 'privacy':
            h = re.sub(rf'<a href="/{lang}/privacy/">(英文版|version)', r'<a href="/privacy/">\1', h)
        out(pg, h)

    # Bot pages
    ZS = {}
    for a, b in zip(D['S'], Z['S']):
        ZS.setdefault(a[0], []).append((a, b))
    for b, zb in zip(D['B'], Z['B']):
        n, rel = b[0], f'bots/{slug(b[0])}'
        h = nav_support(src(rel))
        t = dict(shared)
        t.update(titles)
        t[n] = zb[0]
        for a, z in ZS.get(n, []):
            t[a[6] + '.'] = z[6] + M['dot']
            if a[3]:
                t.setdefault(a[3], z[3])
            if a[1] == 'Mechanic':
                t[f'Tested by ChronoMirage: {a[2]}'] = M['tested'] + (M['colon'] + z[2] if a[2] else '')
            else:
                t[f'{a[1]}: {a[2]}'] = f'{z[1]}{M["colon"]}{z[2]}'
        if b[7]:
            t[b[7]] = zb[7]
        for e, z in zip(D['SC'].get(n, {}).get('e', []), Z['SC'].get(zb[0], {}).get('e', [])):
            t[e + '.'] = z + M['dot']
        tal, zt = D['T'].get(n), Z['T'].get(zb[0])
        if tal:
            t[f'Talent: {tal["sk"]}'] = M['talent'].format(zt['sk'])
            for k in ('s3', 's9'):
                if tal.get(k):
                    t[tal[k] + '.'] = zt[k] + M['dot']
        for l, z in zip(D['LK'], Z['LK']):
            mk = lambda s: esc(s).replace('{', '<b>').replace('}', '</b>')
            h = h.replace(f'<p>{mk(l[2])}.</p>', f'<!--tr--><p>{mk(z[2])}{M["dot"]}</p><!--/tr-->') if n in [l[0]] + l[1] else h
        h = translate(h, rel, t, pats)
        if zb[0] != n:
            h = re.sub(r'(<header class="ah bh">.*?<h1>)([^<]+?)\s*(?=<span)', lambda m: f'{m.group(1)}{m.group(2)}<small lang="en">{esc(n)}</small> ', h, count=1, flags=re.S)
        out(rel, finish(h, rel, M['bot_title'].format(zb[0], n),
                        M['bot_desc'].format(zb[0], n, rar=zb[4], tr=zb[2], cls=zb[3], fac=zb[5], tier=b[1], extra=M['extra'] if n in D['SC'] else '')))
    write(os.path.join(SITE, lang, 'bots', 'index.html'), src('bots').replace('url=/"', f'url=/{lang}/"').replace('href="/"', f'href="/{lang}/"').replace('replace("/")', f'replace("/{lang}/")').replace('Bot Database', M['dbname']))
    h = nav_support(read(os.path.join(SITE, '404.html')))
    write(os.path.join(SITE, lang, '404.html'), finish(translate(h, '404', {}, pats), '', M['nf'], M['nfd']))

    # Articles
    tb = dict(shared, **titles)
    h = translate(nav_support(src('articles')), 'articles', tb, pats)
    h = re.sub(r'(<header class="top"><h1>).*?</h1>', lambda m: f'{m.group(1)}{M["arts_h1"]}</h1>', h, count=1, flags=re.S)
    out('articles', finish(h, 'articles', *U.HEAD['articles']))
    for a in ctx['ARTICLES']:
        rel, p = 'articles/' + a['slug'], os.path.join(HERE, lang, 'articles', a['slug'] + '.md')
        if a['slug'] not in U.ART or not os.path.exists(p):
            miss(rel, 'whole article')
            continue
        title, h1, desc = U.ART[a['slug']]
        body = ctx['md_to_html'](typo(read(p)))
        if a['kind'] == 'Tier list':
            body = translate(ctx['tier_list_body'](body).replace('&shy;', '') if lang == 'zh' else ctx['tier_list_body'](body), rel, shared, [x for x in pats] + [(r'.*[\u00c0-\u017f’].*|.*', lambda m: m.group(0))])
        body = body.replace('href="/articles/', f'href="/{lang}/articles/')
        toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        toc_html = f'<ul class="toc" aria-label="{esc(U.ATTR["On this page"])}">' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + '</ul>'
        h = nav_support(src(rel))
        h = re.sub(r'<ul class="toc".*?</ul>', lambda m: toc_html, h, count=1, flags=re.S)
        h = re.sub(r'<!--body-->.*?<!--/body-->', lambda m: f'<!--body-->\n{ctx["with_article_ads"](body)}\n<!--/body-->', h, count=1, flags=re.S)
        h = re.sub(r'(<header class="ah">.*?<h1>).*?</h1>', lambda m: f'{m.group(1)}<!--tr-->{typo(h1)}<!--/tr--></h1>', h, count=1, flags=re.S)
        h = translate(h, rel, dict(tb, **{re.sub('<[^>]+>', '', x): x for x in re.split('<b>|</b>', html.unescape(h1))}), pats)
        out(rel, finish(h, rel, title + ' | ChronoMirage', desc))
    print(f'{lang}:', len(D['B']) + len(PAGES) + len(ctx['ARTICLES']), 'pages;', len(missing), 'texts missing')
    for w, p in list(missing.items())[:60]:
        print(f'  {lang} missing', f'[{p}]', w[:150])


def typo(t):
    """French spacing (non-breaking) in Markdown. Leaves files with a script alone."""
    if LANG != 'fr' or '<script' in t:
        return t
    t = re.sub(r'(?<=[\wÀ-ÿ»)*’]) ([:;?!»])(?=\s|$|\*)', '\u00a0\\1', t, flags=re.M)
    return re.sub(r'(?<=\d) %', '\u00a0%', t).replace('« ', '«\u00a0')


# language switch and hreflang, applied by finish_all() to every page
def lang_of(rel):
    p = rel.split('/')[0]
    return (p, rel[len(p) + 1:]) if p in LANGS else ('en', rel)


def switch(h, rel, SITE):
    """rel: path of the page's folder under site/ ('' = home)."""
    cur, base = lang_of(rel)
    h = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', h)
    h = re.sub(r'<a class="lgsw".*?</a>|<details class="lgsw">.*?</details>', '', h, flags=re.S)
    path = '/' + (base + '/' if base else '')
    has = {l: os.path.exists(os.path.join(SITE, *([] if l == 'en' else [l]), *(base.split('/') if base else []), 'index.html')) for l in ['en'] + LANGS}
    url = lambda l: ('' if l == 'en' else '/' + l) + (path if has[l] else '/')
    keep = ' onclick="if(this.hash!==location.hash)this.hash=location.hash"' if base == 'tier-maker' else ''
    items = ''.join(f'<a href="{url(l)}" hreflang="{NAMES[l][2]}" lang="{NAMES[l][2]}"{keep if l != cur else ""}{" aria-current=true" if l == cur else ""}>{NAMES[l][1]}</a>' for l in ['en'] + LANGS)
    h = h.replace('<a class="yt"', f'<details class="lgsw"><summary aria-label="Language / 语言 / Langue"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></svg>{NAMES[cur][0]}</summary><div>{items}</div></details><a class="yt"', 1)
    if sum(has.values()) > 1:
        S = 'https://tfew.guide'
        alt = ''.join(f'<link rel="alternate" hreflang="{NAMES[l][2]}" href="{S}{url(l)}">\n' for l in has if has[l])
        h = h.replace('</head>', alt + f'<link rel="alternate" hreflang="x-default" href="{S}{url("en")}">\n</head>', 1)
    return h


LG_CSS = ('.site .lgsw{position:relative;flex:none}.site .lgsw summary{box-sizing:border-box;height:40px;padding:0 10px;border:1.5px solid #2a3558;border-radius:10px;display:flex;align-items:center;gap:6px;'
          'color:#eef3ff;font:800 13px/1 Montserrat,PingFang SC,Microsoft YaHei,sans-serif;white-space:nowrap;cursor:pointer;list-style:none}.site .lgsw summary::-webkit-details-marker{display:none}'
          '.site .lgsw svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:1.8}.site .lgsw summary:hover,.site .lgsw[open] summary{border-color:#5fe6ff;color:#5fe6ff}.site .lgsw summary:focus-visible,.site .lgsw a:focus-visible{outline:3px solid #ffe34d;outline-offset:2px}'
          '.site .lgsw div{position:absolute;right:0;top:46px;z-index:20;min-width:130px;padding:6px;border:1.5px solid #2a3558;border-radius:12px;background:#12172a;box-shadow:0 12px 30px rgba(0,0,0,.5);display:grid;gap:2px}'
          '.site .lgsw a{display:block;padding:11px 12px;border-radius:8px;color:#eef3ff;text-decoration:none;font:700 14px/1 Montserrat,PingFang SC,Microsoft YaHei,sans-serif;white-space:nowrap}.site .lgsw a:hover{background:rgba(95,230,255,.12)}.site .lgsw a[aria-current]{color:#5fe6ff}'
          '@media(min-width:601px) and (max-width:900px){.site .lgsw summary{padding:0 9px}.site .lgsw svg{display:none}.site .nl a{padding:9px 4px!important}}')


def foot_links(lang):
    use(lang)
    a, b, c = M['foot']
    return f' <span class="fl"><a href="/{lang}/glossary/">{a}</a> · <a href="/{lang}/about/">{b}</a> · <a href="/{lang}/privacy/">{c}</a></span>'
