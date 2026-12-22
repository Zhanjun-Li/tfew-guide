"""One-off importer for the community skill sheet ("Transformers: Eternal War - Character Skills").

Usage:  python3 import_effects.py <sheet export .txt>

1. Skill-level and Supercharge texts in site/index.html are replaced by the sheet's fuller
   in-game wording where bot, skill and level match (unlock stars are kept). Rows whose
   numbers differ are printed so they can be checked.
2. The sheet's Effects tab (one keyword per skill level / Supercharge line) is mapped onto
   glossary.json and written to effects.json, together with hand tags for the bots and
   Supercharges the sheet doesn't cover (MANUAL / MANUAL_SC below).
build.py then puts the tags into the Bot Database page and builds /glossary/.
"""
import csv, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
src = open(sys.argv[1], encoding='utf-8').read()
parts = re.split(r'^## Sheet name: (.*)$', src, flags=re.M)
SH = {parts[i].strip(): list(csv.reader(io.StringIO(parts[i + 1].strip('\n')))) for i in range(1, len(parts), 2)}

G = json.load(open(os.path.join(HERE, 'glossary.json')))
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
KMAP = {}
for t in G['terms']:
    for n in t.get('from', [t['name']]):
        KMAP[n] = slug(t['name'])
DROP = set(G['drop'])

pg_path = os.path.join(SITE, 'index.html')
pg = open(pg_path, encoding='utf-8').read()
m = re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)', pg, re.S)
D = json.loads(m.group(2))
num = lambda s: sorted(re.findall(r'\d+(?:\.\d+)?', s.replace(',', '')))
tidy = lambda s: s.strip().rstrip('.')

# ---------- 1. texts ----------
ours = {(r[0], r[2].lower(), r[4]): r for r in D['S'] if r[2] and r[4]}
KEEP = {('Swoop', 'mechanical wings', 3)}  # ours also says the cap (+50% at 10 stacks)
lvl = {}  # Skill Level ID -> (bot, skill, level)
changed = 0
for r in SH['Skill Levels'][1:]:
    if not r[5].isdigit():
        continue
    key = (r[3], r[4].lower(), int(r[5]))
    lvl[r[0]] = key
    o = ours.get(key)
    if not o or r[0].startswith(('SK001', 'SK002', 'SK003')) or key in KEEP:  # Arcee rows are guide-based
        continue
    new = tidy(r[7])
    if num(o[6]) != num(new):
        print('numbers differ, using the sheet (fuller text):', key, '|', o[6], '=>', new)
    if o[6] != new:
        o[6] = new; changed += 1
ch = {}
idx = {1: 0, 10: 1, 20: 2, 30: 3}
for r in SH['Charge Levels'][1:]:
    b, lv = r[3], int(r[5])
    ch[r[0]] = (b, idx[lv])
    sc = D['SC'].get(b)
    if sc and idx[lv] < len(sc['e']):
        new = tidy(r[7])
        if sc['e'][idx[lv]] != new:
            sc['e'][idx[lv]] = new; changed += 1
print('texts updated:', changed)

# ---------- 2. effect tags ----------
E, EC = {}, {}
def add_skill(bot, skill, kw, level):
    d = E.setdefault(f'{bot}|{skill}', {})
    d[kw] = min(d.get(kw, 99), level or 1)
def add_sc(bot, kw, i):
    d = EC.setdefault(bot, {})
    d.setdefault(kw, [])
    if i not in d[kw]:
        d[kw].append(i)

names = {(r[0], r[2].lower()): r[2] for r in D['S'] if r[2]}
unknown = set()
for r in SH['Effects'][1:]:
    kw = r[9]
    if kw in DROP or not kw:
        continue
    if kw not in KMAP:
        unknown.add(kw); continue
    k = KMAP[kw]
    if r[1] in lvl:
        b, s, lv = lvl[r[1]]
        if b == 'Arcee':
            continue
        add_skill(b, names.get((b, s), s), k, lv)
    elif r[1] in ch:
        add_sc(*ch[r[1]][:1], k, ch[r[1]][1])
assert not unknown, unknown

# Hand tags for what the sheet doesn't cover (read from the skill text in the database).
MANUAL = {
    ('Bumblebee', 'Sonic Symphony'): {'knockdown': 1},
    ('Mirage', 'Phantom Slash'): {'invincible': 1},
    ('Mirage', 'Live Fire'): {'chaos': 1},
    ('Mirage', 'Invisible'): {'invisible': 1, 'cleanse': 1, 'heal': 1, 'energy-gain': 2},
    ('Mirage', 'Surprise Attack'): {'chaos': 1, 'energy-steal': 2},
    ('Kickback', 'Deadly Slash'): {'knockdown': 1},
    ('Kickback', 'Weapon Boost'): {'attack-speed-up': 1, 'lifesteal': 2, 'interrupt': 3},
    ('Kickback', 'Locust Ravage'): {'energy-gain': 2},
    ('Kickback', 'Innate Eccentricity'): {'attack-speed-up': 1, 'haste-up': 1},
    ('Blaster', 'Stand Up'): {'disrupted': 1, 'energy-gain-down': 3},
    ('Blaster', 'Ramhorn Charge'): {'shield': 1, 'unbalance': 1, 'knockdown': 3},
    ("Blaster", "Steeljaw's Roar"): {'attack-speed-up': 1, 'energy-gain': 2},
    ('Blaster', 'Instant Response'): {'cleanse': 1, 'shield': 1},
    ('Arcee', 'Precision Sniper'): {'def-penetration': 1, 'energy-gain': 1},
    ('Arcee', 'Restorative Lash'): {'stun': 1, 'lifesteal': 3},
    ('Arcee', 'Aim'): {'atk-up': 1, 'attack-speed-up': 1},
    ('Arcee', 'Energy Sharing'): {'energy-gain': 1},
    ('Slag', 'Dino Rush'): {'transform': 1, 'atk-up': 1, 'def-up': 1, 'knockdown': 1, 'heal': 1},
    ('Slag', 'Scorching Flame'): {'burn': 1, 'atk-down': 1},
    ('Slag', 'Life Lure'): {'taunt': 1, 'max-hp-up': 1, 'damage-taken-up': 1},
    ('Slag', 'Enduring Return'): {'revive': 1},
    ('Shockwave', 'Focus Beam'): {'damage-taken-up': 1},
    ('Shockwave', 'Shock Strike'): {'knockdown': 1, 'interrupt': 2, 'cooldown-reduction': 2},
    ('Shockwave', 'Deflective Coating'): {'damage-taken-down': 1},
    ('Shockwave', 'Energy Inversion'): {'shield': 1},
    ('Blitzwing', 'Swift Shift'): {'transform': 1, 'def-penetration': 1, 'crit-rate-up': 1, 'knockdown': 1},
    ('Blitzwing', 'Two Weapons'): {'overload': 2, 'stagger': 3},
    ('Blitzwing', 'Tank Assault'): {'knockdown': 1, 'energy-steal': 1},
    ('Blitzwing', 'Tactical Adaptation'): {'atk-up': 1, 'lifesteal': 1, 'attack-speed-up': 1, 'crit-damage-up': 1},
    ('Bombshell', 'Mind Control'): {'mind-control': 1},
    ('Bombshell', 'Skull Cannon'): {'energy-steal': 1},
    ('Bombshell', 'Utterly Cunning'): {'mind-control': 1},
    ('Bombshell', 'Brain Invasion'): {'mind-control': 1},
}
MANUAL_SC = {  # bot: {keyword: [effect index 0..3 = Lv.1/10/20/30]}
    'Jetfire': {'heal': [0, 1], 'shield': [1], 'atk-up': [2], 'haste-up': [2], 'control-immunity': [3]},
    'Swoop': {'def-up': [0, 1], 'energy-gain': [2, 3]},
    'Snarl': {'energy-drain': [1], 'energy-gain': [2, 3]},
    'Sludge': {'damage-taken-down': [0], 'energy-gain': [1], 'heal': [2, 3]},
    'Skywarp': {'attack-speed-up': [0, 1], 'lifesteal': [2], 'overload': [3]},
    'Mirage': {'energy-gain': [0], 'invisible': [2], 'chaos': [3]},
    'Kickback': {'dispel': [0], 'energy-gain': [2], 'true-damage': [3]},
    'Blaster': {'energy-drain': [0, 1], 'energy-gain': [2, 3], 'atk-up': [3], 'def-up': [3]},
    'Shockwave': {'cooldown-reduction': [0], 'interrupt': [0, 3], 'shield-up': [1], 'energy-gain': [2]},
    'Blitzwing': {'damage-up': [0, 1], 'heal': [2], 'atk-up': [3], 'def-up': [3]},
    'Bombshell': {'damage-taken-down': [2, 3]},
}
valid = {slug(t['name']) for t in G['terms']}
skill_keys = {f'{r[0]}|{r[2]}' for r in D['S'] if r[2] and r[1] != 'Mechanic'}
for (b, s), tags in MANUAL.items():
    assert f'{b}|{s}' in skill_keys, (b, s)
    for k, lv in tags.items():
        assert k in valid, k
        add_skill(b, s, k, lv)
for b, tags in MANUAL_SC.items():
    assert b in D['SC'], b
    for k, ii in tags.items():
        assert k in valid, k
        for i in ii:
            add_sc(b, k, i)
for k in E:
    assert k in skill_keys, k
missing = sorted(skill_keys - set(E))
print('skills without tags:', missing)
print('Supercharges without tags:', sorted(set(D['SC']) - set(EC)))

out = {'skills': {k: sorted(v.items(), key=lambda x: (x[1], x[0])) for k, v in sorted(E.items())},
       'supercharge': {b: {k: sorted(v) for k, v in sorted(d.items())} for b, d in sorted(EC.items())}}
json.dump(out, open(os.path.join(HERE, 'effects.json'), 'w'), indent=1)
pg = pg[:m.start(2)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + pg[m.end(2):]
open(pg_path, 'w', encoding='utf-8').write(pg)
print('tagged skills:', len(E), '| Supercharges:', len(EC))
