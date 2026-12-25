"""Static, crawlable pages: one per bot (/bots/<id>/), an index (/bots/), the 404 page and sitemap.xml.

The Bot Database itself is rendered by JavaScript from the JSON in site/index.html. These pages put
the same text in plain HTML so search engines (and AdSense review) can read it. Called from build.py.
"""
import datetime
import html
import json
import os
import re

SITE_URL = 'https://tfew.guide'
# "← Bot Database" goes back in history when the visitor came from it, so filters and scroll stay as they were
BACK_JS = ('<script>(function(){var a=document.getElementById("back");if(!a)return;a.addEventListener("click",function(e){'
           'try{var r=document.referrer&&new URL(document.referrer);if(r&&r.origin===location.origin&&r.pathname==="/"&&history.length>1){e.preventDefault();history.back()}}catch(x){}})})();</script>\n')
esc = lambda s: html.escape(str(s), quote=True)

BOT_CSS = """
.bh{display:flex;gap:20px;align-items:center;flex-wrap:wrap}
.bh .pt{width:120px;height:120px}
.chips{display:flex;flex-wrap:wrap;gap:6px 8px;margin:10px 0 0;padding:0;list-style:none}
.chips li{border:1.5px solid var(--line);border-radius:999px;padding:3px 11px;font-size:13px;font-weight:700;color:var(--soft)}
.chips li.u{border-color:#5fe6ff;color:#5fe6ff}
.open{display:inline-block;margin-top:14px;font-size:14px}
.note{border-left:3px solid var(--yel);padding:10px 14px;background:rgba(255,227,77,.06);border-radius:0 10px 10px 0}
.skill{margin:0 0 22px}
.skill h3{margin:0 0 6px;font:italic 900 19px/1.25 Montserrat,sans-serif}
.skill h3 small{font:700 12px Montserrat,sans-serif;color:var(--soft);text-transform:uppercase;letter-spacing:.06em;margin-left:8px}
.lvl{list-style:none;margin:0;padding:0}
.lvl li{display:grid;grid-template-columns:54px minmax(0,1fr);gap:10px;padding:7px 0;border-top:1px solid rgba(42,53,88,.7)}
.lvl b{color:var(--cyan);font-size:14px}
.lvl em{display:block;font-style:normal;font-size:12.5px;color:var(--yel);font-weight:700;margin-top:2px}
.stats{color:var(--soft)}
.botgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:12px;margin:10px 0 26px}
.botgrid a{display:block;text-decoration:none;color:var(--ink);font-size:13px;text-align:center}
.botgrid .pt{width:100%;height:auto;aspect-ratio:1;margin-bottom:6px}
.tierh{display:flex;align-items:center;gap:10px;margin:26px 0 4px}
@media(max-width:600px){.botgrid{grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.botgrid a{font-size:11px}}
.kws{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 2px}
.kw{display:inline-block;border:1.5px solid var(--k);color:var(--k);border-radius:999px;padding:1px 9px;font:700 12px/1.6 Montserrat,sans-serif;text-decoration:none}
.kw small{opacity:.75;margin-left:4px}
.lks{display:grid;gap:10px}.lk{border:1.5px solid var(--line);border-radius:12px;padding:10px 12px;background:#0c1022}
.lkt{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-weight:800}.lkt a{display:inline-flex;align-items:center;gap:6px;text-decoration:none;color:var(--ink)}
.lkt img{width:34px;height:34px;border-radius:8px;border:2px solid var(--rc)}.lkt .me{color:var(--yel)}.lk p{margin:6px 0 0}
.back{display:inline-block;font-size:14px;margin:0 0 6px}
.nf{text-align:center;padding:60px 0 20px}.nf h1{font-size:clamp(40px,9vw,90px)}.nf p{color:var(--soft)}
"""

def _vid_map(db_html):
    m = re.search(r'VID=(\{.*?\});', db_html)
    try:
        return json.loads(m.group(1)) if m else {}
    except ValueError:
        return {}


def _skills_html(rows, kw=lambda name: ''):
    groups = {}
    for r in rows:
        groups.setdefault((r[1], r[2]), []).append(r)
    out = []
    # skills in the game's order; tested Mechanic notes go last
    keys = [k for k in groups if k[0] != 'Mechanic'] + [k for k in groups if k[0] == 'Mechanic']
    for typ, name in keys:
        rs = groups[(typ, name)]
        if typ == 'Mechanic':
            out.append(f'<div class="skill"><h3>Tested by ChronoMirage: {esc(name)}</h3>'
                       + ''.join(f'<p>{esc(r[6])}.</p>' for r in rs) + '</div>')
            continue
        tag = rs[0][3]
        items = []
        for r in rs:
            lv = f'Lv.{r[4]}' if r[4] is not None else '—'
            unl = f'<em>Unlocks at {esc(r[5])}</em>' if r[5] else ''
            items.append(f'<li><b>{lv}</b><span>{esc(r[6])}.{unl}</span></li>')
        out.append(f'<div class="skill"><h3>{esc(typ)}: {esc(name)}{f"<small>{esc(tag)}</small>" if tag else ""}</h3>'
                   f'{kw(name)}<ul class="lvl">{"".join(items)}</ul></div>')
    return '\n'.join(out)


def _kw(ids, K, KCOL):
    out = []
    for k, lv in ids:
        if k not in K:
            continue
        name, cat, desc = K[k][0], K[k][1], K[k][2]
        more = f'<small>Lv.{lv}+</small>' if isinstance(lv, int) and lv > 1 else ''
        out.append(f'<a class="kw" href="/glossary/#{esc(k)}" title="{esc(desc)}" style="--k:{KCOL.get(cat, "#c3cbe0")}">{esc(name)}{more}</a>')
    return f'<div class="kws">{"".join(out)}</div>' if out else ''


def build(SITE, ctx):
    """ctx: head, nav, FOOT, css, tier_chip, portrait, ad_slot, with_article_ads, D, BOTS, ARTICLES, TIERS, slug, write, read"""
    D, BOTS, slug, write = ctx['D'], ctx['BOTS'], ctx['slug'], ctx['write']
    head, nav, FOOT, css = ctx['head'], ctx['nav'], ctx['FOOT'], ctx['css'] + BOT_CSS
    K, KCOL = D.get('K', {}), ctx['KCOL']
    vid = _vid_map(ctx['read'](os.path.join(SITE, 'index.html')))
    rows = {}
    for r in D['S']:
        rows.setdefault(r[0], []).append(r)
    order = [slug(b[0]) for b in D['B']]
    meta = {slug(b[0]): b for b in D['B']}
    by_tier = {t: [i for i in order if BOTS[i]['tier'] == t] for t in ctx['TIERS']}

    for n, bid in enumerate(order):
        b, raw = BOTS[bid], meta[bid]
        name, faction = b['name'], raw[5]
        unrel = len(raw) > 8 and raw[8]
        note = raw[7]
        chips = [f'<li>{esc(b["rarity"])}</li>', f'<li>{esc(b["trait"])}</li>', f'<li>{esc(b["cls"])}</li>', f'<li>{esc(faction)}</li>']
        if unrel:
            chips.append('<li class="u">Unreleased · soft launch only</li>')
        body = []
        if note:
            body.append(f'<p class="note"><b>Note from ChronoMirage:</b> {esc(note)}</p>')
        if bid in vid:
            v = vid[bid]
            art = f' · <a href="/articles/{v[2]}/">Read the guide</a>' if len(v) > 2 and v[2] else ''
            body.append(f'<p>📺 <a href="https://www.youtube.com/watch?v={esc(v[0])}" target="_blank" rel="noopener">'
                        f'Watch the spotlight video for {esc(name)}</a>{art}</p>')
        body.append(f'<h2 id="skills">Skills</h2>\n<p>Every skill by level, with the star that unlocks each level.</p>\n{_skills_html(rows.get(name, []), lambda sk: _kw(D.get('E', {}).get(name + '|' + sk, []), K, KCOL))}')
        sc = D['SC'].get(name)
        if sc:
            ec = D.get('EC', {}).get(name, [])
            eff = ''.join(f'<li><b>Lv.{lv}</b><span>{esc(e)}.{_kw([[k, 1] for k, idx in ec if j in idx], K, KCOL)}</span></li>'
                          for j, (lv, e) in enumerate(zip([1, 10, 20, 30], sc['e'])))
            body.append(f'<h2 id="supercharge">Supercharge</h2>\n<p class="stats">At Charge Lv.40: Health +{esc(sc["hp"])}, '
                        f'Attack +{esc(sc["atk"])}, Defense +{esc(sc["def"])}, {esc(sc["stat"])} +{esc(sc["val"])}. '
                        f'See what each level costs in <a href="/articles/supercharge-costs/">Supercharge Costs</a>.</p>\n'
                        f'<ul class="lvl">{eff}</ul>')
        elif b['rarity'] == 'Epic':
            body.append('<h2 id="supercharge">Supercharge and Talent</h2>\n<p>Epic bots have no Supercharge and no Talent.</p>')
        t = D['T'].get(name)
        if t:
            st = '; '.join(x.strip() for x in (t.get('st') or '').split(';') if x.strip())
            body.append(f'<h2 id="talent">Talent: {esc(t["sk"])}</h2>\n<ul class="lvl"><li><b>3/9</b><span>{esc(t.get("s3") or "Not recorded yet")}.</span></li>'
                        f'<li><b>9/9</b><span>{esc(t.get("s9") or "Not recorded yet")}.</span></li></ul>'
                        + (f'\n<p class="stats">Calibration bonuses at 9/9: {esc(st)}.</p>' if st else ''))
        own = [l for l in D.get('LK', []) if l[0] == name]
        mem = [l for l in D.get('LK', []) if name in l[1]]
        if own or mem:
            def lk_bot(n):
                i = slug(n)
                if i == bid:
                    return f'<span class="me">{esc(n)}</span>'
                img = f'<img src="/img/{i}.webp?v={ctx["imgv"](i)}" alt="" style="--rc:{ctx["RARC"][BOTS[i]["rarity"]]}">' if i in BOTS else ''
                return f'<a href="/bots/{i}/">{img}{esc(n)}</a>' if i in BOTS else esc(n)
            def lk_html(l):
                txt = esc(l[2]).replace('{', '<b>').replace('}', '</b>')
                return (f'<div class="lk"><div class="lkt">{lk_bot(l[0])} + {" + ".join(lk_bot(n) for n in l[1])}</div>'
                        f'<p>{txt}.</p>{_kw([[k, 1] for k in l[3]], K, KCOL)}</div>')
            h = (f'<h2 id="links">Links</h2>\n<p>The first bot starts the Link. Numbers are the effect at Link Power Lv.10 / 20 / 30, '
                 f'and all linked bots must fight in the same team.</p>')
            if own:
                h += f'<h3>Links {esc(name)} starts ({len(own)})</h3><div class="lks">' + ''.join(lk_html(l) for l in own) + '</div>'
            if mem:
                h += f'<h3>Links {esc(name)} is a member of ({len(mem)})</h3><div class="lks">' + ''.join(lk_html(l) for l in mem) + '</div>'
            body.append(h)
        arts = [a for a in ctx['ARTICLES'] if bid in a.get('bots', [])]
        if arts:
            body.append('<h2 id="articles">Articles</h2>\n<ul>' + ''.join(
                f'<li><a href="/articles/{a["slug"]}/">{esc(a["title"])}</a></li>' for a in arts) + '</ul>')
        mates = [i for i in by_tier[b['tier']] if i != bid]
        if mates:
            body.append(f'<h2 id="more">More {b["tier"]} tier bots</h2>\n<div class="botgrid">' + ''.join(
                f'<a href="/bots/{i}/">{ctx["portrait"](i, 110)}{esc(BOTS[i]["name"])}</a>' for i in mates) + '</div>')
        body_html = ctx['with_article_ads']('\n'.join(body))
        prev_, next_ = order[n - 1] if n else None, order[n + 1] if n + 1 < len(order) else None
        pn = '<nav class="pn" aria-label="More bots">'
        if prev_:
            pn += f'<a href="/bots/{prev_}/"><small>← Previous</small>{esc(BOTS[prev_]["name"])}</a>'
        if next_:
            pn += f'<a class="nx" href="/bots/{next_}/"><small>Next →</small>{esc(BOTS[next_]["name"])}</a>'
        pn += '</nav>'
        desc = (f'{name} in Transformers: Eternal War: {b["rarity"]} {b["trait"]} {b["cls"]} ({faction}). Every skill by level with the '
                f'star that unlocks it' + (', Supercharge and Talent' if sc else '') + f'. ChronoMirage tier: {b["tier"]}.')
        page = (head(f'{name}: Skills, Supercharge and Talent | Transformers: Eternal War', desc, css, 'article')
                + f'<body>\n{nav("db")}\n<div class="wrap">\n<article class="art">\n'
                + '<a class="back" id="back" href="/">← Bot Database</a>\n'
                + f'<header class="ah bh">{ctx["portrait"](bid, 120)}<div><h1>{esc(name)} {ctx["tier_chip"](b["tier"])}</h1>'
                + f'<ul class="chips">{"".join(chips)}</ul>'
                + '</div></header>\n'
                + f'<div class="body">\n{body_html}\n</div>\n{pn}\n</article>\n{FOOT}\n</div>\n{BACK_JS}</body>\n</html>\n')
        write(os.path.join(SITE, 'bots', bid, 'index.html'), page)

    # /bots/ itself: the Bot Database is the list of bots
    write(os.path.join(SITE, 'bots', 'index.html'),
          '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
          '<meta http-equiv="refresh" content="0;url=/"><link rel="canonical" href="/"><title>Bot Database</title>'
          '<script>location.replace("/")</script></head><body><a href="/">Bot Database</a></body></html>\n')

    # 404 page (wrangler.jsonc: not_found_handling "404-page")
    page = (head('Page not found | ChronoMirage', 'This page does not exist on tfew.guide.', css)
            + f'<body>\n{nav("")}\n<div class="wrap">\n<article class="art nf">\n<h1>404</h1>\n'
            + '<p>This page doesn\'t exist. It may have moved, or the link has a typo.</p>\n'
            + '<p><a href="/">Bot Database</a> · <a href="/tier-maker/#tiers">Tier Maker</a> · '
            + '<a href="/articles/">Articles</a></p>\n'
            + f'</article>\n{FOOT}\n</div>\n</body>\n</html>\n')
    write(os.path.join(SITE, '404.html'), page)


def sitemap(SITE, write):
    """sitemap.xml with every index.html page, and a Sitemap line in robots.txt. Run after every page is written."""
    today = datetime.date.today().isoformat()
    urls = []
    for root, dirs, files in os.walk(SITE):
        dirs.sort()
        if 'index.html' in files and 'name="robots" content="noindex"' not in open(os.path.join(root, 'index.html')).read():
            rel = os.path.relpath(root, SITE).replace(os.sep, '/')
            urls.append(SITE_URL + '/' + ('' if rel == '.' else rel + '/'))
    urls.sort(key=lambda u: (u.count('/'), u))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + ''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
    write(os.path.join(SITE, 'sitemap.xml'), xml)
    write(os.path.join(SITE, 'robots.txt'), f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
    return len(urls)
