#!/usr/bin/env python3
"""One-time upgrade of the Bot Database page (index.html), 2026-12-13:
- tier view: Option B tiles (portrait with the name on it, rarity frame)
- new List view (Tiers | List switch), list sorted A to Z / Rarity / Tier, with group headings
- phone: opening a bot adds a history step, so swipe back / Back closes the panel
Safe to re-run: it refuses to patch twice.
"""
import sys, os
P = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../site', 'index.html')
h = open(P, encoding='utf-8').read()
if 'id="vw"' in h:
    print('already upgraded'); sys.exit(0)


def sub(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:80], h.count(old))
    h = h.replace(old, new)


CSS = """
/* 2026-12-13: view switch, list view, Option B tiles */
.vw{display:inline-flex;padding:4px;gap:4px;border:1.5px solid var(--line);border-radius:12px;background:#0b1430}
.vw button{min-height:38px;padding:0 16px;border:0;border-radius:9px;background:transparent;color:var(--soft);font:800 14px Montserrat,sans-serif;cursor:pointer}
.vw button[aria-pressed=true]{background:var(--cyan);color:#06122e}
.sortg{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.sortg[hidden]{display:none}
.sortg>span{font-size:13px;color:var(--soft);margin-right:2px}
.tier .cards{display:flex;flex-wrap:wrap;gap:10px}
.tier .card{position:relative;width:108px;height:108px;min-height:0;padding:0;display:block;border:3px solid var(--rc);border-radius:16px;overflow:hidden;background:#0b1024}
.tier .card img{width:100%;height:100%;border:0;display:block;object-fit:cover}
.tier .card .nm{position:absolute;left:0;right:0;bottom:0;padding:18px 4px 6px;background:linear-gradient(transparent,rgba(5,8,18,.92) 55%);color:#fff;font:800 11.5px/1.15 Montserrat,sans-serif;text-align:center;overflow-wrap:normal}
.tier .card .hit{position:absolute;left:4px;right:4px;top:4px;margin:0;padding:2px 5px;border-radius:6px;background:rgba(5,8,18,.88);font:700 10.5px/1.2 Montserrat,sans-serif;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tier .card[aria-current=true]{box-shadow:0 0 0 3px var(--cyan),0 0 18px rgba(95,230,255,.55)}
.lst{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px}
.lst .card{padding-right:46px}
.lst .tc{position:absolute;right:8px;top:8px;min-width:30px;height:24px;padding:0 6px;border-radius:7px;color:#06122e;font:italic 900 13px/24px Montserrat,sans-serif;text-align:center}
.lg{grid-column:1/-1;margin:10px 0 0;font:italic 900 18px Montserrat,sans-serif;color:var(--soft);display:flex;align-items:center;gap:10px}
.lg:first-child{margin-top:0}
.lg::after{content:"";flex:1;height:1.5px;background:var(--line)}
@media(max-width:600px){.tier .card{width:92px;height:92px;border-radius:13px;border-width:2.5px}.tier .card .nm{font-size:10.5px;padding-top:14px}.tier .cards{gap:7px}.lst{grid-template-columns:minmax(0,1fr)}}
"""
sub('</style>', CSS + '</style>')

# tools row: view switch + sort chips
sub('<span class="count" id="count"></span>',
    '<div class="vw" id="vw" role="group" aria-label="View"><button type="button" data-view="tiers" aria-pressed="true">Tiers</button>'
    '<button type="button" data-view="list" aria-pressed="false">List</button></div>'
    '<div class="sortg" id="sortg" role="group" aria-label="Sort" hidden><span>Sort</span>'
    '<button type="button" class="chip" data-sort="az" aria-pressed="true">A to Z</button>'
    '<button type="button" class="chip" data-sort="rarity" aria-pressed="false">Rarity</button>'
    '<button type="button" class="chip" data-sort="tier" aria-pressed="false">Tier</button></div>'
    '<span class="count" id="count"></span>')
sub('<section id="roster" aria-label="Roster by tier"></section>', '<section id="roster" aria-label="Bots"></section>')

# roster rendering
start = h.index('function renderRoster(){')
end = h.index('\n}\n', start) + 3
NEW = r"""let view='tiers',sortBy='az';
try{view=localStorage.getItem('tew-view')==='list'?'list':'tiers';sortBy=localStorage.getItem('tew-sort')||'az'}catch(e){}
if(!['az','rarity','tier'].includes(sortBy))sortBy='az';
const SHY={Thundercracker:'Thunder&shy;cracker',Motormaster:'Motor&shy;master',Bonecrusher:'Bone&shy;crusher',Trailbreaker:'Trail&shy;breaker',Cliffjumper:'Cliff&shy;jumper',Sunstreaker:'Sun&shy;streaker'};
const TORD=['SS','S','A','B','C','D'],RORD=['Myth','Legendary','Epic'];
function tileHTML(b){const h=hitOf(b),a=AV[b.id];return`<button class="card" id="c-${b.id}" data-id="${b.id}" style="--rc:${RC[b.r]}" aria-current="${cur&&cur.id===b.id}" aria-label="${esc(b.n)}">${a?`<img src="${a}" alt="" width="108" height="108" loading="lazy">`:''}<span class="nm">${SHY[b.n]||esc(b.n)}</span>${h?`<span class="hit">in ${esc(h)}</span>`:''}</button>`}
function rowHTML(b){const h=hitOf(b),a=AV[b.id];const inner=`<span class="nm">${esc(b.n)}</span><span class="mt"><i class="dot" style="background:${TRC[b.tr]}"></i>${b.tr}<br><span class="sep"> · </span>${b.c} · <em>${b.r}</em></span>${h?`<span class="hit">in ${esc(h)}</span>`:''}`;return`<button class="card${a?' av':''}" id="c-${b.id}" data-id="${b.id}" style="--rc:${RC[b.r]}" aria-current="${cur&&cur.id===b.id}">${a?`<img src="${a}" alt="" width="56" height="56" loading="lazy"><span class="tx">${inner}</span>`:inner}<span class="tc" style="background:${TIERC[b.t]}" aria-label="Tier ${b.t}">${b.t}</span></button>`}
function renderRoster(){
  const vis=bots.filter(visible);
  document.getElementById('count').textContent=`${vis.length} of ${bots.length} bots`;
  document.querySelectorAll('#vw button').forEach(x=>x.setAttribute('aria-pressed',x.dataset.view===view));
  document.querySelectorAll('#sortg .chip').forEach(x=>x.setAttribute('aria-pressed',x.dataset.sort===sortBy));
  document.getElementById('sortg').hidden=view!=='list';
  const R=document.getElementById('roster');
  if(!vis.length){R.innerHTML='<div class="empty">No bot matches. Try another word or clear the filters.</div>';return}
  if(view==='tiers'){
    R.innerHTML=TORD.map(t=>{const list=vis.filter(b=>b.t===t);if(!list.length)return'';return`<div class="tier"><div class="tl" style="background:${TIERC[t]}" aria-label="Tier ${t}">${t}</div><div class="cards">${list.map(tileHTML).join('')}</div></div>`}).join('');
    return;
  }
  const byName=(a,b)=>a.n.localeCompare(b.n);
  if(sortBy==='az'){R.innerHTML=`<div class="lst">${vis.slice().sort(byName).map(rowHTML).join('')}</div>`;return}
  const groups=sortBy==='tier'?TORD.map(t=>[`Tier ${t}`,vis.filter(b=>b.t===t)]):RORD.map(r=>[r,vis.filter(b=>b.r===r)]);
  R.innerHTML=`<div class="lst">${groups.filter(g=>g[1].length).map(([lab,list])=>`<h3 class="lg">${esc(lab)} <small>${list.length}</small></h3>${list.sort(byName).map(rowHTML).join('')}`).join('')}</div>`;
}
document.getElementById('vw').addEventListener('click',e=>{const x=e.target.closest('[data-view]');if(!x)return;view=x.dataset.view;try{localStorage.setItem('tew-view',view)}catch(e){}renderRoster()});
document.getElementById('sortg').addEventListener('click',e=>{const x=e.target.closest('[data-sort]');if(!x)return;sortBy=x.dataset.sort;try{localStorage.setItem('tew-sort',sortBy)}catch(e){}renderRoster()});
"""
h = h[:start] + NEW + h[end:]

# phone: history step when the bot panel opens; Back / swipe closes it
sub("if(user){if(location.hash!=='#'+id)history.replaceState(null,'','#'+id);if(narrow.matches){dos.classList.add('open');document.body.classList.add('lock')}}",
    "if(user){if(narrow.matches){if(!(history.state&&history.state.dos))history.pushState({dos:1},'','#'+id);else history.replaceState({dos:1},'','#'+id);dos.classList.add('open');document.body.classList.add('lock')}else if(location.hash!=='#'+id)history.replaceState(null,'','#'+id)}")
sub("if(e.target.id==='close'){dos.classList.remove('open');",
    "if(e.target.id==='close'){if(history.state&&history.state.dos){history.back();return}dos.classList.remove('open');")
sub("if(e.key==='Escape'&&dos.classList.contains('open')){",
    "if(e.key==='Escape'&&dos.classList.contains('open')){if(history.state&&history.state.dos){history.back();return}")
sub("window.addEventListener('hashchange',()=>open(location.hash.slice(1),false));",
    "window.addEventListener('hashchange',()=>open(location.hash.slice(1),false));\n"
    "window.addEventListener('popstate',e=>{if(!(e.state&&e.state.dos)&&dos.classList.contains('open')){dos.classList.remove('open');document.body.classList.remove('lock');const c=document.getElementById('c-'+(cur&&cur.id));if(c)c.focus({preventScroll:true})}});")

open(P, 'w', encoding='utf-8').write(h)
print('upgraded', P)
