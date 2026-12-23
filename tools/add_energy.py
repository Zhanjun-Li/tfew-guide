"""Add per-skill Energy values (from the game's SkillConfig, level 1) to the Bot Database.
Usage: python3 tools/add_energy.py EN.json   (EN.json: {bot: {"na": [self, target], "sk": {skill: [self, target]}}})
Preview only for now: may become a premium feature."""
import re, json, sys
P = 'site/index.html'
h = open(P).read()
EN = json.load(open(sys.argv[1]))
m = re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)', h, re.S)
d = json.loads(m.group(2)); d['EN'] = EN
h = h[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + h[m.end(2):]
if 'const enHTML=' not in h:
    a = 'function skillsHTML(b){'
    assert a in h
    h = h.replace(a, """const EN=D.EN||{};
const enHTML=(b,n)=>{const e=EN[b]&&EN[b].sk[n];return e?`<div class="en">Energy per hit: <b>+${e[0]}</b> to ${esc(b)} · <b>+${e[1]}</b> to the target</div>`:''};
const naHTML=b=>{const e=EN[b.n];return e?`<article class="sk"><div class="skh"><span class="ty" style="background:#c3cbe0">Normal attack</span><h3>Energy</h3></div><div class="en">Normal attack: <b>+${e.na[0]}</b> to ${esc(b.n)} · <b>+${e.na[1]}</b> to the target</div><div class="en dim">From the game files (v1.2.19), skill level 1. A full Energy bar is 10,000. Using an Ultimate never gives the caster Energy.</div></article>`:''};
""" + a, 1)
    k = "${kwHTML(EK(b.n,g.name),'kd-'+slug(g.name))}"
    assert h.count(k) == 1
    h = h.replace(k, k + "${enHTML(b.n,g.name)}")
    k2 = "+skillsHTML(b)"
    assert h.count(k2) == 1
    h = h.replace(k2, "+naHTML(b)+skillsHTML(b)")
    css = '.tg{font:700 12px Montserrat,sans-serif;color:var(--cyan)}'
    assert css in h
    h = h.replace(css, css + '\n.en{padding:7px 12px;border-top:1px solid rgba(43,74,143,.5);font-size:13.5px;color:var(--soft)}.en b{color:var(--yel);font-weight:800}.en.dim{font-size:12.5px;opacity:.85}', 1)
open(P, 'w').write(h)
print('ok', len(EN))
