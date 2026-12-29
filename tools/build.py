#!/usr/bin/env python3
"""Adds the Articles section and the Daily Checklist to the ChronoMirage site.

Input : SITE = a copy of the live site (download https://tfew.pages.dev: /, /tier-maker/, /articles/..., /daily/,
        /img/<id>.webp, favicon.ico, robots.txt)
        articles/<slug>.md next to this script (body only, no title) for new or changed articles; an article
        without a .md keeps the body of its page in SITE
        daily.html template next to this script (optional; without it the page in SITE is kept)
        The ARTICLES list below: add new articles at the top (newest first).
Usage : python3 build.py <SITE>   (needs: pip install markdown)
Output: written into SITE in place: articles/index.html, articles/<slug>/index.html, daily/index.html,
        patched nav in the two existing pages, _headers.
Re-running is safe.
"""
import html, json, os, re, sys
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import support_page
import lang_site
import bot_pages
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'site')
YT = 'https://www.youtube.com/@chronomirageYT'
# AdSense publisher id, e.g. 'ca-pub-1234567890123456'. None = no ad code and no ads.txt.
ADSENSE = 'ca-pub-6483284745609256'
# Manual ad units from AdSense (Ads > By ad unit). None = the slot stays hidden on the live site
# and shows as a placeholder only on the preview site. Example: {'slot': '1234567890'};
# in-feed units also need their layout key: {'slot': '...', 'key': '-fb+5w+4e-db+86'}.
AD_UNITS = {'display': None, 'inarticle': None, 'infeed': None}

# newest first; `yt` = YouTube video id when known (then the video is embedded)
ARTICLES = [
    dict(slug='haste-increases-attack-speed', kind='Test report', date='December 2026',
         title='Test Report: Haste Really Does Increase Attack Speed', h1='Test Report: Haste Really Does Increase <b>Attack Speed</b>',
         desc='Same team, same boss, +30 Haste from a Leg Core: both bots attacked about 15% faster. Ultimates, animations and cooldowns checked too.',
         bots=['thundercracker', 'skywarp'], img='/img/haste-card.webp'),
    dict(slug='supercharge-costs', kind='Reference', date='December 2026',
         title='Supercharge Costs: Pulse Cell, Stasis Unit and Cosmic Originite', h1='Supercharge <b>Costs</b>',
         desc='What every Supercharge level costs from Lv.1 to Lv.40, how much you need for each effect, with a calculator.',
         bots=[], img='/img/supercharge-costs.svg?v=2'),
    dict(slug='star-upgrade-costs', kind='Reference', date='December 2026',
         title='Star Upgrade Costs: Shards, Copies and UP Recruit Pity', h1='Star Upgrade <b>Costs</b>',
         desc='Shard costs for every star on Myth, Legendary and Epic bots, plus copies and UP Recruit pity, with a calculator.',
         bots=[], img='/img/star-costs.svg'),
    dict(slug='tier-list-december-2026', kind='Tier list', date='December 2026',
         title='Transformers: Eternal War Tier List (December 2026)', h1='Eternal War <b>Tier&nbsp;List</b>, December&nbsp;2026',
         desc='All 38 bots ranked from SS to D, with the reasoning behind every placement.',
         bots=['jetfire', 'grimlock', 'hook', 'optimus-prime'], yt='vtQ8nGE-sf8'),
    dict(slug='hound-guide', kind='Bot guide', date='December 2026',
         title='Hound Guide: RNG Is at the Mercy of You', h1='Hound Guide: <b>RNG Is at the Mercy of You</b>',
         desc='The Holo-Field, his Supercharge and Talent, and how he compares with Prowl.',
         bots=['hound'], yt='fYOiyTtqVX0'),
    dict(slug='mirage-chaos-explained', kind='Bot guide', date='December 2026',
         title='Is Mirage Good? Chaos Explained', h1='Is Mirage Good? <b>Chaos Explained</b>',
         desc='What Chaos really does, two test results, and why he wants Bumblebee without Jazz.',
         bots=['mirage'], yt='lGhXHJtsMnM'),
    dict(slug='dead-end-guide', kind='Bot guide', date='December 2026',
         title='Dead End Guide: Three Rules for Picking His Teammates', h1='Dead End Guide: <b>Three Rules for Picking His Teammates</b>',
         desc='No control Ultimates, cast often, cast at different times, and the bots that fit.',
         bots=['dead-end'], yt='8hdx0agNaow'),
    dict(slug='motormaster', kind='Bot guide', date='December 2026',
         title='I Severely Underestimated Motormaster', h1='I Severely Underestimated <b>Motormaster</b>',
         desc='The wrong skill description, why Vanguards matter, and what he becomes at high stars.',
         bots=['motormaster'], yt='Jc6JZeCQKGc'),
    dict(slug='prowl-guide', kind='Bot guide', date='December 2026',
         title='Prowl Guide: How Enemy Skills Fail 74% of the Time', h1='Prowl Guide: <b>How Enemy Skills Fail 74% of the Time</b>',
         desc='Battle Analysis, the 74% math, and how to get his first Ultimate out early.',
         bots=['prowl'], yt='wvkKBATSxPo'),
    dict(slug='swoop-guide', kind='Bot guide', date='December 2026',
         title='Swoop Guide: B Tier, Until 9/9 Talent', h1='Swoop Guide: <b>B Tier, Until 9/9 Talent</b>',
         desc='His skills, why he is B tier, and what he turns into with all 9 exclusive calibrators.',
         bots=['swoop'], yt='NqJrdPhauLk'),
    dict(slug='things-you-might-miss', kind='Tips', date='December 2026',
         title='Things You Might Miss in Eternal War', h1='Things You Might <b>Miss</b>',
         desc='The best event-shop deal, the two best Combat Cores, the full-stars trick for Warrior Trial, and what the December 2 update meant.',
         bots=['grimlock', 'optimus-prime', 'starscream', 'swoop'], yt='uj3uF_SR9ck'),
    dict(slug='optimus-prime-has-no-weakness', kind='Bot guide', date='November 2026',
         title='Optimus Prime Has No Weakness', h1='Optimus Prime Has <b>No Weakness</b>',
         desc="Why you can't burst him down or wear him down, and how to build him.",
         bots=['optimus-prime'], yt='Hd6S5dCCioY'),
    dict(slug='thundercracker-guide', kind='Bot guide', date='November 2026',
         title='Thundercracker Guide: The Best F2P Damage Dealer', h1='Thundercracker Guide: <b>The Best F2P Damage Dealer</b>',
         desc='How Time Bombs work, why he needs Optimus Prime and Hook, and what to build on him.',
         bots=['thundercracker'], yt='u2EgvoCCfOY'),
    dict(slug='how-to-counter-starscream', kind='Strategy', date='November 2026',
         title='How to Counter Starscream and Ratchet', h1='How to Counter <b>Starscream</b> and Ratchet',
         desc="Their control skills hit your highest-Attack bot. Make that your tank and your damage dealers are free.",
         bots=['starscream', 'ratchet'], yt='SAdbRYIATfk'),
]

TIERS = ['SS', 'S', 'A', 'B', 'C', 'D']
TIERC = {'SS': '#b57bff', 'S': '#ff4d5e', 'A': '#ff9a3c', 'B': '#ffe34d', 'C': '#b9ff3a', 'D': '#5fe6ff'}
RARC = {'Myth': '#ff4d5e', 'Legendary': '#ffc93d', 'Epic': '#b57bff'}
esc = html.escape
SHY = {'Thundercracker': 'Thunder&shy;cracker', 'Motormaster': 'Motor&shy;master', 'Bonecrusher': 'Bone&shy;crusher',
       'Trailbreaker': 'Trail&shy;breaker', 'Cliffjumper': 'Cliff&shy;jumper', 'Sunstreaker': 'Sun&shy;streaker'}


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def write(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)


# ---------- effect tags (glossary.json + effects.json) into the Bot Database data ----------
KCOL = {'control': '#ff9a3c', 'dot': '#ff6b6b', 'debuff': '#ff7ad9', 'buff': '#b9ff3a', 'sustain': '#4fd18b',
        'protect': '#4da3ff', 'energy': '#ffe34d', 'offense': '#ff4d5e', 'mech': '#c3cbe0'}
GLOSS = json.load(open(os.path.join(HERE, 'glossary.json')))
EFFECTS = json.load(open(os.path.join(HERE, 'effects.json')))


BOT_LINKS = json.load(open(os.path.join(HERE, 'links.json')))


def inject_effects():
    """D.K = keyword id -> [name, category, definition]; D.KC = categories; D.E / D.EC = tags per skill / Supercharge."""
    p = os.path.join(SITE, 'index.html')
    h = read(p)
    m = re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)', h, re.S)
    d = json.loads(m.group(2))
    d['KC'] = [[c, n] for c, n, _ in GLOSS['categories']]
    d['K'] = {slug(t['name']).strip('-'): [t['name'], t['cat'], t['def']] for t in GLOSS['terms']}
    d['E'] = EFFECTS['skills']
    d['EC'] = {b: [[k, ii] for k, ii in v.items()] for b, v in EFFECTS['supercharge'].items()}
    for k, tags in d['E'].items():
        for kw, _ in tags:
            assert kw in d['K'], kw
    d['LK'] = BOT_LINKS  # [initiator, [members], text with {Lv.10/20/30} values, [keyword ids]]
    for l in BOT_LINKS:
        assert all(k in d['K'] for k in l[3]), l
    js = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    write(p, h[:m.start(2)] + js + h[m.end(2):])


inject_effects()


# ---------- bots (from the Bot Database page already in the site) ----------
db = read(os.path.join(SITE, 'index.html'))
D = json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>', db, re.S).group(1))
import hashlib
def imgv(bid):
    try: return hashlib.md5(open(os.path.join(SITE, 'img', bid + '.webp'), 'rb').read()).hexdigest()[:8]
    except OSError: return '0'

BOTS = {slug(b[0]): dict(id=slug(b[0]), name=b[0], tier=b[1], trait=b[2], cls=b[3], rarity=b[4]) for b in D['B']}
# The December 2026 tier list article is a snapshot of the video: only the 38 bots ranked there.
DEC_TIER = {"Jetfire": "SS", "Grimlock": "SS", "Hook": "SS", "Optimus Prime": "SS", "Hound": "S", "Prowl": "S", "Dead End": "S", "Skywarp": "S", "Bluestreak": "S", "Mirage": "S", "Megatron": "S", "Soundwave": "S", "Ratchet": "S", "Wheeljack": "A", "Thundercracker": "A", "First Aid": "A", "Starscream": "A", "Ironhide": "A", "Motormaster": "A", "Wildrider": "A", "Jazz": "A", "Bumblebee": "A", "Drag Strip": "B", "Sludge": "B", "Trailbreaker": "B", "Cliffjumper": "B", "Swoop": "B", "Snarl": "B", "Huffer": "B", "Shrapnel": "C", "Bonecrusher": "C", "Long Haul": "C", "Breakdown": "C", "Mixmaster": "D", "Scavenger": "D", "Sunstreaker": "D", "Scrapper": "D", "Sideswipe": "D"}  # tiers as ranked in the December 2026 video (frozen 2026-12-21)
DEC_TIER_LIST = [slug(n) for n in DEC_TIER]
for a in ARTICLES:
    for b in a['bots']:
        assert b in BOTS and os.path.exists(os.path.join(SITE, 'img', b + '.webp')), b

# ---------- shared pieces ----------
LINKS = [('/', 'db', 'Bot Database', 'Bot DB'), ('/support-units/', 'su', 'Support Units', 'Support'), ('/tier-maker/#tiers', 'tl', 'Tier Maker', 'Tier Maker'),
         ('/tier-maker/#team', 'tm', 'Team Builder', 'Team Builder'),
         ('/articles/', 'ar', 'Articles', 'Articles'), ('/daily/', 'dc', 'Daily Checklist', 'Dailies')]


def nav_links(cur):
    out = []
    for href, key, label, short in LINKS:
        dm = f' data-m="{key}"' if key in ('db', 'tl', 'tm') else ''
        ac = ' aria-current="page"' if key == cur else ''
        lab = label if label == short else f'<span class="lf">{label}</span><span class="ls">{short}</span>'
        out.append(f'<a href="{href}"{dm}{ac}>{lab}</a>')
    return ''.join(out)


def nav(cur):
    return ('<nav class="site" aria-label="Site"><div class="in"><div class="brand">'
            '<a class="bt1" href="/">Transformers: <b>Eternal War</b></a>'
            f'<a class="cm" href="{YT}" target="_blank" rel="noopener"><img src="/img/chronomirage.jpg" width="22" height="22" alt="">by <span>ChronoMirage</span></a></div>'
            f'<div class="nl">{nav_links(cur)}</div>'
            f'<a class="yt" href="{YT}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true">'
            '<rect x="1" y="4" width="22" height="16" rx="5" fill="#fff"/><path d="M10 8.5v7l6-3.5z" fill="#e62117"/></svg>'
            '<span class="lbl">YouTube</span></a></div></nav>')


NAV_WRAP = '@media(max-width:760px){.nl{flex-wrap:wrap;overflow:visible;row-gap:2px}}'
NAV2 = ('/*nav2*/.site .in{padding-top:9px;padding-bottom:9px}.site .brand{display:flex;flex-direction:column;align-items:flex-start;gap:6px;font:inherit;white-space:normal;flex:none}'
        '.site .bt1{font:italic 900 22px/1 Montserrat,sans-serif;color:#eef3ff;text-decoration:none;letter-spacing:-.01em;white-space:nowrap}'
        '.site .bt1 b{color:#ffe34d;font-weight:900}'
        '.site .cm{display:inline-flex;align-items:center;gap:7px;color:#a9b9dc;text-decoration:none;font:700 12.5px/1 Montserrat,sans-serif}'
        '.site .cm img{width:22px;height:22px;border-radius:50%;border:1.5px solid #5fe6ff;box-sizing:border-box;display:block}'
        '.site .cm span{color:#5fe6ff}.site .cm:hover span{text-decoration:underline}'
        '.site .bt1:focus-visible,.site .cm:focus-visible{outline:3px solid #ffe34d;outline-offset:2px}'
        '@media(max-width:1180px){.site .bt1{font-size:19px}}'
        '@media(max-width:760px){.site .brand{flex:1}.site .bt1{font-size:19px;white-space:normal;line-height:1.1}}')
FAN = ' Fan site, not affiliated with Hasbro or the game\'s publisher.'
NAV_CSS = """
.site{position:relative;z-index:6;border-bottom:1.5px solid #2a3558;background:rgba(9,10,12,.92)}
.site .in{max-width:1400px;margin:0 auto;padding:0 max(3vw,16px);display:flex;align-items:center;gap:6px 22px;min-height:62px}
.brand{font:italic 900 21px/1 Montserrat,sans-serif;color:#eef3ff;text-decoration:none;letter-spacing:-.01em;white-space:nowrap}
.brand small{display:block;font:800 10.5px/1.3 Montserrat,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#5fe6ff;font-style:normal;margin-top:3px}
.nl{display:flex;gap:4px;flex:1;overflow-x:auto;scrollbar-width:none}
.nl a{color:#a3b0cf;text-decoration:none;font:800 14px Montserrat,sans-serif;padding:9px 13px;border-radius:10px;white-space:nowrap}
.nl a:hover{color:#eef3ff;background:rgba(95,230,255,.09)}
.nl a[aria-current=page]{color:#06122e;background:#5fe6ff}
.nl a:focus-visible,.brand:focus-visible,.site .yt:focus-visible{outline:3px solid #ffe34d;outline-offset:2px}
.site .yt{height:40px;padding:0 14px 0 10px;font:800 13.5px Montserrat,sans-serif;border-radius:10px;display:inline-flex;align-items:center;gap:8px;background:#e62117;color:#fff;text-decoration:none;white-space:nowrap;flex:none}
.site .yt:hover{background:#ff2a1f}
.site .yt svg{width:22px;height:22px}
@media(max-width:760px){.site .in{flex-wrap:wrap;padding-top:10px;padding-bottom:8px;gap:8px 12px}.nl{order:3;flex-basis:100%;margin:0 -4px}.brand{flex:1}.site .yt .lbl{display:none}.site .yt{padding:0 9px}}
""" + NAV_WRAP + NAV2

BASE_CSS = """
:root{color-scheme:dark;--deep:#111214;--plate:#12172a;--plate2:#171d35;--line:#2a3558;--ink:#eaf2ff;--soft:#a9b9dc;--cyan:#5fe6ff;--lime:#b9ff3a;--yel:#ffe34d;--red:#ff4d5e}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%}
body{margin:0;color:var(--ink);font:500 16px/1.55 Montserrat,system-ui,sans-serif;overflow-x:clip;background:var(--deep)}
body::before{content:"";position:fixed;inset:0;pointer-events:none;background-image:linear-gradient(rgba(95,230,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(95,230,255,.035) 1px,transparent 1px);background-size:60px 60px}
a{color:var(--cyan);font-weight:700}
:focus-visible{outline:3px solid var(--yel);outline-offset:2px}
.wrap{position:relative;max-width:1400px;margin:0 auto;padding:0 max(3vw,16px)}
h1{font:italic 900 clamp(28px,4.2vw,46px)/1.08 Montserrat,sans-serif;letter-spacing:-.02em;margin:0;text-wrap:balance}
h1 b{color:var(--yel)}
.sub{color:var(--soft);margin:10px 0 0;font-size:15px;max-width:70ch}
footer{color:var(--soft);font-size:13px;padding:34px 0 30px}
.tier{display:inline-grid;place-items:center;min-width:30px;height:24px;padding:0 7px;border-radius:7px;background:var(--c);color:#0b0e17;font:italic 900 14px/1 Montserrat,sans-serif;vertical-align:middle}
.pt{border-radius:12px;border:2.5px solid var(--rc);background:#0b1024;display:block;object-fit:cover}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
"""

ART_CSS = """
.art{max-width:860px;margin:0 auto;padding:26px 0 0}
.crumb{font:800 12.5px Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--soft)}
.crumb a{color:var(--cyan);text-decoration:none}
.ah{display:flex;gap:22px;align-items:center;margin:16px 0 0}
.hero{display:flex;gap:8px;flex:none}
.by{color:var(--soft);font-size:14.5px;margin:12px 0 0}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin:24px 0 0;padding:0;list-style:none}
.toc a{display:inline-flex;align-items:center;min-height:36px;padding:0 13px;border:1.5px solid var(--line);border-radius:18px;color:var(--ink);text-decoration:none;font:700 13.5px Montserrat,sans-serif}
.toc a:hover{border-color:var(--cyan);color:var(--cyan)}
.body{margin:22px 0 0;padding:clamp(18px,3.4vw,38px);background:var(--plate);border:1.5px solid var(--line);border-radius:16px;font-size:17px;line-height:1.72}
.body>:first-child{margin-top:0}.body>:last-child{margin-bottom:0}
.body p{margin:0 0 1.05em}
.body figure{margin:1.5em 0}
.body figure img{display:block;max-width:100%;height:auto;border-radius:12px;border:1.5px solid var(--line)}
.body figcaption{color:var(--soft);font-size:14.5px;line-height:1.5;margin:8px 0 0}
.body>p:first-child{font-size:18.5px;color:#f4f8ff}
.body h2{font:italic 900 clamp(23px,3vw,30px)/1.15 Montserrat,sans-serif;color:var(--yel);margin:1.9em 0 .6em;padding-top:.9em;border-top:1.5px solid var(--line);text-wrap:balance;scroll-margin-top:14px}
.body h3{font:800 20px/1.25 Montserrat,sans-serif;color:var(--cyan);margin:1.7em 0 .5em;scroll-margin-top:14px}
.body strong{color:#fff;font-weight:800}
.body em{color:var(--soft)}
.body ul,.body ol{margin:0 0 1.05em;padding-left:1.35em}
.body li{margin:.35em 0}
.body li::marker{color:var(--cyan);font-weight:800}
.tw{overflow-x:auto;margin:0 0 1.2em;border:1.5px solid var(--line);border-radius:12px}
.body table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;min-width:480px}
.body th{text-align:left;font:800 12.5px Montserrat,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--cyan);background:#0c1124;padding:11px 14px}
.body td{padding:11px 14px;border-top:1px solid var(--line);vertical-align:top}
.body td:first-child{font-weight:800;color:#fff;white-space:nowrap}
.formula{font:800 clamp(18px,2.6vw,24px)/1.4 Montserrat,sans-serif;color:var(--lime);text-align:center;background:#0c1124;border:1.5px solid var(--line);border-radius:12px;padding:16px 12px;font-variant-numeric:tabular-nums}
.watch{margin:22px 0 0;display:flex;align-items:center;gap:16px;flex-wrap:wrap;padding:18px 22px;border:1.5px solid var(--line);border-radius:16px;background:var(--plate2)}
.watch p{margin:0;flex:1 1 260px;color:var(--soft)}
.watch p b{color:var(--ink);display:block;font-weight:800;font-size:17px}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;border-radius:11px;background:#e62117;color:#fff;font:800 14.5px Montserrat,sans-serif;text-decoration:none;white-space:nowrap}
.btn:hover{background:#ff2a1f}
.btn.alt{background:transparent;border:1.5px solid var(--cyan);color:var(--cyan)}
.btn.alt:hover{background:rgba(95,230,255,.1)}
.video{margin:22px 0 0;aspect-ratio:16/9;border-radius:16px;overflow:hidden;border:1.5px solid var(--line);background:#000}
.video iframe{width:100%;height:100%;border:0;display:block}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:22px 0 0}
.pn a{display:block;padding:14px 18px;border:1.5px solid var(--line);border-radius:14px;background:var(--plate);text-decoration:none;color:var(--ink);font-weight:700;line-height:1.35}
.pn a:hover{border-color:var(--cyan)}
.pn small{display:block;font:800 11.5px Montserrat,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--cyan);margin-bottom:4px}
.pn .nx{text-align:right;grid-column:2}
/* tier board */
.tb{border:1.5px solid var(--line);border-radius:14px;overflow:hidden;margin:0 0 1.2em;background:#0c1124}
.trw{display:flex;border-top:1.5px solid var(--line)}
.trw:first-child{border-top:0}
.tl{flex:none;width:64px;display:grid;place-items:center;background:var(--c);color:#0b0e17;font:italic 900 26px/1 Montserrat,sans-serif}
.ti{display:flex;flex-wrap:wrap;gap:8px;padding:10px}
.bt{width:78px;text-decoration:none;color:var(--ink);font:700 11px/1.2 Montserrat,sans-serif;text-align:center;border-radius:12px;overflow-wrap:anywhere}
.bt img{width:78px;height:78px;margin-bottom:4px}
.bt:hover img{box-shadow:0 0 0 3px rgba(95,230,255,.5)}
.body h3.bh{display:flex;align-items:center;gap:12px;flex-wrap:wrap;color:var(--ink);font-size:21px;margin-top:1.9em}
.bh .ps{display:flex;gap:6px}
.bh img{width:52px;height:52px;border-radius:10px;border-width:2px}
.bh .note{font:700 13.5px Montserrat,sans-serif;color:var(--soft)}
.bh .dbl{margin-left:auto;font:800 12.5px Montserrat,sans-serif;text-decoration:none;white-space:nowrap}
@media(max-width:640px){.ah{flex-direction:column;align-items:flex-start;gap:14px}.body{font-size:16.5px;border-radius:14px;margin-left:-6px;margin-right:-6px}.tl{width:46px;font-size:21px}.body>p:first-child{font-size:17.5px}.bt{width:60px;font-size:9.5px}.bt img{width:60px;height:60px}.pn{grid-template-columns:1fr}.pn .nx{grid-column:1;text-align:left}.bh .dbl{margin-left:0}}
"""

IDX_CSS = """
.top{padding:28px 0 6px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin:22px 0 0}
.ac{display:flex;flex-direction:column;border:1.5px solid var(--line);border-radius:16px;background:var(--plate);text-decoration:none;color:var(--ink);overflow:hidden;transition:border-color .12s,transform .12s}
.ac:hover{border-color:var(--cyan);transform:translateY(-2px)}
.th{aspect-ratio:16/9;background:#05080f;border-bottom:1.5px solid var(--line)}
.th img{width:100%;height:100%;object-fit:cover;display:block}
.th.pics{display:flex;align-items:center;justify-content:center;gap:8px}
.th.pics img{width:84px;height:84px}
.tx{padding:14px 16px 18px}
.ac h2{font:800 18px/1.25 Montserrat,sans-serif;margin:7px 0 6px;color:#fff;text-wrap:balance}
.ac p{margin:0;color:var(--soft);font-size:14px;line-height:1.5}
@media(max-width:520px){.grid{grid-template-columns:1fr}}
.kind{font:800 11.5px Montserrat,sans-serif;letter-spacing:.11em;text-transform:uppercase;color:var(--cyan);display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.kind .d{color:var(--soft);letter-spacing:.04em;text-transform:none;font-weight:700}
"""

FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
        '<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,500;0,700;0,800;1,800;1,900&display=swap" rel="stylesheet">')


def head(title, desc, css, typ='website'):
    t, d = esc(title), esc(desc)
    return (f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{t}</title>\n'
            f'<meta name="description" content="{d}">\n<meta property="og:title" content="{t}">\n'
            f'<meta property="og:description" content="{d}">\n<meta property="og:type" content="{typ}">\n'
            f'<meta name="theme-color" content="#111214">\n<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png">\n{FONT}\n'
            f'<style>{css}</style>\n</head>\n')


FOOT = (f'<footer>Made by <a href="{YT}" target="_blank" rel="noopener">ChronoMirage</a> on YouTube. '
        'Guides, tier lists and team builds for Transformers: Eternal War.' + FAN + '</footer>')


def portrait(bid, size, cls='pt'):
    b = BOTS[bid]
    return (f'<img class="{cls}" src="/img/{bid}.webp?v={imgv(bid)}" width="{size}" height="{size}" alt="{esc(b["name"])}" '
            f'loading="lazy" style="--rc:{RARC[b["rarity"]]}">')


def tier_chip(t):
    return f'<span class="tier" style="--c:{TIERC[t]}">{t}</span>'


# ---------- markdown -> html ----------
def md_to_html(text):
    m = markdown.Markdown(extensions=['tables', 'toc', 'sane_lists'])
    h = m.convert(text)
    h = re.sub(r'<table(\s[^>]*)?>', lambda m: '<div class="tw">' + m.group(0), h).replace('</table>', '</table></div>')
    return h


def tier_board(anchors):
    rows = []
    for t in TIERS:
        tiles = []
        for b in (BOTS[i] for i in DEC_TIER_LIST):
            if DEC_TIER[b['name']] != t:
                continue
            tiles.append(f'<a class="bt" href="#{anchors.get(b["id"], "how-i-rank")}">{portrait(b["id"], 74)}{SHY.get(b["name"], esc(b["name"]))}</a>')
        rows.append(f'<div class="trw"><div class="tl" style="--c:{TIERC[t]}">{t}</div><div class="ti">{"".join(tiles)}</div></div>')
    return '<div class="tb" role="group" aria-label="Tier list">' + ''.join(rows) + '</div>'


def tier_list_body(h):
    """Bot headings 'Name: X tier[, note]' get a portrait, a tier chip and a database link."""
    anchors = {}

    def bot_h3(m):
        text = re.sub(r'<[^>]+>', '', m.group(2))
        mm = re.match(r'(.+?): (SS|S|A|B|C|D) tier(?:, (.+))?$', text)
        if not mm:
            return m.group(0)
        names, t, note = mm.group(1), mm.group(2), mm.group(3)
        ids = [slug(n) for n in re.split(r', | and ', names)]
        assert all(i in BOTS for i in ids), names
        assert all(DEC_TIER[BOTS[i]['name']] == t for i in ids), (names, t)
        hid = '-'.join(ids) if len(ids) > 1 else ids[0]
        for i in ids:
            anchors[i] = hid
        ps = ''.join(portrait(i, 52) for i in ids)
        dbl = f'<a class="dbl" href="/#{ids[0]}">Skills in the database →</a>' if len(ids) == 1 else ''
        nt = f'<span class="note">{esc(note)}</span>' if note else ''
        return f'<h3 class="bh" id="{hid}"><span class="ps">{ps}</span>{esc(names)} {tier_chip(t)}{nt}{dbl}</h3>'

    h = re.sub(r'<h3 id="([^"]+)">(.*?)</h3>', bot_h3, h)
    assert '[[TIERBOARD]]' in h
    h = h.replace('<p>[[TIERBOARD]]</p>', tier_board(anchors))
    assert len(anchors) >= 30, len(anchors)
    return h


def article_page(i, a):
    src = os.path.join(HERE, 'articles', a['slug'] + '.md')
    if os.path.exists(src):
        body = md_to_html(read(src))
        if a['kind'] == 'Tier list':
            body = tier_list_body(body)
    else:  # no markdown here: keep the body of the page already in the site
        old = read(os.path.join(SITE, 'articles', a['slug'], 'index.html'))
        body = re.search(r'<!--body-->\n(.*?)\n<!--/body-->', old, re.S).group(1)
        body = re.sub(r'\n?<div class="adslot"[^>]*></div>\n?', '\n', body).strip('\n')
    assert '[Clip' not in body and '[Screenshot' not in body and '[[' not in body, a['slug']
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    body_ads = with_article_ads(body)
    toc_html = '<ul class="toc" aria-label="On this page">' + ''.join(f'<li><a href="#{i_}">{t}</a></li>' for i_, t in toc) + '</ul>'
    if a['kind'] == 'Tier list':
        hero = ''
        by = 'By ChronoMirage · Make your own with the <a href="/tier-maker/#tiers">Tier Maker</a>'
    elif a['kind'] in ('Tips', 'Reference'):
        hero = ''
        by = 'By ChronoMirage · Bot details in the <a href="/">Bot Database</a>'
    elif a['kind'] == 'Test report':
        hero = '<div class="hero">' + ''.join(portrait(b, 96) for b in a['bots']) + '</div>'
        by = 'By ChronoMirage · Bot details in the <a href="/">Bot Database</a>'
    else:
        b = BOTS[a['bots'][0]]
        hero = f'<div class="hero">{portrait(b["id"], 112)}</div>'
        by = (f'By ChronoMirage · {tier_chip(b["tier"])} {esc(b["rarity"])} · {esc(b["cls"])} · {esc(b["trait"])} · '
              f'<a href="/#{b["id"]}">{esc(b["name"])} in the Bot Database</a>')
    if a.get('yt'):
        video = (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{a["yt"]}" title="{esc(a["title"])}" '
                 'loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>')
        watch = ''
    elif a['kind'] in ('Reference', 'Test report'):
        video = watch = ''
    else:
        video = ''
        watch = (f'<aside class="watch"><p><b>Prefer to watch?</b>This article is the written version of a ChronoMirage video.</p>'
                 f'<a class="btn" href="{YT}" target="_blank" rel="noopener">Watch on YouTube</a></aside>')
    newer = ARTICLES[i - 1] if i > 0 else None
    older = ARTICLES[i + 1] if i + 1 < len(ARTICLES) else None
    pn = '<nav class="pn" aria-label="More articles">'
    if older:
        pn += f'<a href="/articles/{older["slug"]}/"><small>← Older</small>{esc(older["title"])}</a>'
    if newer:
        pn += f'<a class="nx" href="/articles/{newer["slug"]}/"><small>Newer →</small>{esc(newer["title"])}</a>'
    pn += '</nav>'
    page = (head(f'{a["title"]} | ChronoMirage', a['desc'], BASE_CSS + NAV_CSS + ART_CSS, 'article')
            + f'<body>\n{nav("ar")}\n<div class="wrap">\n<article class="art">\n'
            + f'<p class="crumb"><a href="/articles/">Articles</a> / {esc(a["kind"])} / {esc(a["date"])}</p>\n'
            + f'<header class="ah">{hero}<div><h1>{a["h1"]}</h1><p class="by">{by}</p></div></header>\n'
            + video + toc_html + f'\n<div class="body">\n<!--body-->\n{body_ads}\n<!--/body-->\n</div>\n' + watch + pn
            + f'\n</article>\n{FOOT}\n</div>\n</body>\n</html>\n')
    write(os.path.join(SITE, 'articles', a['slug'], 'index.html'), page)


def index_page():
    cards = []
    for a in ARTICLES:
        one = len(a['bots']) == 1
        chip = tier_chip(BOTS[a['bots'][0]]['tier']) if one else ''
        if a.get('img'):
            pic = f'<div class="th"><img src="{a["img"]}" width="320" height="180" alt="" loading="lazy"></div>'
        elif a.get('yt'):
            pic = (f'<div class="th"><img src="https://i.ytimg.com/vi/{a["yt"]}/mqdefault.jpg" width="320" height="180" '
                   f'alt="" loading="lazy"></div>')
        else:
            pic = '<div class="th pics">' + ''.join(portrait(b, 84) for b in a['bots'][:4]) + '</div>'
        cards.append(f'<a class="ac" href="/articles/{a["slug"]}/">{pic}<div class="tx">'
                     f'<span class="kind">{esc(a["kind"])} {chip}<span class="d">{esc(a["date"])}</span></span>'
                     f'<h2>{esc(a["title"])}</h2><p>{esc(a["desc"])}</p></div></a>')
    desc = 'Bot guides, tier lists and test reports for Transformers: Eternal War, written from the ChronoMirage videos.'
    page = (head('Transformers: Eternal War Guides and Articles | ChronoMirage', desc, BASE_CSS + NAV_CSS + IDX_CSS)
            + f'<body>\n{nav("ar")}\n<div class="wrap">\n<header class="top"><h1>Eternal War <b>Articles</b></h1>'
            + f'<p class="sub">{desc} Skills for every bot are in the <a href="/">Bot Database</a>.</p></header>\n'
            + f'<main class="grid">\n' + '\n'.join(cards[:4] + [ad_slot('articles-list')] + cards[4:]) + f'\n</main>\n{FOOT}\n</div>\n</body>\n</html>\n')
    write(os.path.join(SITE, 'articles', 'index.html'), page)


def daily_page():
    if not os.path.exists(os.path.join(HERE, 'daily.html')):  # no template here: keep the page already in the site
        return patch_existing('daily/index.html', 'dc')
    t = read(os.path.join(HERE, 'daily.html'))
    desc = 'A daily checklist for Transformers: Eternal War that clears itself at each reset, with live countdowns in your local time.'
    t = t.replace('__HEAD__', head('Eternal War Daily Checklist | ChronoMirage', desc, BASE_CSS + NAV_CSS + '__CSS__'))
    css = re.search(r'<style id="page">(.*?)</style>', t, re.S).group(1)
    t = re.sub(r'<style id="page">.*?</style>\n?', '', t, flags=re.S).replace('__CSS__', css)
    t = t.replace('__NAV__', nav('dc')).replace('__FOOT__', FOOT)
    assert '__' not in re.sub(r'<script>.*?</script>', '', t, flags=re.S), 'placeholder left'
    write(os.path.join(SITE, 'daily', 'index.html'), t)


def patch_existing(path, cur):
    p = os.path.join(SITE, path)
    h = read(p)
    h, n = re.subn(r'<nav class="site".*?</nav>', lambda m: nav(cur), h, count=1, flags=re.S)
    assert n == 1, path
    if NAV_WRAP not in h:
        h = h.replace('</style>', NAV_WRAP + '\n</style>', 1)
    if '/*nav2*/' not in h:
        h = h.replace('</style>', NAV2 + '\n</style>', 1)
    if 'not affiliated' not in h:
        h, n = re.subn(r'(<footer>.*?)(</footer>)', lambda m: m.group(1) + FAN + m.group(2), h, count=1, flags=re.S)
        assert n == 1, path
    write(p, h)


INFO = [dict(slug='about', title='About tfew.guide', h1='About <b>tfew.guide</b>',
              desc='Who makes tfew.guide, what it covers and where the information comes from.'),
         dict(slug='privacy', title='Privacy Policy', h1='Privacy <b>Policy</b>',
              desc='What tfew.guide collects, cookies used by advertising, YouTube and hosting, and your choices.')]


def info_page(pg):
    body = md_to_html(read(os.path.join(HERE, 'pages', pg['slug'] + '.md')))
    page = (head(f'{pg["title"]} | ChronoMirage', pg['desc'], BASE_CSS + NAV_CSS + ART_CSS)
            + f'<body>\n{nav("")}\n<div class="wrap">\n<article class="art">\n'
            + f'<header class="ah"><div><h1>{pg["h1"]}</h1></div></header>\n'
            + f'<div class="body">\n{body}\n</div>\n</article>\n{FOOT}\n</div>\n</body>\n</html>\n')
    write(os.path.join(SITE, pg['slug'], 'index.html'), page)


# Page width (author, 2026-12-25): narrower pages, more room at the sides (fits phones' habits, and side ads later)
SITE_URL = 'https://tfew.guide'
PAGE_W = 1120
PAGEW = (f'/*pagew*/.wrap,.site .in{{max-width:{PAGE_W}px!important}}'
         '.site .lf{display:none!important}.site .ls{display:inline!important}.site .nl{gap:2px}.site .nl a{padding:9px 10px}'
         '@media(min-width:1280px){#v-tm:not([hidden]){grid-template-columns:220px minmax(0,1fr) 380px!important}'
         '#v-tm{--s:118px}#v-tm.multi{--s:108px}#v-tm .poolbox{display:flex!important;flex-wrap:wrap;gap:8px;align-content:flex-start;align-items:flex-start}#v-tm .poolbox .tile{width:calc((100% - 24px) / 4);height:auto;aspect-ratio:1;flex:none}#v-tm .sum .big b{font-size:26px!important}}/*/pagew*/')
FOOT_LINKS = ' <span class="fl"><a href="/glossary/">Glossary</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy Policy</a></span>'
FOOT_CSS = '<style>/*foot*/footer .fl{display:inline-block;margin-left:6px;white-space:nowrap}</style>'

NAV3 = ('/*nav3*/.site .ls{display:none}'
        '@media(max-width:1180px){.site .lf{display:none}.site .ls{display:inline}.site .nl{gap:2px}.site .nl a{padding:9px 9px}}'
        '@media(min-width:601px) and (max-width:900px){.site .in{column-gap:12px}.site .nl a{font-size:12.5px;padding:9px 6px}.site .yt .lbl{display:none}}'
        '@media(max-width:600px){'
        '.site .in{flex-wrap:wrap;align-items:center;gap:8px 10px;padding:8px 12px 6px}'
        '.site .brand{flex-direction:row;align-items:center;gap:8px;flex:1 1 0;min-width:0}'
        '.site .cm{order:-1;gap:0;font-size:0;flex:none}.site .cm span{display:none}.site .cm img{width:26px;height:26px;margin:0}'
        '.site .bt1{font-size:17px}'
        '.site .yt{order:2;flex:none;height:34px;padding:0 10px}'
        '.site .nl{order:3;flex:1 1 100%;flex-wrap:nowrap;justify-content:space-between;gap:0;overflow:visible;margin:0 -4px}'
        '.site .nl a{font-size:clamp(9.5px,2.85vw,12.5px);padding:7px 3px;border-radius:8px;flex:none}'
        '.site .lf{display:none}.site .ls{display:inline}'
        '}/*/nav3*/')


def ad_slot(name, kind='display'):
    """An ad position. Filled in the browser by the TFAD script (see finish_all)."""
    return f'<div class="adslot" data-ad="{name}" data-kind="{kind}"></div>'


def with_article_ads(body):
    """Ad after the intro, one in the middle of the article, one at the end."""
    hs = [m.start() for m in re.finditer(r'<h2[ >]', body)]
    out = body
    if len(hs) >= 3:
        mid = hs[len(hs) // 2]
        out = out[:mid] + ad_slot('article-mid', 'inarticle') + '\n' + out[mid:]
    if hs and hs[0] > 0:
        out = out[:hs[0]] + ad_slot('article-top') + '\n' + out[hs[0]:]
    return out + '\n' + ad_slot('article-end')


AD_CSS = ('/*ads*/.adslot{display:none;margin:32px 0;clear:both}.adslot.show,.adslot.live{display:block}'
          '.adl{display:block;text-align:center;font:700 10.5px/1 Montserrat,system-ui,sans-serif;letter-spacing:.14em;'
          'text-transform:uppercase;color:#7f8aa8;margin:0 0 8px}'
          '.adbox{border:1.5px solid #283257;border-radius:14px;background:rgba(5,8,18,.45);padding:10px;min-height:250px;overflow:hidden}'
          '.adph{display:grid;place-items:center;align-content:center;gap:6px;min-height:250px;border:1.5px dashed #3a4670;'
          'border-radius:14px;background:rgba(5,8,18,.45);color:#8f9bb8;font:800 15px Montserrat,system-ui,sans-serif}'
          '.adph small{font:600 12px system-ui,sans-serif;color:#6f7a96}'
          '.adslot[data-ad=articles-list] .adph,.adslot[data-ad=articles-list] .adbox{min-height:140px}'
          '.grid>.adslot{grid-column:1/-1;margin:4px 0}'
          '.dos .adslot{margin:22px 0 6px}/*/ads*/')


def ad_js():
    units = json.dumps({k: v for k, v in AD_UNITS.items() if v})
    return ('<script>/*tfad*/(function(){var U=' + units + ',C=' + json.dumps(ADSENSE or '') + ';'
            'var pv=/^preview-/.test(location.hostname)||/[?&]adpreview/.test(location.search)||location.hostname==="localhost";'
            'function fill(r){(r||document).querySelectorAll(".adslot:not([data-done])").forEach(function(s){s.setAttribute("data-done","1");'
            'var k=s.getAttribute("data-kind"),u=U[k];'
            'if(u&&C){var a=k==="inarticle"?\' data-ad-layout="in-article" data-ad-format="fluid"\':k==="infeed"?\' data-ad-format="fluid" data-ad-layout-key="\'+u.key+\'"\':\' data-ad-format="auto" data-full-width-responsive="true"\';'
            's.innerHTML=\'<span class="adl">Advertisement</span><div class="adbox"><ins class="adsbygoogle" style="display:block\'+(k==="inarticle"?";text-align:center":"")+\'" data-ad-client="\'+C+\'" data-ad-slot="\'+u.slot+\'"\'+a+\'></ins></div>\';'
            's.classList.add("live");try{(window.adsbygoogle=window.adsbygoogle||[]).push({})}catch(e){}}'
            'else if(pv){s.innerHTML=\'<span class="adl">Advertisement</span><div class="adph">Ad slot<small>\'+s.getAttribute("data-ad")+\'</small></div>\';s.classList.add("show")}})}'
            'window.TFAD={html:function(n,k){return \'<div class="adslot" data-ad="\'+n+\'" data-kind="\'+(k||"display")+\'"></div>\'},fill:fill};'
            'if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",function(){fill()});else fill()})();/*/tfad*/</script>')


GL_CSS = """
.gl{max-width:1100px;margin:0 auto;padding:26px 0 0}
.gl .sub a{color:var(--cyan)}
.gtools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:22px 0 0}
.gsearch{flex:1 1 280px;display:flex;align-items:center;gap:8px;height:46px;padding:0 14px;border:1.5px solid var(--line);border-radius:14px;background:var(--plate)}
.gsearch svg{width:18px;height:18px;stroke:var(--soft);flex:none}
.gsearch input{flex:1;background:transparent;border:0;color:var(--ink);font:600 15px Montserrat,sans-serif;outline:0}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 0}
.jump a{display:inline-flex;align-items:center;gap:6px;height:32px;padding:0 12px;border-radius:16px;border:1.5px solid var(--line);color:var(--ink);text-decoration:none;font:700 13px Montserrat,sans-serif}
.jump a i{width:9px;height:9px;border-radius:50%;background:var(--k)}
.jump a:hover{border-color:var(--k)}
.gcat{margin:34px 0 0;scroll-margin-top:16px}
.gcat>h2{font:italic 900 26px/1.1 Montserrat,sans-serif;margin:0;display:flex;align-items:center;gap:10px}
.gcat>h2 i{width:12px;height:12px;border-radius:50%;background:var(--k)}
.gcat>p{color:var(--soft);margin:6px 0 0;font-size:15px}
.terms{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px;margin:14px 0 0}
.term{background:var(--plate);border:1.5px solid var(--line);border-left:4px solid var(--k);border-radius:14px;padding:14px 16px;scroll-margin-top:16px}
.term:target{border-color:var(--k);box-shadow:0 0 0 2px var(--k)}
.term h3{margin:0;font:800 18px Montserrat,sans-serif;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.term h3 a{color:inherit;text-decoration:none}
.term h3 small{font:700 12px Montserrat,sans-serif;color:var(--soft)}
.term p{margin:6px 0 0;font-size:15px;line-height:1.55}
.who{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 0;align-items:center}
.who a{display:block;line-height:0;border-radius:9px}
.who img{width:36px;height:36px;border-radius:8px;border:2px solid var(--rc);background:#0b1024;object-fit:cover}
.who .more{font:700 13px Montserrat,sans-serif;color:var(--cyan);text-decoration:none;line-height:1.2;margin-left:4px}
.who .none{font-size:13px;color:var(--soft)}
.gnote{color:var(--soft);font-size:14px;margin:30px 0 0;max-width:80ch}
.empty2{color:var(--soft);margin:26px 0 0}
@media(max-width:600px){.terms{grid-template-columns:minmax(0,1fr)}.gcat>h2{font-size:22px}}
"""

GL_JS = """<script>(function(){var i=document.getElementById('gq');if(!i)return;var T=[].slice.call(document.querySelectorAll('.term')),C=[].slice.call(document.querySelectorAll('.gcat')),E=document.getElementById('gempty');
i.addEventListener('input',function(){var q=i.value.trim().toLowerCase(),n=0;T.forEach(function(t){var h=!q||t.getAttribute('data-s').indexOf(q)>-1;t.hidden=!h;if(h)n++});C.forEach(function(c){c.hidden=!c.querySelector('.term:not([hidden])')});E.hidden=n>0})})();</script>"""


def glossary_page():
    """/glossary/: every effect keyword with its definition and the bots that have it."""
    ids = {}
    for key, tags in EFFECTS['skills'].items():
        bot = key.split('|')[0]
        for kw, _ in tags:
            ids.setdefault(kw, set()).add(slug(bot))
    for bot, d in EFFECTS['supercharge'].items():
        for kw in d:
            ids.setdefault(kw, set()).add(slug(bot))
    order = {b: i for i, b in enumerate(BOTS)}  # Bot Database order = ChronoMirage's tier list
    cats = []
    for cid, cname, cdesc in GLOSS['categories']:
        cards = []
        for t in [t for t in GLOSS['terms'] if t['cat'] == cid]:
            kid = slug(t['name'])
            who = sorted(ids.get(kid, ()), key=lambda b: order.get(b, 999))
            pics = ''.join(f'<a href="/#{b}" title="{esc(BOTS[b]["name"])}">{portrait(b, 36, "")}</a>' for b in who if b in BOTS)
            nl = sum(kid in l[3] for l in BOT_LINKS)
            more = (f'<a class="more" href="/?effect={kid}">Show in Bot Database</a>' if who else '' if nl else '<span class="none">No bot in the database yet.</span>')
            if nl:
                more += f' <a class="more" href="/?view=links&amp;effect={kid}">{nl} Link{"s" if nl != 1 else ""}</a>'
            cnt = f'<small>{len(who)} bot{"s" if len(who) != 1 else ""}</small>' if who else ''
            cards.append(f'<article class="term" id="{kid}" data-s="{esc((t["name"] + " " + t["def"] + " " + " ".join(BOTS[b]["name"] for b in who if b in BOTS)).lower())}">'
                         f'<h3><a href="#{kid}">{esc(t["name"])}</a>{cnt}</h3><p>{esc(t["def"])}</p><div class="who">{pics}{more}</div></article>')
        cats.append(f'<section class="gcat" id="{cid}" style="--k:{KCOL[cid]}"><h2><i></i>{esc(cname)}</h2><p>{esc(cdesc)}</p>'
                    f'<div class="terms">{"".join(cards)}</div></section>')
    jump = ''.join(f'<a href="#{c}" style="--k:{KCOL[c]}"><i></i>{esc(n)}</a>' for c, n, _ in GLOSS['categories'])
    n_terms = len(GLOSS['terms'])
    desc = ('What every status effect and keyword in Transformers: Eternal War does: Stun, Seal, Silence, Chaos, '
            'Overload, Erosion, Rift and more, with the bots that have each one.')
    mid = len(cats) // 2
    page = (head('Eternal War Effect Glossary: Status Effects Explained | ChronoMirage', desc,
                 BASE_CSS + NAV_CSS + GL_CSS.replace('.who img', '.who img').replace('--rc)', '--rc)'))
            + f'<body>\n{nav("")}\n<div class="wrap">\n<main class="gl">\n<header><h1>Effect <b>Glossary</b></h1>'
            + f'<p class="sub">{n_terms} status effects and keywords from bot skills in Transformers: Eternal War, what they do, '
            + 'and which bots have them. Tap a portrait to open that bot in the <a href="/">Bot Database</a>, or filter '
            + 'the database by any effect.</p></header>\n'
            + '<div class="gtools"><label class="gsearch"><svg viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round" aria-hidden="true">'
            + '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M20 20l-4.5-4.5"/></svg><input id="gq" type="search" placeholder="Search effects or bots: Stun, Shield, Megatron…" '
            + 'autocomplete="off" aria-label="Search the glossary"></label></div>\n'
            + f'<nav class="jump" aria-label="Categories">{jump}</nav>\n'
            + '\n'.join(cats[:mid] + [ad_slot('glossary')] + cats[mid:])
            + '\n<p class="empty2" id="gempty" hidden>No effect matches. Try another word.</p>\n'
            + f'<p class="gnote">{GLOSS_CREDIT} Definitions are written from the in-game skill text; '
            + 'where the game doesn\'t explain an effect, the entry says so.</p>\n'
            + f'</main>\n{FOOT}\n</div>\n{GL_JS}\n</body>\n</html>\n')
    write(os.path.join(SITE, 'glossary', 'index.html'), page)


GLOSS_CREDIT = 'Effect tags are based on a skill spreadsheet built and kindly shared by Thunder, R5 of Forged. Thank you!'


def finish_all():
    """Footer links, and the AdSense code (when ADSENSE is set) on every page."""
    for root, _, files in os.walk(SITE):
        for f in files:
            if not f.endswith('.html'):
                continue
            p = os.path.join(root, f)
            h = read(p)
            if '<footer>' not in h:  # redirect stubs
                continue
            # one canonical address per page (tfew.guide, no www, no ?query), and www -> tfew.guide
            h = re.sub(r'<link rel="canonical"[^>]*>\n?', '', h)
            h = re.sub(r'<script>/\*apex\*/.*?</script>\n?', '', h, flags=re.S)
            rel = os.path.relpath(root, SITE).replace(os.sep, '/')
            lang = lang_site.lang_of(rel)[0]
            h = lang_site.switch(h, '' if rel == '.' else rel, SITE)
            if f == 'index.html':
                url = SITE_URL + '/' + ('' if rel == '.' else rel + '/')
                h = h.replace('</head>', f'<link rel="canonical" href="{url}">\n</head>', 1)
            h = h.replace('</head>', '<script>/*apex*/if(location.hostname.indexOf("www.")===0)location.replace("https://tfew.guide"+location.pathname+location.search+location.hash)</script>\n</head>', 1)
            h = re.sub(r' ?<span class="fl">.*?</span>', '', h, count=1, flags=re.S)
            h, n = re.subn(r'(<footer>.*?)(</footer>)', lambda m: m.group(1).rstrip() + (lang_site.foot_links(lang) if lang != 'en' else FOOT_LINKS) + m.group(2), h, count=1, flags=re.S)
            assert n == 1, p
            h = re.sub(r'/\*nav3\*/.*?/\*/nav3\*/\n?', '', h, flags=re.S)
            h = re.sub(r'<style>/\*pagew\*/.*?/\*/pagew\*/</style>\n?', '', h, flags=re.S)
            if '<nav class="site"' in h:
                h = h.replace('</head>', '<style>' + PAGEW + '</style>\n</head>', 1)
            if '<nav class="site"' in h:
                h = h.replace('</head>', '<style>' + NAV3.replace('/*nav3*/', '/*nav3*/' + lang_site.LG_CSS, 1) + '</style>\n</head>', 1)
                h = h.replace('<style></style>\n', '')
            h = re.sub(r'<style>/\*ads\*/.*?/\*/ads\*/</style>\n?', '', h, flags=re.S)
            h = re.sub(r'<script>/\*tfad\*/.*?/\*/tfad\*/</script>\n?', '', h, flags=re.S)
            if 'class="adslot"' in h or 'TFAD' in h:
                h = h.replace('</head>', '<style>' + AD_CSS + '</style>\n' + (ad_js() if lang == 'en' else ad_js().replace('>Advertisement<', '>' + lang_site._load(lang, 'ui').MSG['ad'] + '<')) + '\n</head>', 1)
            if '/*foot*/' not in h:
                h = h.replace('</head>', FOOT_CSS + '\n</head>', 1)
            h = re.sub(r'<!--ads-->.*?<!--/ads-->\n?', '', h, flags=re.S)
            if ADSENSE:
                ads = (f'<!--ads--><meta name="google-adsense-account" content="{ADSENSE}">'
                       f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE}" '
                       'crossorigin="anonymous"></script><!--/ads-->\n')
                h = h.replace('</head>', ads + '</head>', 1)
            write(p, h)
    ads_txt = os.path.join(SITE, 'ads.txt')
    if ADSENSE:
        write(ads_txt, f'google.com, {ADSENSE.replace("ca-", "")}, DIRECT, f08c47fec0942fa0\n')
    elif os.path.exists(ads_txt):
        os.remove(ads_txt)


for i, a in enumerate(ARTICLES):
    article_page(i, a)
index_page()
daily_page()
patch_existing('index.html', 'db')
patch_existing('tier-maker/index.html', 'tl')
for pg in INFO:
    info_page(pg)
glossary_page()
write(os.path.join(SITE, 'support-units', 'index.html'),
      support_page.build(SITE, dict(head=head, nav=nav, FOOT=FOOT, css=BASE_CSS + NAV_CSS, tierc=TIERC, tier_chip=tier_chip,
                                    portrait=portrait, ad_slot=ad_slot)))
bot_pages.build(SITE, dict(head=head, nav=nav, FOOT=FOOT, css=BASE_CSS + NAV_CSS + ART_CSS, tier_chip=tier_chip, portrait=portrait,
                           ad_slot=ad_slot, with_article_ads=with_article_ads, D=D, BOTS=BOTS, ARTICLES=ARTICLES, TIERS=TIERS,
                           slug=slug, write=write, read=read, KCOL=KCOL, imgv=imgv, RARC=RARC))
# /zh/ and /fr/ are made from the finished English pages above, so they always follow them
for lang in lang_site.LANGS:
    lang_site.build(SITE, dict(read=read, write=write, D=D, slug=slug, GLOSS=GLOSS, ARTICLES=ARTICLES, UNITS=support_page.UNITS, md_to_html=md_to_html,
                               tier_list_body=tier_list_body, with_article_ads=with_article_ads), lang)
finish_all()
print('sitemap:', bot_pages.sitemap(SITE, write), 'pages')
write(os.path.join(SITE, '_headers'), '/img/*\n  Cache-Control: public, max-age=604800\n')
print('built', len(ARTICLES), 'articles into', os.path.abspath(SITE))
