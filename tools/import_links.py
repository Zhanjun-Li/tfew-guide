"""One-off: builds tools/links.json (Bot Database Links) from the decoded Link list. Tags use the glossary ids."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, sys.argv[1])
from links import L  # (id, (initiator, released), [(member, released)], [Lv.10, Lv.20, Lv.30 text], skill id)

TAGS = {1:'crit-rate-up atk-up',2:'heal',3:'energy-gain',4:'atk-up',5:'crit-resist-up crit-damage-taken-down',6:'haste-up',7:'healing-up',
8:'max-hp-up',9:'energy-gain',10:'atk-up energy-gain',11:'atk-up',12:'damage-up',13:'attack-speed-up',14:'shield',15:'atk-up attack-speed-up',16:'damage-up',
17:'atk-up',18:'def-penetration',19:'haste-down',20:'lifesteal',21:'def-up',22:'damage-taken-down',23:'atk-up',24:'atk-up def-up',25:'energy-gain-up healing-up',
26:'attack-speed-up accuracy-up',27:'atk-up def-up',28:'damage-taken-down',29:'heal',30:'damage-up',31:'shield-up',32:'haste-up',33:'atk-up',34:'energy-gain',
35:'crit-resist-up',36:'heal',37:'damage-up',38:'damage-up',39:'lifesteal',40:'damage-taken-down',41:'haste-up',42:'atk-up',43:'def-down',44:'damage-taken-down',
45:'dodge-up energy-gain-up',46:'energy-gain',47:'crit-rate-up crit-resist-up',48:'atk-up',49:'lethal-protection heal',50:'atk-up',51:'attack-speed-up',52:'heal',
53:'atk-up def-up',54:'def-up',55:'def-down',56:'crit-resist-down anti-heal',57:'def-up',58:'atk-up',59:'energy-gain',60:'skill-damage-up',61:'attack-speed-up',
62:'atk-up def-up',63:'damage-up',64:'atk-up',65:'heal',66:'energy-gain-up',67:'crit-rate-up',68:'skill-damage-up',69:'atk-up',70:'attack-speed-up accuracy-up',
71:'atk-up',72:'energy-gain',73:'haste-up',74:'energy-gain',75:'healing-up',76:'atk-up',77:'skill-damage-up',78:'haste-up',79:'accuracy-up',80:'crit-damage-taken-down',
81:'cooldown-reduction',82:'atk-up def-up',85:'atk-up accuracy-up',86:'skill-damage-up',87:'def-up',88:'atk-up',89:'def-up',90:'atk-up',91:'def-up',
92:'dodge-up accuracy-up',93:'def-up atk-up',94:'atk-up',95:'dodge-up accuracy-up',96:'def-up',97:'healing-up',98:'def-up',99:'damage-taken-up',100:'def-up',
104:'def-up',105:'crit-rate-up',106:'atk-up',107:'heal',108:'energy-cost-down',109:'haste-up skill-damage-up'}
KNOWN = {b[0] for b in json.loads(re.search(r'<script id="data"[^>]*>(.*?)</script>', open(os.path.join(HERE, "..", "site", "index.html")).read(), re.S).group(1))["B"]}  # only Links whose bots are all in the Bot Database
FIX = [(r'\bATK\b', 'Attack'), (r'\bDEF\b', 'Defense'), (r'Crit DMG Resist', 'Crit Damage Resist'), (r'Crit Resist and Crit Damage Resist', 'Crit Resist and Crit Damage Resist'),
       (r'\bBreach\b', 'Armor Breach'), (r'\bhit rate\b', 'Hit rate'), (r'(?<=\w )Hit rate', 'hit rate'), (r'Hit Rate', 'hit rate'), (r'% Hit rate', '% hit rate'), (r'%} Hit rate', '%} hit rate'), (r'Critical Rate', 'critical chance'), (r'(\d)s\b', r'\1 s')]
NUM = r'\d[\d,]*(?:\.\d+)?'


def merge(ds):
    """Three texts that differ only in their numbers -> one text with {a/b/c} where they differ."""
    ns = [re.findall(NUM, d) for d in ds]
    assert len(ds) == 3 and len({re.sub(NUM, '#', d) for d in ds}) == 1, ds
    it = iter(range(len(ns[0])))

    def f(m):
        i = next(it)
        v = [n[i] for n in ns]
        pct = m.group(2)
        return m.group(0) if len(set(v)) == 1 else '{' + '/'.join(v) + pct + '}'
    t = re.sub('(' + NUM + ')(%?)', f, ds[0])
    for a, b in FIX:
        t = re.sub(a, b, t)
    return t.rstrip('.')


out = []
for i, (o, _), ms, ds, _ in sorted(L, key=lambda r: (r[1][0], r[0])):
    if not {o, *(m for m, _ in ms)} <= KNOWN:
        continue
    out.append([o, [m for m, _ in ms], merge(ds), TAGS[i].split()])
with open(os.path.join(HERE, 'links.json'), 'w') as f:
    f.write('[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in out) + '\n]\n')
print(len(out), 'links')
