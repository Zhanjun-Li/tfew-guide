"""Builds the Simplified Chinese site (/zh/) from the finished English pages. Called at the end of build.py.

In-game text (bot names, skills, Supercharge, Talents, Links, Support Units, effect explanations) comes from
zh/game.json, which holds the game's OWN Simplified Chinese text (never a translation of the English site).
Interface words and ChronoMirage's notes are in zh/ui.py, effect names in zh/glossary.py, two info pages in zh/*.md.
Anything without Chinese stays English and is listed as "ZH missing" in the build output: add it there, don't guess game text.
"""
import html
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'zh'))
import glossary as ZG  # noqa: E402
import ui as U  # noqa: E402

G = json.load(open(os.path.join(HERE, 'zh', 'game.json')))
PAGES = ['', 'tier-maker', 'support-units', 'glossary', 'daily', 'about', 'privacy']  # plus every bots/<id>
LOCAL = r'(?:support-units|tier-maker|bots|daily|glossary|about|privacy)/'
CJK = 'Montserrat,PingFang SC,Hiragino Sans GB,Microsoft YaHei,Noto Sans SC,'
CSS = ('<style>/*zh*/html{font-synthesis-style:none}.sub,.lead,p{text-wrap:pretty}.nl a{letter-spacing:.02em}'
       '.bh h1 small,.dh h2 small{font:700 .42em Montserrat,sans-serif;color:var(--soft);letter-spacing:0;margin-left:8px}</style>\n')
esc = lambda s: html.escape(str(s), quote=True)
missing = {}


def miss(page, what):
    missing.setdefault(what, page)


def nm(n):
    return G['names'].get(n, n)


def star(u):
    m = re.match(r'(\d)\s+(red|yellow|purple)\s+stars?$', u or '')
    return f'{U.STAR[m.group(2)]}{m.group(1)}星' if m else u


def effect(k, old):
    """[name, category, description] of an effect keyword."""
    if k not in ZG.K:
        miss('glossary', 'effect ' + k)
        return old
    name, gid, own = ZG.K[k]
    game = G['K'].get(str(gid), '') if gid else ''
    game = game + '。' if game and not game.endswith('。') else game
    return [name, old[1], game + own]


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
        return f'{v[i]}（技能「{skill_name(bot, m.group(1)) or m.group(1)}」{m.group(2).replace(", ", "、")} 生效）'
    return v[i]


def stats(s):
    out = []
    for x in (s or '').split(';'):
        m = re.match(r'\s*(.*?)\s+([\d.]+%?)', x)
        if m:
            out.append(f'{G["stat"].get(m.group(1), m.group(1))} {m.group(2)}')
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
    return [
        (r'Tier (SS|[SABCD])', lambda m: m.group(1) + ' 级'),
        (r'(\d+) bots?', lambda m: f'{m.group(1)} 名角色'), (r'(\d+) Links?', lambda m: f'{m.group(1)} 个联结'),
        (r'Lv\.\s?(\d+)\+?', lambda m: m.group(0)), (r'Unlocks at (\d \w+ stars?)', lambda m: star(m.group(1)) + '解锁'),
        (f'Watch the spotlight video for {N}', lambda m: f'观看{z(m)}解析视频（英文）'),
        (f'Links {N} starts \\((\\d+)\\)', lambda m: f'{z(m)}发起的联结（{m.group(2)}）'), (f'Links {N} is a member of \\((\\d+)\\)', lambda m: f'{z(m)}参与的联结（{m.group(2)}）'),
        (r'More (\w+) tier bots', lambda m: f'更多 {m.group(1)} 级角色'), (f'{N} portrait', lambda m: z(m)), (N, z), (f'\\+ {N}', lambda m: '+ ' + z(m)), (f'{N} \\+', lambda m: z(m) + ' +'), (f'{N} \\+ {N}', lambda m: z(m) + ' + ' + z(m, 2)),
        (r'At Charge Lv\.40: Health \+(\S+), Attack \+(\S+), Defense \+(\S+), (.+?) \+(\S+)\. See what each level costs in',
         lambda m: f'超载 40 级时：生命 +{m.group(1)}，攻击 +{m.group(2)}，防御 +{m.group(3)}，{G["stat"].get(m.group(4), m.group(4))} +{m.group(5)}。各等级材料见'),
        (r'Calibration bonuses at 9/9: (.*)\.', lambda m: '9/9 校准总加成：' + stats(m.group(1)).replace('; ', '；') + '。'),
        (r'(\d+) status effects and keywords from bot skills in Transformers: Eternal War, what they do, and which bots have them\. Tap a portrait to open that bot in the',
         lambda m: f'《变形金刚：永恒之战》角色技能中的 {m.group(1)} 种状态效果和关键词：各有什么作用，哪些角色拥有。点击头像可在'),
        (r'(\S+), max (\S+)', lambda m: f'{m.group(1)}，满级 {m.group(2)}'),
        (r'(' + '|'.join(map(re.escape, G['stat'])) + r') (\d+(?:\.\d+)?%?)', lambda m: f'{G["stat"][m.group(1)]} {m.group(2)}'),
    ]


OKTEXT = re.compile(r'^[\W\d_]*$|^(ChronoMirage|YouTube|tfew\.guide|Cloudflare|Google AdSense|www\.aboutads\.info|SS|S|A|B|C|D|3/9|9/9|Esc|中文|EN)$')
TOK = re.compile(r'(<title>.*?</title>|<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S)


def translate(h, page, table, pats):
    """Swap every text between tags, and the readable attributes. Scripts and styles are left alone."""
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
                if not OKTEXT.match(t):
                    miss(page, t)
                return raw
        lead, tail = re.match(r'\s*', raw).group(0), re.search(r'\s*$', raw).group(0)
        if re.search('[\u4e00-\u9fff。，：（）]$', new):
            tail = tail if '\n' in tail else ''
        if re.match('[\u4e00-\u9fff。，：（）]', new):
            lead = lead if '\n' in lead else ''
        return lead + html.escape(new, quote=False) + tail

    out = []
    for part in TOK.split(h):
        if part.startswith('<'):
            if not part.startswith(('<title', '<script', '<style', '<!--')):
                part = re.sub(r'\b(title|alt|aria-label|placeholder)="([^"]*)"',
                              lambda m: f'{m.group(1)}="{esc(html.unescape(one(m.group(2), (U.ATTR, table, U.TEXT))))}"', part)
            out.append(part)
        else:
            out.append(one(part, (table, U.TEXT)))
    return ''.join(out)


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
    h = h.replace('<html lang="en">', '<html lang="zh-CN">', 1)
    t, d = esc(title), esc(desc)
    h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t}</title>', h, count=1, flags=re.S)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t, h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + d, h)
    h = re.sub(rf'href="/({LOCAL}|\?|#|")', r'href="/zh/\1', h)
    h = re.sub(r'Montserrat, ?(?=sans-serif|system-ui)', CJK, h)
    h = h.replace('r.pathname==="/"', 'r.pathname==="/zh/"')
    return h.replace('</head>', CSS + '</head>', 1)


def build(SITE, ctx):
    read, write, D, slug = ctx['read'], ctx['write'], ctx['D'], ctx['slug']
    shutil.rmtree(os.path.join(SITE, 'zh'), ignore_errors=True)
    Z = data(D, slug)
    names = [b[0] for b in D['B']] + sorted({x for l in D['LK'] for x in [l[0]] + l[1]} | set(G['SU']))
    for n in names:
        if n not in G['names'] and n not in G['SU']:
            miss('names', 'name ' + n)
    for n, v in G['SU'].items():
        G['names'].setdefault(n, v[0])
    pats = patterns(sorted(set(names)))
    out = lambda rel, h: write(os.path.join(SITE, 'zh', *(rel.split('/') if rel else []), 'index.html'), h)
    src = lambda rel: read(os.path.join(SITE, *(rel.split('/') if rel else []), 'index.html'))
    shared = {}
    for m in (U.TRAIT, U.CLS, U.RAR, U.FAC, G['stat']):
        shared.update(m)
    shared['Support'] = U.CLS['Support']
    for k, v in D['K'].items():
        shared.setdefault(v[0], Z['K'][k][0])
        shared[v[2]] = Z['K'][k][2]
    nav_support = lambda h: h.replace('<span class="ls">Support</span>', '<span class="ls">协战</span>')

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
    em = lambda s: re.sub(r'(\d+(?:\.\d+)?(?:%|秒)|\d+点能量|\d+个增益效果)', r'<em>\1</em>', html.escape(s, quote=False))
    for u in ctx['UNITS']:
        i = h.index(f'<article class="un" id="{u["name"].lower()}"')
        j = h.index('</article>', i)
        card = h[i:j]
        z = G['SU'].get(u['name'])
        if z and [len(s['levels']) for s in u['skills']] == [len(s) - 1 for s in z[1]]:
            sk = ''.join(f'<div class="sk"><h4>{esc(zs[0])}<span>{U.TYPE[s["kind"]]}</span></h4><ol>'
                         + ''.join(f'<li><b>Lv. {lv[0]}</b><span>{em(x)}</span></li>' for lv, x in zip(s['levels'], zs[1:])) + '</ol></div>'
                         for s, zs in zip(u['skills'], z[1]))
            card = re.sub(r'<div class="sk">.*</div>(?=</div>$)', lambda m: sk, card, count=1, flags=re.S)
        else:
            miss('support-units', 'unit ' + u['name'])
        take = dict(zip(u['take'], U.TAKES.get(u['name'], [])))
        for en, zz in take.items():
            card = card.replace(f'<p>{html.escape(en, quote=False)}</p>', f'<p>{html.escape(zz, quote=False)}</p>')
        h = h[:i] + card + h[j:]
    out('support-units', finish(translate(h, 'support-units', shared, pats), 'support-units', *U.HEAD['support-units']))

    # About, Privacy
    for pg, h1 in (('about', '关于 <b>tfew.guide</b>'), ('privacy', '隐私<b>政策</b>')):
        body = ctx['md_to_html'](read(os.path.join(HERE, 'zh', pg + '.md')))
        h = re.sub(r'<div class="body">.*?\n</div>\n</article>', lambda m: f'<div class="body">\n{body}\n</div>\n</article>', nav_support(src(pg)), count=1, flags=re.S)
        h = re.sub(r'<h1>.*?</h1>', lambda m: f'<h1>{h1}</h1>', h, count=1, flags=re.S)
        h = finish(translate(h, pg, {}, pats), pg, *U.HEAD[pg])
        if pg == 'privacy':
            h = h.replace('<a href="/zh/privacy/">英文版', '<a href="/privacy/">英文版')
        out(pg, h)

    # Bot pages
    ZS = {}
    for a, b in zip(D['S'], Z['S']):
        ZS.setdefault(a[0], []).append((a, b))
    arts = {a['title'] for a in ctx['ARTICLES']}
    for b, zb in zip(D['B'], Z['B']):
        n, rel = b[0], f'bots/{slug(b[0])}'
        h = nav_support(src(rel))
        t = dict(shared)
        t.update({x: x + '（英文）' for x in arts})
        t[n] = zb[0]
        for a, z in ZS.get(n, []):
            t[a[6] + '.'] = z[6] + '。'
            if a[3]:
                t.setdefault(a[3], z[3])
            if a[1] == 'Mechanic':
                t[f'Tested by ChronoMirage: {a[2]}'] = f'ChronoMirage 实测：{z[2]}' if a[2] else 'ChronoMirage 实测'
            else:
                t[f'{a[1]}: {a[2]}'] = f'{z[1]}：{z[2]}'
        if b[7]:
            t[b[7]] = zb[7]
        for e, z in zip(D['SC'].get(n, {}).get('e', []), Z['SC'].get(zb[0], {}).get('e', [])):
            t[e + '.'] = z + '。'
        tal, zt = D['T'].get(n), Z['T'].get(zb[0])
        if tal:
            t[f'Talent: {tal["sk"]}'] = f'天赋：{zt["sk"]}'
            for k in ('s3', 's9'):
                if tal.get(k):
                    t[tal[k] + '.'] = zt[k] + '。'
        for l, z in zip(D['LK'], Z['LK']):
            mk = lambda s: esc(s).replace('{', '<b>').replace('}', '</b>')
            h = h.replace(f'<p>{mk(l[2])}.</p>', f'<p>{mk(z[2])}。</p>') if n in [l[0]] + l[1] else h
        h = translate(h, rel, t, pats)
        h = re.sub(r'(<header class="ah bh">.*?<h1>)([^<]+?)\s*(?=<span)', lambda m: f'{m.group(1)}{m.group(2)}<small lang="en">{esc(n)}</small> ', h, count=1, flags=re.S)
        extra = '、形态超载和天赋' if n in D['SC'] else ''
        out(rel, finish(h, rel, f'{zb[0]}（{n}）技能、形态超载与天赋 | 变形金刚：永恒之战',
                        f'《变形金刚：永恒之战》{zb[0]}（{n}）：{zb[4]}、{zb[2]}、{zb[3]}（{zb[5]}）。各等级技能及解锁星级{extra}。ChronoMirage 强度：{b[1]} 级。'))
    write(os.path.join(SITE, 'zh', 'bots', 'index.html'), src('bots').replace('url=/"', 'url=/zh/"').replace('href="/"', 'href="/zh/"').replace('replace("/")', 'replace("/zh/")').replace('Bot Database', '角色库'))
    h = nav_support(read(os.path.join(SITE, '404.html')))
    write(os.path.join(SITE, 'zh', '404.html'), finish(translate(h, '404', {}, pats), '', '找不到页面 | ChronoMirage', '这个页面不存在。'))
    print('zh:', len(D['B']) + len(PAGES), 'pages;', len(missing), 'texts without Chinese')
    for w, p in list(missing.items())[:60]:
        print('  ZH missing', f'[{p}]', w[:150])


# language switch and hreflang, applied by finish_all() to every page
def switch(h, rel, SITE):
    """rel: path of the page's folder under site/ ('' = home)."""
    zh = rel == 'zh' or rel.startswith('zh/')
    base = rel[3:] if zh else rel
    en_url = '/' + (base + '/' if base else '')
    has = os.path.exists(os.path.join(SITE, 'zh', *([base] if base else []), 'index.html'))
    zh_url = '/zh' + en_url if has else '/zh/'
    h = re.sub(r'<link rel="alternate" hreflang[^>]*>\n?', '', h)
    h = re.sub(r'<a class="lgsw".*?</a>', '', h, flags=re.S)
    to, lab, name, code_ = (en_url, 'EN', 'English', 'en') if zh else (zh_url, '中文', '简体中文', 'zh-CN')
    keep = ' onclick="if(this.hash!==location.hash)this.hash=location.hash"' if base == 'tier-maker' else ''
    a = f'<a class="lgsw" href="{to}" hreflang="{code_}" lang="{code_}" title="{name}" aria-label="{name}"{keep}>{lab}</a>'
    h = h.replace('<a class="yt"', a + '<a class="yt"', 1)
    if has:
        S = 'https://tfew.guide'
        h = h.replace('</head>', f'<link rel="alternate" hreflang="en" href="{S}{en_url}">\n<link rel="alternate" hreflang="zh-CN" href="{S}{zh_url}">\n'
                      f'<link rel="alternate" hreflang="x-default" href="{S}{en_url}">\n</head>', 1)
    return h


LG_CSS = ('.site .lgsw{box-sizing:border-box;height:40px;min-width:44px;padding:0 11px;border:1.5px solid #2a3558;border-radius:10px;display:inline-flex;align-items:center;justify-content:center;'
          'color:#eef3ff;text-decoration:none;font:800 13px Montserrat,PingFang SC,Microsoft YaHei,sans-serif;white-space:nowrap;flex:none}'
          '.site .lgsw:hover{border-color:#5fe6ff;color:#5fe6ff}.site .lgsw:focus-visible{outline:3px solid #ffe34d;outline-offset:2px}'
          '@media(min-width:601px) and (max-width:900px){.site .lgsw{padding:0 8px;min-width:40px}.site .nl a{padding:9px 4px!important}}')
