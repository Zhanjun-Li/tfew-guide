"""/support-units/: the eight Support Units (tiers, skills, casting speed, class attributes, upgrade costs).
Data: support_units.json (skill text and numbers from game files v1.2.19; `take` = ChronoMirage's own words from his video)."""
import hashlib, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
UNITS = json.load(open(os.path.join(HERE, 'support_units.json')))
VIDEO = None  # YouTube id of the Support Unit tier list video, once it is public
CLASSES = {'Vanguard': '#4aa8ff', 'Assault': '#ffc93a', 'Firepower': '#c77dff', 'Recon': '#ff7b6e', 'Support': '#5fe08a'}
RARC = {'Legendary': '#ffc93d', 'Epic': '#b57bff'}
esc = html.escape

CSS = """
.su{max-width:1100px;margin:0 auto;padding:26px 0 0}
.su h2{font:italic 900 clamp(22px,3vw,30px)/1.12 Montserrat,sans-serif;margin:46px 0 0;scroll-margin-top:16px}
.su h2+p,.su .lead{color:var(--soft);margin:8px 0 0;max-width:72ch}
.su .jump{display:flex;flex-wrap:wrap;gap:6px;margin:16px 0 0}
.su .jump a{display:inline-flex;align-items:center;height:34px;padding:0 13px;border-radius:17px;border:1.5px solid var(--line);color:var(--ink);text-decoration:none;font:700 13px Montserrat,sans-serif}
.su .jump a:hover{border-color:var(--cyan)}
.yt16{position:relative;aspect-ratio:16/9;margin:20px 0 0;border-radius:16px;overflow:hidden;border:1.5px solid var(--line)}.yt16 iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.sbd{margin:16px 0 0;display:grid;gap:8px}
.sbr{display:grid;grid-template-columns:64px minmax(0,1fr);border-radius:14px;overflow:hidden;background:var(--plate);border:1.5px solid var(--line)}
.sbr>b{display:grid;place-items:center;background:var(--c);color:#0b0e17;font:italic 900 34px/1 Montserrat,sans-serif}
.sbr>div{display:flex;flex-wrap:wrap;gap:8px;padding:8px}
.stl{width:124px;border:2px solid var(--rc);border-radius:12px;text-decoration:none;color:var(--ink);text-align:center;padding:8px 4px 7px;background:radial-gradient(circle at 50% 38%,color-mix(in srgb,var(--rc) 26%,#0b1024),#0b1024 76%);font:800 13px/1.2 Montserrat,sans-serif}
.stl img{display:block;width:100%;height:92px;object-fit:contain;margin:0 0 6px}
.stl:hover{box-shadow:0 0 0 2px var(--rc)}
.key{display:flex;gap:16px;margin:10px 0 0;color:var(--soft);font-size:13px}.key i{display:inline-block;width:11px;height:11px;border-radius:3px;background:var(--rc);margin-right:6px}
.un{display:grid;grid-template-columns:250px minmax(0,1fr);gap:4px 24px;margin:16px 0 0;background:var(--plate);border:1.5px solid var(--line);border-radius:18px;padding:20px;scroll-margin-top:14px}
.un:target{border-color:var(--rc)}
.art{align-self:start;border-radius:14px;border:2px solid var(--rc);height:270px;display:grid;place-items:center;background:radial-gradient(circle at 50% 42%,color-mix(in srgb,var(--rc) 30%,#0b1024),#0b1024 78%);padding:14px}
.art img{width:100%;height:238px;object-fit:contain}
.un h3{font:italic 900 28px/1.1 Montserrat,sans-serif;margin:0;display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px}
.un h3 small{font:800 13px Montserrat,sans-serif;color:var(--rc)}
.take{margin:12px 0 0;padding:12px 16px;background:var(--plate2);border-radius:12px}
.take b{display:block;font:800 12.5px Montserrat,sans-serif;color:var(--cyan);margin:0 0 4px}
.take p{margin:0}.take p+p{margin-top:8px}
.sk{margin:16px 0 0}.sk h4{margin:0 0 6px;font:800 17px/1.25 Montserrat,sans-serif}.sk h4 span{font:700 13px Montserrat,sans-serif;color:var(--soft);margin-left:6px}
.sk ol{list-style:none;margin:0;padding:0;border-top:1px solid var(--line)}
.sk li{display:grid;grid-template-columns:62px minmax(0,1fr);gap:10px;padding:9px 0;border-bottom:1px solid var(--line);font-size:15px;line-height:1.5}
.sk li>b{font:800 13px/1.75 Montserrat,sans-serif;color:var(--soft)}.sk em{font-style:normal;font-weight:800;color:var(--yel)}
.tms{display:grid;gap:10px;margin:16px 0 0}
.tm{display:grid;grid-template-columns:170px minmax(0,1fr);align-items:center;gap:14px;background:var(--plate);border:1.5px solid var(--line);border-radius:14px;padding:14px 18px}
.tm h3{margin:0;font:800 17px/1.25 Montserrat,sans-serif;color:var(--rc)}.tm h3 small{display:block;color:var(--soft);font:600 13px Montserrat,sans-serif;margin-top:3px}
.ln{position:relative;height:52px;margin:0 22px 0 6px}.ln::before{content:"";position:absolute;left:0;right:0;top:17px;height:4px;border-radius:2px;background:var(--line)}
.ln i{position:absolute;top:2px;width:34px;height:34px;margin-left:-17px;border-radius:50%;background:var(--rc);color:#0b0e17;display:grid;place-items:center;font:900 13px/1 Montserrat,sans-serif}
.ln s{position:absolute;top:38px;left:0;text-decoration:none;color:var(--soft);font:600 12px/1 Montserrat,sans-serif}
.note{color:var(--soft);font-size:14px;margin:12px 0 0;max-width:78ch}
.pick{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0}
.pick button{appearance:none;cursor:pointer;height:44px;padding:0 18px;border-radius:12px;border:2px solid var(--line);background:var(--plate);color:var(--k);font:800 15px Montserrat,sans-serif}
.pick button:hover{border-color:var(--k)}.pick button[aria-pressed=true]{background:var(--k);border-color:var(--k);color:#0b0e17}
.clst{margin:12px 0 0;border:1.5px solid var(--line);border-radius:16px;overflow:hidden;background:var(--plate)}
.cr{display:grid;grid-template-columns:200px 1.25fr 1fr 1.2fr;gap:12px;align-items:center;padding:8px 16px;border-top:1px solid var(--line);font-size:15px}
.cr:first-child{border-top:0}.cr.hd{font:700 13px/1.3 Montserrat,sans-serif;color:var(--soft);background:var(--plate2);padding:10px 16px}
.cr a{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800}.cr a:hover{text-decoration:underline}
.cr a img{width:46px;height:46px;object-fit:contain}
.cr .v{display:block;color:var(--soft);font-size:13.5px}.cr .s b{font-weight:800}.cr .hot b{color:var(--lime)}.cr .m,.cr .k{color:var(--soft)}
.allc{margin:12px 0 0}.allc summary{cursor:pointer;font:800 15px Montserrat,sans-serif;color:var(--cyan);padding:8px 0}
.tw2{overflow-x:auto;border:1.5px solid var(--line);border-radius:14px}
.tw2 table{border-collapse:collapse;width:100%;min-width:860px;font-size:14px}.tw2 th,.tw2 td{padding:9px 12px;text-align:left;border-top:1px solid var(--line)}.tw2 thead th{border-top:0;background:var(--plate2);color:var(--k,var(--soft))}
.tw2 td.hot{color:var(--lime);font-weight:800}
.stp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:16px 0 0;padding:0;list-style:none}
.stp li{background:var(--plate);border:1.5px solid var(--line);border-radius:14px;padding:16px 18px}.stp b{display:block;font:900 20px/1.2 Montserrat,sans-serif;color:var(--yel);margin:2px 0 6px}.stp span{color:var(--soft);font-size:13.5px;font-weight:700}.stp p{margin:0;font-size:15px}
.tst{margin:16px 0 0;background:var(--plate);border:1.5px solid var(--line);border-radius:16px;padding:18px 20px}.tst p{margin:0;max-width:78ch}.tst p+p{margin-top:10px}
.tst .rs{display:flex;flex-wrap:wrap;gap:10px 28px;margin:14px 0}.tst .rs div{display:flex;align-items:center;gap:12px;font-weight:800}.tst .rs img{width:56px;height:56px;border-radius:12px;border:2px solid var(--line)}.tst .rs small{display:block;font:700 14px Montserrat,sans-serif;color:#ff7b86}
.js .clst[hidden]{display:none}
@media(max-width:760px){
.un{grid-template-columns:minmax(0,1fr);padding:14px;gap:12px}.art{height:180px}.art img{height:154px}
.sbr{grid-template-columns:44px minmax(0,1fr)}.sbr>b{font-size:26px}.sbr>div{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:5px;padding:5px}.stl{width:auto;font-size:11px;padding:6px 2px}.stl img{height:58px}
.tm{grid-template-columns:minmax(0,1fr)}.stp{grid-template-columns:minmax(0,1fr)}
.pick{gap:6px}.pick button{padding:0 12px;font-size:14px}
.cr{grid-template-columns:124px minmax(0,1fr);gap:3px 10px;padding:10px 12px}.cr a{gap:6px;font-size:14px}.cr a img{width:36px;height:36px}.cr.hd{display:none}.cr a{grid-row:span 3}.cr .m::before{content:"1st: "}.cr .k::before{content:"3rd: "}.cr .m,.cr .k{font-size:13px}.cr .v{display:inline;font-size:12.5px}
}
"""

JS = """<script>
(()=>{const r=document.querySelector('.su'),b=[...document.querySelectorAll('.pick button')],l=[...document.querySelectorAll('.clst')];r.classList.add('js');
const go=c=>{b.forEach(x=>x.setAttribute('aria-pressed',x.dataset.c===c));l.forEach(x=>x.hidden=x.dataset.c!==c)};
b.forEach(x=>x.onclick=()=>go(x.dataset.c));go('Vanguard')})();
</script>"""


def build(site, B):
    """B: helpers from build.py (head, nav, FOOT, css, tierc, tier_chip, portrait, ad_slot)."""
    def src(n):
        p = f'/img/su-{n.lower()}.webp'
        return p + '?v=' + hashlib.md5(open(site + p, 'rb').read()).hexdigest()[:8]

    def pic(n, alt=''):
        return f'<img src="{src(n)}" alt="{alt}" loading="lazy">'

    def num(t):
        return re.sub(r'(\d+(?:\.\d+)?(?:%|s\b)|\b\d+ Energy|\b\d+ random buffs)', r'<em>\1</em>', esc(t, quote=False))

    board = ''
    for t in 'SAB':
        tiles = ''.join(f'<a class="stl" href="#{u["name"].lower()}" style="--rc:{RARC[u["rarity"]]}">{pic(u["name"])}{u["name"]}</a>'
                        for u in UNITS if u['tier'] == t)
        board += f'<div class="sbr" style="--c:{B["tierc"][t]}"><b>{t}</b><div>{tiles}</div></div>'

    cards = []
    for u in UNITS:
        sk = ''
        for s in u['skills']:
            lv = ''.join(f'<li><b>Lv. {a}</b><span>{num(x)}</span></li>' for a, x in s['levels'])
            sk += f'<div class="sk"><h4>{esc(s["name"])}<span>{s["kind"]}</span></h4><ol>{lv}</ol></div>'
        take = ''.join(f'<p>{esc(x, quote=False)}</p>' for x in u['take'])
        cards.append(f'<article class="un" id="{u["name"].lower()}" style="--rc:{RARC[u["rarity"]]}"><div class="art">{pic(u["name"], u["name"])}</div>'
                     f'<div><h3>{u["name"]} {B["tier_chip"](u["tier"])}<small>{u["rarity"]}</small></h3>'
                     f'<div class="take"><b>ChronoMirage\'s take</b>{take}</div>{sk}</div></article>')

    def line(rar, sub, first, step, note):
        dots = ''.join(f'<i style="left:{t / 60 * 100:.1f}%">{t}</i>' for t in range(first, 61, step))
        return (f'<div class="tm" style="--rc:{RARC[rar]}"><h3>{rar}<small>{sub}</small></h3>'
                f'<div class="ln" role="img" aria-label="{rar}: first skill at about {first} seconds, then about every {step} seconds">{dots}<s>{note}</s></div></div>')

    hot = lambda a: a in ('Attack Speed', 'Haste')
    lists, rows = '', ''
    for c in CLASSES:
        rs = ''
        for u in sorted(UNITS, key=lambda u: not hot(u['cls'][c][1][0])):
            m, s, k = u['cls'][c]
            cell = lambda q, cl: f'<div class="{cl}"><b>{q[0]}</b> <span class="v">{q[1]}, max {q[2]}</span></div>'
            rs += (f'<div class="cr"><a href="#{u["name"].lower()}">{pic(u["name"])}{u["name"]}</a>'
                   + cell(s, 's hot' if hot(s[0]) else 's') + cell(m, 'm') + cell(k, 'k') + '</div>')
        lists += (f'<div class="clst" data-c="{c}" role="group" aria-label="{c}"><div class="cr hd"><span>{c}</span><span>Second attribute (2nd upgrade)</span>'
                  f'<span>First attribute (1st upgrade)</span><span>Third attribute (3rd upgrade)</span></div>{rs}</div>')
    for u in UNITS:
        rows += f'<tr><th>{u["name"]}</th>' + ''.join(
            f'<td{" class=hot" if hot(u["cls"][c][1][0]) else ""}>{u["cls"][c][1][0]} {u["cls"][c][1][2]}</td>' for c in CLASSES) + '</tr>'
    pick = ''.join(f'<button type="button" data-c="{c}" aria-pressed="false" style="--k:{k}">{c}</button>' for c, k in CLASSES.items())
    video = (f'<div class="yt16"><iframe src="https://www.youtube-nocookie.com/embed/{VIDEO}" title="Support Unit Tier List" loading="lazy" allowfullscreen '
             'allow="encrypted-media; picture-in-picture"></iframe></div>') if VIDEO else ''
    test = ''.join(f'<div>{B["portrait"](b, 56, "")}<span>{n}<small>Silenced 6 out of 6 times</small></span></div>'
                   for b, n in (('ironhide', 'Ironhide'), ('trailbreaker', 'Trailbreaker')))
    desc = ('All 8 Support Units in Transformers: Eternal War ranked, with every skill level, how fast they cast, '
            'what each one gives your class, and what to upgrade first.')
    page = (B['head']('Support Unit Tier List and Guide: Eternal War | ChronoMirage', desc, B['css'] + CSS)
            + f'<body>\n{B["nav"]("su")}\n<div class="wrap">\n<main class="su">\n<header><h1>Support <b>Units</b></h1>'
            '<p class="sub">All eight Support Units, ranked at max level. The main free source is Expedition: its rewards include Beacons, '
            'and you use Beacons to summon Support Units.</p></header>\n'
            '<nav class="jump" aria-label="On this page"><a href="#tiers">Tier list</a><a href="#units">Skills</a><a href="#speed">Skill timing</a>'
            '<a href="#classes">Class attributes</a><a href="#upgrades">Upgrades</a><a href="#control">Control Resilience</a></nav>\n' + video +
            f'<h2 id="tiers">Tier list</h2><div class="sbd">{board}</div><div class="key"><span style="--rc:{RARC["Legendary"]}"><i></i>Legendary</span><span style="--rc:{RARC["Epic"]}"><i></i>Epic</span></div>\n'
            '<h2 id="units">Skills</h2><p>The level next to each line is the Support Unit level that unlocks it.</p>' + '\n'.join(cards) + B['ad_slot']('support') +
            '\n<h2 id="speed">When do they use their skill?</h2><p>It depends on rarity. All Legendary units have the same timing, and so do all Epic units.</p><div class="tms">'
            + line('Legendary', 'First at about 9 s, then every 13 s', 9, 13, 'Seconds into the battle')
            + line('Epic', 'First at about 13 s, then every 17 s', 13, 17, 'Seconds into the battle') + '</div>'
            '<p class="note">Epic timing was measured on the battle timer. Legendary timing is an estimate for now. Rumble is the exception: the passive makes Rumble charge faster when there are more enemies.</p>\n'
            '<h2 id="classes">What does each unit give your class?</h2><p>Pick your most important bot\'s class, then compare the second attribute. '
            'Attack Speed and Haste are the ones I like the most, so they are listed first.</p>'
            f'<div class="pick" role="group" aria-label="Class">{pick}</div>{lists}'
            '<details class="allc"><summary>Second attribute for all classes in one table</summary><div class="tw2"><table><thead><tr><th>Max values</th>'
            + ''.join(f'<th style="--k:{k}">{c}</th>' for c, k in CLASSES.items()) + f'</tr></thead><tbody>{rows}</tbody></table></div></details>\n'
            '<h2 id="upgrades">What do upgrades cost?</h2><p>Every upgrade goes into one class and raises the unit by one level.</p><ol class="stp">'
            '<li><span>1st upgrade</span><b>Free</b><p>Unlocks the first attribute for that class.</p></li>'
            '<li><span>2nd upgrade</span><b>20 shards</b><p>Unlocks the second attribute at half of its max value.</p></li>'
            '<li><span>3rd upgrade</span><b>20 shards</b><p>Unlocks the third attribute. After that, bring the other four classes to three before you can go further.</p></li></ol>'
            '<p class="note">Total shards for one unit, Legendary or Epic: 280 to level 10, 580 to level 15, 980 to level 20, 1,480 to level 25, and 2,080 to level 30.</p>\n'
            '<h2 id="control">Does Control Resilience work?</h2><div class="tst"><p>The game says it reduces the chance of being affected by control effects, and the numbers go up to 800%. '
            'I took two Vanguards with 300% Control Resilience into the Soundwave Boss Challenge. He silenced the whole team six times.</p>'
            f'<div class="rs">{test}</div><p>The Silence wasn\'t any shorter either. That\'s only one boss, and maybe he has something hidden that cancels it out. '
            'But from what I\'ve seen so far, 300% does not make you immune.</p></div>\n'
            '<p class="note">Skill text and numbers come from the game, version 1.2.19 (December 23, 2026 update).</p>\n'
            f'</main>\n{B["FOOT"]}\n</div>\n{JS}\n</body>\n</html>\n')
    return page
