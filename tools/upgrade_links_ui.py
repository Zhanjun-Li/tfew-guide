"""One-off patch: Links in the Bot Database (Links view + Links tab) and the Talent / Supercharge data of four unreleased bots."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', 'site', 'index.html')
h = open(P, encoding='utf-8').read()
assert '/*lk*/' not in h
def rep(a, b, n=1):
    global h
    assert h.count(a) == n, (h.count(a), a[:90])
    h = h.replace(a, b)

# ---------- data ----------
m = re.search(r'(<script id="data"[^>]*>)(.*?)(</script>)', h, re.S)
D = json.loads(m.group(2))
D['SC']['Arcee'] = dict(hp='20%', atk='24%', **{'def': '24%'}, stat='Critical Hit', val='12%', e=[
    "If Precision Sniper doesn't defeat the target, it still restores 2,000 Energy",
    "If Precision Sniper doesn't defeat the target, it still restores 3,000 Energy",
    'Each Precision Sniper cast immediately grants Swift for 4 seconds',
    "When Swift triggers, Arcee's Dodge increases by 100% for 2 seconds"])
D['SC']['Slag'] = dict(hp='24%', atk='20%', **{'def': '24%'}, stat='Healing', val='8%', e=[
    'Damage dealt to Slag by Taunted enemies is reduced by 10%',
    'Damage dealt to Slag by Taunted enemies is reduced by 20%',
    'Before Enduring Return activates, Slag takes 6% max Health damage per second and deals equal True Damage to 1 random enemy',
    'After Enduring Return activates, Slag restores 6% max Health per second and deals equal True Damage to 2 random enemies'])
D['T'].update({
 'Arcee': dict(sk='Deft Maneuver', s3='Grants an extra 30% hit rate. All allies receive 50% of the effect',
    s9="When Restorative Lash hits a target, the target's chance to be critically hit increases by 25% for 8 seconds, stacking up to 2 times",
    st='Health Bonus 30.3%; Dodge 9.6%; Critical Damage 16.5%; Attack Bonus 16.8%; Critical Hit 9.6%; Defense Bonus 26.4%; Accuracy 10.8%'),
 'Slag': dict(sk='Bloodthirst Drake', s3="While casting Dino Rush, Slag's Health cannot drop below 1",
    s9='Each time Dino Rush is cast, Slag siphons an additional 10% max Health from all targets affected by Taunt',
    st='Health Bonus 30.9%; Vitality 6%; Resilience 29.7%; Attack Bonus 7.5%; Defense Bonus 67.2%; Attack Speed 7.5%'),
 'Kickback': dict(sk='Gale Surge', s3='For every 2% Attack Speed gained in battle, Attack increases by 0.5%, up to 35% Attack',
    s9='For every 2% Attack Speed gained in battle, Attack increases by 1%, up to 70% Attack',
    st='Health Bonus 30.3%; Accuracy 10.8%; Lifesteal 7.5%; Attack Bonus 7.5%; Critical Hit 9.6%; Defense Bonus 66.9%; Attack Speed 7.5%'),
 'Shockwave': dict(sk='Battlefield Calibration', s3='While Shockwave is on the battlefield, all allies gain 1% Accuracy and Dodge Rate every second, stacking up to 30 times',
    s9='While Shockwave is on the battlefield, all allies gain 2% Attack and Critical Rate every second, stacking up to 30 times',
    st='Health Bonus 31.2%; Resilience 13.2%; Vitality 10.5%; Attack Bonus 18%; Healing 6%; Defense Bonus 26.4%; Dodge 9.6%')})
i = max(k for k, s in enumerate(D['S']) if s[0] == 'Arcee' and s[2] == 'Aim')
assert sum(s[0] == 'Arcee' and s[2] == 'Aim' for s in D['S']) == 1
D['S'][i+1:i+1] = [
 ['Arcee', 'Passive', 'Aim', D['S'][i][3], 2, '5 yellow stars', 'Swift now increases Attack and Attack Speed by 30%, and grants immunity to all control effects'],
 ['Arcee', 'Passive', 'Aim', D['S'][i][3], 3, '3 red stars', 'While in Swift, Lifesteal is increased by 15%']]
h = h[:m.start(2)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + h[m.end(2):]

E = json.load(open(os.path.join(HERE, 'effects.json')))
E['skills']['Arcee|Aim'] += [['control-immunity', 2], ['lifesteal', 3]]
E['supercharge']['Arcee'] = {'energy-gain': [0, 1], 'atk-up': [2], 'attack-speed-up': [2], 'dodge-up': [3]}
E['supercharge']['Slag'] = {'damage-taken-down': [0, 1], 'true-damage': [2, 3], 'heal': [3]}
json.dump(E, open(os.path.join(HERE, 'effects.json'), 'w'), indent=1)

gp = os.path.join(HERE, 'glossary.json'); G = json.load(open(gp))
def after(name, t):
    G['terms'].insert(next(k for k, x in enumerate(G['terms']) if x['name'] == name) + 1, t)
after('Attack Speed Down', {'name': 'Haste Down', 'cat': 'debuff', 'def': 'Lowers Haste, a stat that speeds a bot up.'})
after('Accuracy Down', {'name': 'Crit Resist Down', 'cat': 'debuff', 'def': 'Critical hits against the target become more likely or deal more damage.'})
after('Haste Up', {'name': 'Accuracy Up', 'cat': 'buff', 'def': "The bot's attacks miss less often. The game also calls this hit rate."})
json.dump(G, open(gp, 'w'), indent=1, ensure_ascii=False)

# ---------- CSS ----------
rep('/*/kw*/', '''/*/kw*/
/*lk*/.lks{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:10px}
.lk{display:flex;flex-direction:column;border:1.5px solid var(--line);border-radius:14px;background:#0b1230;overflow:hidden}
.lkt{display:flex;flex-wrap:wrap;align-items:flex-start;gap:6px 3px;padding:10px 12px 0}
.lkb{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;width:66px;padding:0;border:0;background:none;color:var(--ink);font:700 10.5px/1.15 Montserrat,sans-serif;text-align:center;cursor:pointer}
.lkb img,.lkb i{display:grid;place-items:center;width:46px;height:46px;border-radius:11px;border:2px solid var(--rc);object-fit:cover;box-sizing:border-box;font:900 18px Montserrat,sans-serif;color:var(--soft)}
.lkb:hover span{color:var(--cyan);text-decoration:underline}span.lkb{cursor:default}span.lkb:hover span{color:inherit;text-decoration:none}
.lkb .unrel{position:absolute;top:-4px;right:0;margin:0;width:17px;height:17px;font-size:11px;box-shadow:0 0 0 2px #0b1230}
.lkb.me span{color:var(--yel)}
.lkp{align-self:flex-start;margin-top:12px;font:900 20px/1 Montserrat,sans-serif;color:var(--soft)}
.lke{margin:0;padding:9px 12px 0;font-size:14.5px;line-height:1.5}.lke b{color:var(--yel);white-space:nowrap}
.lk .kws{padding:9px 12px 11px;margin-top:auto}.lk .kwd{margin:0 12px 12px}
.lkn{font-size:13px;line-height:1.5;color:var(--soft);margin:0 0 12px}.lkn b{color:var(--yel)}
.lkbar{display:flex;align-items:center;justify-content:space-between;gap:10px;width:100%;margin:0 0 12px;padding:10px 14px;border-radius:12px;border:1.5px solid var(--cyan);background:rgba(95,230,255,.08);color:var(--ink);font:700 13.5px Montserrat,sans-serif;text-align:left;cursor:pointer}.lkbar b{color:var(--cyan);white-space:nowrap}
.pane .lks{grid-template-columns:minmax(0,1fr)}
@media(max-width:600px){.lks{grid-template-columns:minmax(0,1fr)}.tools{gap:10px 8px}.tools .vw button{padding-left:8px;padding-right:8px;font-size:13px}.tools .ftog{padding:0 9px;gap:5px;font-size:13px}.tools .count .cs{font-size:13px}.tabs{gap:5px}.tabs .tab{flex:1 1 auto;padding-left:5px;padding-right:5px;font-size:12px}}
/*/lk*/''')

# ---------- markup ----------
rep('data-view="list" aria-pressed="true">List</button>', 'data-view="list" aria-pressed="true">List</button><button type="button" data-view="links" aria-pressed="false">Links</button>')
rep('placeholder="Search bots, skills or effects: Stun, Shield, Energy…"', 'placeholder="Search bots, skills, Links, effects…"')
rep('Supercharge and Talents for Transformers', 'Supercharge, Talents and Links for Transformers', 3)

# ---------- JS ----------
rep("const F={f:['Autobot'", """const byN={};for(const b of bots)byN[b.n]=b;
const LK=(D.LK||[]).map(([o,m,t,k],i)=>({i,o,m,t,k,st:[o,...m].every(n=>byN[n]&&!byN[n].u)?'Released':'Unreleased',text:[o,...m,t.replace(/[{}]/g,''),...k.map(x=>K[x][0]),'link'].join(' ').toLowerCase()}));
const F={f:['Autobot'""")
rep("K[k][1]===c&&bots.some(b=>b.kw.has(k)))", "K[k][1]===c&&(bots.some(b=>b.kw.has(k))||LK.some(l=>l.k.includes(k))))")
rep("let view='tiers',sortBy='az';", """const lkVisible=l=>{if(eff&&!l.k.includes(eff))return false;const b=byN[l.o];for(const k in sel)if(sel[k].size&&!sel[k].has(k==='st'?l.st:b[k]))return false;return!q||l.text.includes(q)};
const lkText=t=>t.split(/(\\{[^}]*\\})/).map(p=>p[0]==='{'?`<b>${esc(p.slice(1,-1).split('/').join(' / '))}</b>`:hl(p)).join('');
const lkBot=(n,me)=>{const b=byN[n];return b?`<button type="button" class="lkb${me===n?' me':''}" data-bot="${b.id}" style="--rc:${RC[b.r]}"><img src="${AV[b.id]}" alt="" width="46" height="46" loading="lazy"><span>${hl(n)}</span>${b.u?UNREL:''}</button>`:`<span class="lkb" style="--rc:var(--line)"><i>?</i><span>${hl(n)}</span>${UNREL}</span>`};
const lkHTML=(l,me)=>`<article class="lk"><div class="lkt">${lkBot(l.o,me)}<span class="lkp" aria-label="linked with">+</span>${l.m.map(n=>lkBot(n,me)).join('')}</div><p class="lke">${lkText(l.t)}</p>${kwHTML(l.k.map(k=>[k,1]),(me?'kd-lk':'kr-lk')+l.i)}</article>`;
const LKN='The first bot starts the Link. The numbers are the effect at Link Power <b>Lv.10 / 20 / 30</b>. All linked bots must fight in the same team.';
function linksTab(b){const own=LK.filter(l=>l.o===b.n),mem=LK.filter(l=>l.m.includes(b.n)),n=esc(b.n);return`<p class="lkn">${LKN}</p><div class="h5" style="margin-top:0">Links ${n} starts (${own.length})</div>${own.length?`<div class="lks">${own.map(l=>lkHTML(l,b.n)).join('')}</div>`:`<p class="lkn">${n} doesn't start any Link.</p>`}${mem.length?`<div class="h5">Links ${n} is a member of (${mem.length})</div><div class="lks">${mem.map(l=>lkHTML(l,b.n)).join('')}</div>`:''}`}
let view='tiers',sortBy='az';""")
rep("view='list';try{", "view='list';try{if(new URLSearchParams(location.search).get('view')==='links')view='links'}catch(e){}try{")
rep("  const R=document.getElementById('roster');\n", """  const R=document.getElementById('roster'),lks=LK.filter(lkVisible);
  if(view==='links'){
    document.getElementById('count').innerHTML=`<span class="cf">${lks.length} of ${LK.length} Links</span><span class="cs">${lks.length}/${LK.length}</span>`;
    R.innerHTML=`<p class="lkn">${LKN}</p>`+(lks.length?`<div class="lks">${lks.map(l=>lkHTML(l)).join('')}</div>`:'<div class="empty">No Link matches. Try another word or clear the filters.</div>');return
  }
  const bar=(eff||q.length>1)&&lks.length?`<button type="button" class="lkbar" data-golinks><span>${lks.length} Link${lks.length>1?'s':''} also match${lks.length>1?'':'es'}</span><b>Show Links</b></button>`:'';
""")
rep("R.innerHTML='<div class=\"empty\">No bot matches.", "R.innerHTML=bar+'<div class=\"empty\">No bot matches.")
rep("R.innerHTML=TORD.map(", "R.innerHTML=bar+TORD.map(")
rep("{R.innerHTML=`<div class=\"lst\">${vis", "{R.innerHTML=bar+`<div class=\"lst\">${vis")
rep("R.innerHTML=`<div class=\"lst\">${groups", "R.innerHTML=bar+`<div class=\"lst\">${groups")
rep("view=x.dataset.view;try{localStorage.setItem('tew-view',view)}catch(e){}renderRoster()});", """setView(x.dataset.view)});
function setView(v){view=v;try{const u=new URL(location.href);v==='links'?u.searchParams.set('view','links'):u.searchParams.delete('view');history.replaceState(history.state,'',u)}catch(e){}renderRoster()}
function kwToggle(c,root){const box=document.getElementById(c.dataset.box),k=c.dataset.kw,o=c.getAttribute('aria-expanded')!=='true';root.querySelectorAll('.kw[data-box="'+c.dataset.box+'"]').forEach(x=>x.setAttribute('aria-expanded','false'));if(!o){box.hidden=true;return}const d=K[k],l=view==='links';box.style.setProperty('--k',KCOL[d[1]]);box.innerHTML=`<b>${esc(d[0])}</b>: ${esc(d[2])}<div class="ka"><button type="button" data-feff="${k}">${eff===k?'Clear this filter':(l?'Show every Link with ':'Show every bot with ')+esc(d[0])}</button><a href="/glossary/#${k}">Open the glossary</a></div>`;box.hidden=false;c.setAttribute('aria-expanded','true')}
function openLinks(id){tab='links';store.set('tew-tab',tab);open(id,true)}""")
rep("const c=e.target.closest('.card');if(c)open(c.dataset.id,true)});", "const c=e.target.closest('.card');if(c){open(c.dataset.id,true);return}const lb=e.target.closest('[data-bot]');if(lb){openLinks(lb.dataset.bot);return}const kw=e.target.closest('.kw');if(kw){kwToggle(kw,e.currentTarget);return}const fb=e.target.closest('[data-feff]');if(fb){setEff(eff===fb.dataset.feff?'':fb.dataset.feff);return}if(e.target.closest('[data-golinks]')){setView('links');scrollTo({top:0})}});")
a = h.index("const c=e.target.closest('.kw');if(c){const box=")
b = h.index("const fb=e.target.closest('[data-feff]');if(fb){const k=fb.dataset.feff;", a)
h = h[:a] + "const c=e.target.closest('.kw');if(c){kwToggle(c,dos);return}const lb=e.target.closest('[data-bot]');if(lb){if(!cur||cur.id!==lb.dataset.bot)openLinks(lb.dataset.bot);return}" + h[b:]
rep("if(noExtra&&tab!=='skills')tab='skills';", "if(noExtra&&(tab==='sc'||tab==='tal'))tab='skills';const nLk=LK.filter(l=>l.o===b.n||l.m.includes(b.n)).length;")
rep(">Talent</button></div>", ">Talent</button><button class=\"tab\" role=\"tab\" id=\"t-links\" data-t=\"links\" aria-selected=\"${tab==='links'}\">Links (${nLk})</button></div>")
rep("tab==='sc'?scHTML(b):talHTML(b)}", "tab==='sc'?scHTML(b):tab==='links'?linksTab(b):talHTML(b)}")
open(P, 'w', encoding='utf-8').write(h)
