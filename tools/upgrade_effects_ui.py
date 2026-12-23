"""One-off patch (2026-12-21): Effect filter + keyword chips in the Bot Database page (site/index.html).
The data (D.K, D.KC, D.E, D.EC) is put in by build.py from glossary.json and effects.json."""
import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'index.html')
s = open(p, encoding='utf-8').read()
assert '/*kw*/' not in s, 'already patched'


def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)


rep('@media(max-width:600px){.lv{grid-template-columns:56px minmax(0,1fr)}}\n</style>',
    '''@media(max-width:600px){.lv{grid-template-columns:56px minmax(0,1fr)}}
/*kw*/.fg select{height:34px;max-width:100%;padding:0 30px 0 12px;border-radius:17px;border:1.5px solid var(--line);background:#0b1024 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%23a9b9dc' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 11px center/11px 8px;color:var(--ink);font:700 13px Montserrat,sans-serif;appearance:none;-webkit-appearance:none;cursor:pointer}
.fg select.on{border-color:var(--cyan);color:var(--cyan)}
.fg .glink{font:700 12.5px Montserrat,sans-serif;color:var(--cyan)}
.kws{display:flex;flex-wrap:wrap;gap:5px;padding:9px 12px 2px}
.kw{display:inline-flex;align-items:center;gap:4px;height:24px;padding:0 9px;border-radius:12px;border:1px solid color-mix(in srgb,var(--k) 55%,transparent);background:color-mix(in srgb,var(--k) 12%,transparent);color:color-mix(in srgb,var(--k) 70%,#fff);font:700 11.5px/1 Montserrat,sans-serif;cursor:pointer}
.kw small{font:600 10.5px Montserrat,sans-serif;opacity:.75}
.kw:hover{border-color:var(--k)}
.kw.on,.kw[aria-expanded=true]{background:var(--k);border-color:var(--k);color:#0b0e17}
.kwd{margin:8px 12px 4px;padding:10px 12px;border-radius:10px;background:#0a1230;border:1px solid var(--line);border-left:3px solid var(--k);font-size:13.5px;line-height:1.5}
.kwd b{color:color-mix(in srgb,var(--k) 70%,#fff)}
.kwd .ka{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:6px}
.kwd .ka a,.kwd .ka button{font:700 12.5px Montserrat,sans-serif;color:var(--cyan);background:none;border:0;padding:0;cursor:pointer;text-decoration:underline}
.ef .kws{padding:6px 0 0}.ef .kwd{margin:8px 0 2px}
/*/kw*/
</style>''')
rep("const skills={};for(const s of D.S){(skills[s[0]]=skills[s[0]]||[]).push(s)}",
    """const skills={};for(const s of D.S){(skills[s[0]]=skills[s[0]]||[]).push(s)}
const K=D.K||{},KCOL={control:'#ff9a3c',dot:'#ff6b6b',debuff:'#ff7ad9',buff:'#b9ff3a',sustain:'#4fd18b',protect:'#4da3ff',energy:'#ffe34d',offense:'#ff4d5e',mech:'#c3cbe0'};
const EK=(b,sk)=>((D.E||{})[b+'|'+sk]||[]),ECK=b=>((D.EC||{})[b]||[]);
let eff='';try{const p=new URLSearchParams(location.search).get('effect');if(p&&K[p])eff=p}catch(e){}""")
rep("for(const b of bots){const sc=D.SC[b.n],tl=D.T[b.n];b.text=[",
    "for(const b of bots){b.kw=new Set;for(const s of new Set((skills[b.n]||[]).map(s=>s[2])))for(const t of EK(b.n,s))b.kw.add(t[0]);for(const t of ECK(b.n))b.kw.add(t[0]);const sc=D.SC[b.n],tl=D.T[b.n];b.text=[...[...b.kw].map(k=>K[k][0]),")
rep("""`<div class="fg" role="group" aria-label="${FL[k]}"><span>${FL[k]}</span>${F[k].map(v=>`<button class="chip" id="f-${k}-${slug(v)}" data-k="${k}" data-v="${v}" aria-pressed="false">${dotFor(k,v)}${v}</button>`).join('')}</div>`).join('')+`<button class="reset" id="reset">Clear filters</button>`;""",
    """`<div class="fg" role="group" aria-label="${FL[k]}"><span>${FL[k]}</span>${F[k].map(v=>`<button class="chip" id="f-${k}-${slug(v)}" data-k="${k}" data-v="${v}" aria-pressed="false">${dotFor(k,v)}${v}</button>`).join('')}</div>`).join('')+`<div class="fg" role="group" aria-label="Effect"><span>Effect</span><select id="feff" aria-label="Filter by effect"><option value="">Any effect</option>${(D.KC||[]).map(([c,n])=>`<optgroup label="${esc(n)}">${Object.keys(K).filter(k=>K[k][1]===c&&bots.some(b=>b.kw.has(k))).map(k=>`<option value="${k}">${esc(K[k][0])}</option>`).join('')}</optgroup>`).join('')}</select><a class="glink" href="/glossary/">What do these mean?</a></div><button class="reset" id="reset">Clear filters</button>`;
const feff=document.getElementById('feff');feff.value=eff;feff.classList.toggle('on',!!eff);
feff.addEventListener('change',()=>setEff(feff.value));
function setEff(k){eff=k&&K[k]?k:'';feff.value=eff;feff.classList.toggle('on',!!eff);fcount();try{const u=new URL(location.href);eff?u.searchParams.set('effect',eff):u.searchParams.delete('effect');history.replaceState(history.state,'',u)}catch(e){}renderRoster();if(cur)renderDos()}""")
rep("const fcount=()=>{let n=0;for(const k in sel)n+=sel[k].size;",
    "const fcount=()=>{let n=eff?1:0;for(const k in sel)n+=sel[k].size;")
rep("""if(e.target.id==='reset'){for(const k in sel)sel[k].clear();fEl.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed','false'));document.getElementById('q').value='';q='';fcount();renderRoster()}""",
    """if(e.target.id==='reset'){for(const k in sel)sel[k].clear();fEl.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed','false'));document.getElementById('q').value='';q='';setEff('')}""")
rep("function hitOf(b){if(q.length<2||b.n.toLowerCase().includes(q))return'';",
    "function hitOf(b){if(eff&&q.length<2){const s=[...new Set((skills[b.n]||[]).map(s=>s[2]))].find(s=>EK(b.n,s).some(t=>t[0]===eff));return s||(ECK(b.n).some(t=>t[0]===eff)?'Supercharge':'')}if(q.length<2||b.n.toLowerCase().includes(q))return'';")
rep("function visible(b){for(const k in sel)if(sel[k].size&&!sel[k].has(b[k]))return false;",
    "function visible(b){if(eff&&!b.kw.has(eff))return false;for(const k in sel)if(sel[k].size&&!sel[k].has(b[k]))return false;")
rep("function skillsHTML(b){",
    """const kwHTML=(list,id)=>list.length?`<div class="kws">${list.map(([k,lv])=>K[k]?`<button type="button" class="kw${k===eff?' on':''}" style="--k:${KCOL[K[k][1]]}" data-kw="${k}" data-box="${id}" aria-expanded="false">${esc(K[k][0])}${lv>1?`<small>Lv.${lv}+</small>`:''}</button>`:'').join('')}</div><div class="kwd" id="${id}" hidden></div>`:'';
function skillsHTML(b){""")
rep("""<h3>${hl(g.name)}</h3>${g.tag?`<span class="tg">${esc(g.tag)}</span>`:''}</div>${g.lv.map(""",
    """<h3>${hl(g.name)}</h3>${g.tag?`<span class="tg">${esc(g.tag)}</span>`:''}</div>${kwHTML(EK(b.n,g.name),'kd-'+slug(g.name))}${g.lv.map(""")
rep("""${s.e.map((e,i)=>`<div class="ef"><span>Lv.${[1,10,20,30][i]}</span><div>${hl(e)}</div></div>`).join('')}`;""",
    """${s.e.map((e,i)=>`<div class="ef"><span>Lv.${[1,10,20,30][i]}</span><div>${hl(e)}${kwHTML(ECK(b.n).filter(t=>t[1].includes(i)).map(t=>[t[0],1]),'kd-sc'+i)}</div></div>`).join('')}`;""")
rep("""dos.addEventListener('click',e=>{const t=e.target.closest('.tab');""",
    """dos.addEventListener('click',e=>{const c=e.target.closest('.kw');if(c){const box=document.getElementById(c.dataset.box),k=c.dataset.kw,o=c.getAttribute('aria-expanded')!=='true';dos.querySelectorAll('.kw[data-box="'+c.dataset.box+'"]').forEach(x=>x.setAttribute('aria-expanded','false'));if(o){const d=K[k];box.style.setProperty('--k',KCOL[d[1]]);box.innerHTML=`<b>${esc(d[0])}</b>: ${esc(d[2])}<div class="ka"><button type="button" data-feff="${k}">${eff===k?'Clear this filter':'Show every bot with '+esc(d[0])}</button><a href="/glossary/#${k}">Open the glossary</a></div>`;box.hidden=false;c.setAttribute('aria-expanded','true')}else box.hidden=true;return}const fb=e.target.closest('[data-feff]');if(fb){const k=fb.dataset.feff;setEff(eff===k?'':k);if(eff&&dos.classList.contains('open')){if(history.state&&history.state.dos){history.back()}else{dos.classList.remove('open');document.body.classList.remove('lock')}}return}const t=e.target.closest('.tab');""")
rep("Skill text recorded from the game in December 2026.",
    "Skill text recorded from the game in December 2026. Effect tags are based on a skill sheet shared by Thunder, R5 of Forged.")
open(p, 'w', encoding='utf-8').write(s)
print('patched')
