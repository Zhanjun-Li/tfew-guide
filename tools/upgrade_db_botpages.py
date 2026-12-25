"""One-off patch (2026-12-25): the Bot Database no longer opens a side panel.
Every bot card is a link to its own page /bots/<id>/; old #<id> links redirect there; filters, search,
view and scroll come back when the visitor returns. Marker: /*botnav*/"""
import sys
p = sys.argv[1] if len(sys.argv) > 1 else '../site/index.html'
s = open(p).read()
if '/*botnav*/' in s:
    sys.exit('already patched')
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:80]); s = s.replace(a, b)
# cards become links
rep('return`<button class="card" id="c-${b.id}" data-id="${b.id}"', 'return`<a class="card" href="/bots/${b.id}/" id="c-${b.id}" data-id="${b.id}"')
rep("${h?`<span class=\"hit\">in ${esc(h)}</span>`:''}</button>`}\nfunction rowHTML", "${h?`<span class=\"hit\">in ${esc(h)}</span>`:''}</a>`}\nfunction rowHTML")
rep('return`<button class="card${a?\' av\':\'\'}" id="c-${b.id}" data-id="${b.id}"', 'return`<a class="card${a?\' av\':\'\'}" href="/bots/${b.id}/" id="c-${b.id}" data-id="${b.id}"')
rep('aria-label="Tier ${b.t}">${b.t}</span></button>`}', 'aria-label="Tier ${b.t}">${b.t}</span></a>`}')
# clicks: let the link navigate; bots inside Links open that bot's page at its Links
rep("const c=e.target.closest('.card');if(c){open(c.dataset.id,true);return}const lb=e.target.closest('[data-bot]');if(lb){openLinks(lb.dataset.bot);return}",
    "const c=e.target.closest('.card');if(c){saveDB();return}const lb=e.target.closest('[data-bot]');if(lb){saveDB();location.href='/bots/'+lb.dataset.bot+'/#links';return}")
# old #bot links go to the bot page
rep("window.addEventListener('hashchange',()=>open(location.hash.slice(1),false));",
    "window.addEventListener('hashchange',()=>{const h=location.hash.slice(1);if(bots.some(b=>b.id===h))location.replace('/bots/'+h+'/')});")
rep("renderRoster();\nopen(bots.some(b=>b.id===location.hash.slice(1))?location.hash.slice(1):'optimus-prime',false);\n",
    """{const h=location.hash.slice(1);if(h&&bots.some(b=>b.id===h))location.replace('/bots/'+h+'/')}
const back=(()=>{try{const n=performance.getEntriesByType('navigation')[0];if(n&&n.type==='back_forward')return true;const r=document.referrer&&new URL(document.referrer);return!!(r&&r.origin===location.origin&&r.pathname.startsWith('/bots/'))}catch(e){return false}})();
let saved=null;if(back){try{saved=JSON.parse(sessionStorage.getItem('tew-db')||'null')}catch(e){}}
if(saved){for(const k in sel){sel[k]=new Set((saved.sel&&saved.sel[k])||[]);sel[k].forEach(v=>{const c=document.getElementById('f-'+k+'-'+slug(v));if(c)c.setAttribute('aria-pressed','true')})}
  q=saved.q||'';document.getElementById('q').value=saved.qv||'';if(saved.view)view=saved.view;if(saved.sortBy)sortBy=saved.sortBy;if(saved.eff&&K[saved.eff]){eff=saved.eff;feff.value=eff;feff.classList.toggle('on',true)}fcount()}
renderRoster();
if(saved&&saved.y)requestAnimationFrame(()=>scrollTo(0,saved.y));
""")
# save the state whenever the visitor leaves the page
rep("function openLinks(id){", "function saveDB(){try{const o={};for(const k in sel)o[k]=[...sel[k]];sessionStorage.setItem('tew-db',JSON.stringify({sel:o,q,qv:document.getElementById('q').value,view,sortBy,eff,y:scrollY}))}catch(e){}}\naddEventListener('pagehide',saveDB);\nfunction openLinks(id){")
css = ("/*botnav*/main{grid-template-columns:minmax(0,1fr)!important}.dos{display:none!important}"
       "a.card{text-decoration:none;color:var(--ink);font-weight:inherit}a.card:hover{transform:translateY(-2px)}\n")
i = s.index('</style>'); s = s[:i] + css + s[i:]
open(p, 'w').write(s)
print('patched')
