#!/usr/bin/env python3
"""One-time upgrade of the Team Builder (tier-maker/index.html), 2026-12-13:
- spots laid out like the game: front row 2 · 1, back row 5 · 4 · 3 (slot index i = position i+1, so saved teams and share codes keep working)
- drag and drop with mouse and touch: pool -> spot, spot -> spot (swap), spot -> outside the formation (remove); tapping still works
- the exported image uses the same layout and numbers
- switching between Tier Maker and Team Builder adds a history step (Back / swipe returns to the other tab)
"""
import sys, os
P = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '../site', 'tier-maker', 'index.html')
h = open(P, encoding='utf-8').read()
if 'tmdrag' in h:
    print('already upgraded'); sys.exit(0)


def sub(old, new, count=1):
    global h
    assert h.count(old) == count, (old[:90], h.count(old))
    h = h.replace(old, new)


CSS = """
/* 2026-12-13: game positions + drag and drop */
.slot .pn{position:absolute;z-index:1;right:6px;top:calc(var(--s) - 32px);min-width:24px;height:24px;padding:0 5px;border-radius:7px;background:rgba(5,8,18,.85);color:var(--cyan);font:900 14px/24px Montserrat,sans-serif;text-align:center}
.slot .ph3{color:var(--cyan);opacity:.55;font:italic 900 44px/1 Montserrat,sans-serif}
.slot.over{border-style:solid;border-color:var(--cyan);box-shadow:0 0 0 3px rgba(95,230,255,.35),0 0 22px rgba(95,230,255,.4);background:#14204a}
.slot.full{cursor:grab}
.slot.lift{opacity:.3}
#v-tm .tile,#v-tm .slot{-webkit-touch-callout:none}
body.tmdrag,body.tmdrag *{cursor:grabbing!important}
body.tmrm .form{box-shadow:inset 0 0 0 2px #ff4d5e}
body.tmrm .pool{box-shadow:0 0 0 2px #ff4d5e}
.rmtip{position:fixed;z-index:51;left:50%;bottom:18px;transform:translateX(-50%);padding:8px 14px;border-radius:10px;background:#ff4d5e;color:#fff;font:800 14px Montserrat,sans-serif;pointer-events:none;display:none}
body.tmrm .rmtip{display:block}
@media(max-width:700px){#v-tm:not([hidden]){display:flex;flex-direction:column}#v-tm .squad{display:contents}#v-tm .sum{order:5;margin-top:16px}#v-tm .hint{order:6}}
"""
sub('</style>', CSS + '</style>')

# layout + labels
sub("const slotHTML=i=>{const id=team.slots[i],lab=i<2?`Front ${i+1}`:`Back ${i-1}`;",
    "const slotHTML=i=>{const id=team.slots[i],lab=`Position ${i+1} (${i<2?'front':'back'} row)`;")
sub("""<span class="ph3">+</span><span class="sn" style="color:var(--soft)">${lab}</span>""",
    """<span class="ph3">${i+1}</span><span class="sn" style="color:var(--soft)">${i<2?'Front':'Back'}</span>""")
sub("""aria-label="${lab}: ${esc(b.name)}">${AV[id]?`<img src="${AV[id]}" alt="">`:''}""",
    """aria-label="${lab}: ${esc(b.name)}"><span class="pn">${i+1}</span>${AV[id]?`<img src="${AV[id]}" alt="" draggable="false">`:''}""")
sub("""<div class="lane">${[0,1].map(slotHTML).join('')}</div><p class="lt" style="margin-top:14px">Back row</p><div class="lane">${[2,3,4].map(slotHTML).join('')}</div>""",
    """<div class="lane">${[1,0].map(slotHTML).join('')}</div><p class="lt" style="margin-top:14px">Back row</p><div class="lane">${[4,3,2].map(slotHTML).join('')}</div>""")
sub('<p class="hint">Tap a bot to add it to the next empty spot. Tap a spot first to choose where it goes; tap two spots to swap them; ✕ removes a bot.</p>',
    '<p class="hint">Spots are numbered like the game: front row 2 · 1, back row 5 · 4 · 3. Drag a bot onto a spot, drag between spots to swap, or drag it out of the formation to remove it. Tapping works too: tap a bot to fill the next empty spot, tap a spot first to choose where it goes, tap two spots to swap, ✕ removes.</p>\n<div class="rmtip" id="rmtip">Drop here to remove</div>')

# exported image: same visual order + numbers
sub("team.slots.forEach((id,i)=>{const r=i<2?0:1,k=i<2?i:i-2,n=i<2?2:3,cx=cell(n,k),cy=rowY[r];",
    "team.slots.forEach((id,i)=>{const r=i<2?0:1,k=i<2?1-i:4-i,n=i<2?2:3,cx=cell(n,k),cy=rowY[r];const num=()=>{x.save();x.fillStyle='rgba(5,8,18,.85)';x.fillRect(cx+T-48,cy+T-44,40,36);x.fillStyle='#5fe6ff';x.font='900 24px Montserrat, sans-serif';x.textAlign='center';x.fillText(String(i+1),cx+T-28,cy+T-25);x.restore()};")
sub("if(!id){x.strokeStyle='#2a3558';x.setLineDash([10,8]);x.lineWidth=3;x.strokeRect(cx,cy,T,T);x.setLineDash([]);return}\n    portrait(x,id,cx,cy,T,false);",
    "if(!id){x.strokeStyle='#2a3558';x.setLineDash([10,8]);x.lineWidth=3;x.strokeRect(cx,cy,T,T);x.setLineDash([]);x.save();x.fillStyle='rgba(95,230,255,.5)';x.font='italic 900 72px Montserrat, sans-serif';x.textAlign='center';x.fillText(String(i+1),cx+T/2,cy+T/2);x.restore();return}\n    portrait(x,id,cx,cy,T,false);num();")

# tab switch adds a history step
sub("try{history.replaceState(null,'',location.pathname+(mode==='tm'?'#team':'#tiers'))}catch(e){}renderAll()});",
    "try{const nh=mode==='tm'?'#team':'#tiers';if(location.hash!==nh)history.pushState(null,'',location.pathname+nh)}catch(e){}renderAll()});")

# drag and drop (mouse via pointer events; touch via a short press, so normal scrolling still works)
DRAG = r"""
/* ---------- team builder drag and drop ---------- */
{
const vtm=document.getElementById('v-tm');let td=null,suppress=0;
const slotAt=(x,y)=>{const el=document.elementFromPoint(x,y);return el&&el.closest('#form [data-slot]')};
const inForm=(x,y)=>{const el=document.elementFromPoint(x,y);return !!(el&&el.closest('#form'))};
function tdStart(src,x,y){
  const fromSlot=src.dataset.slot!=null?+src.dataset.slot:null,id=fromSlot!=null?team.slots[fromSlot]:src.dataset.id;if(!id)return false;
  const r=(fromSlot!=null?src.querySelector('img'):src).getBoundingClientRect(),sz=Math.min(r.width,96);
  const g=document.createElement('div');g.className='tile ghost';g.style.cssText=`--rc:${RC[BY[id].rarity]};width:${sz}px;height:${sz}px`;g.innerHTML=AV[id]?`<img src="${AV[id]}" alt="">`:`<span class="tx">${esc(BY[id].name)}</span>`;document.body.appendChild(g);
  td={id,fromSlot,g,sz,over:null,on:true};selSlot=null;document.querySelectorAll('#form .slot.sel').forEach(s=>s.classList.remove('sel'));
  src.classList.add(fromSlot!=null?'lift':'dragging');td.src=src;document.body.classList.add('tmdrag');tdMove(x,y);if(navigator.vibrate)try{navigator.vibrate(12)}catch(e){}return true}
function tdMove(x,y){if(!td)return;td.x=x;td.y=y;if(!td.raf)td.raf=requestAnimationFrame(tdScroll);td.g.style.transform=`translate(${x-td.sz/2}px,${y-td.sz/2}px) rotate(-3deg)`;
  const s=slotAt(x,y);if(td.over&&td.over!==s)td.over.classList.remove('over');td.over=s;if(s)s.classList.add('over');
  document.body.classList.toggle('tmrm',td.fromSlot!=null&&!s&&!inForm(x,y))}
function tdEnd(x,y,ok){if(!td)return;const d=td;td=null;d.g.remove();d.src.classList.remove('lift','dragging');if(d.over)d.over.classList.remove('over');document.body.classList.remove('tmdrag','tmrm');suppress=Date.now();
  if(!ok)return;const s=slotAt(x,y);
  if(s){const i=+s.dataset.slot;if(d.fromSlot!=null){if(i!==d.fromSlot)[team.slots[i],team.slots[d.fromSlot]]=[team.slots[d.fromSlot],team.slots[i]]}
    else{const at=team.slots.indexOf(d.id);if(at>-1&&at!==i){team.slots[at]=team.slots[i];team.slots[i]=d.id}else if(at<0)team.slots[i]=d.id}
    saveT();renderTeam();return}
  if(d.fromSlot!=null&&!inForm(x,y)){team.slots[d.fromSlot]=null;saveT();renderTeam();toast(BY[d.id].name+' removed from the team.')}}
function tdScroll(){if(!td)return;td.raf=0;const e=70,y=td.y,v=y<e?-(e-y)/3:y>innerHeight-e?(y-(innerHeight-e))/3:0;if(v){scrollBy(0,v);const s=slotAt(td.x,td.y);if(td.over&&td.over!==s)td.over.classList.remove('over');td.over=s;if(s)s.classList.add('over');td.raf=requestAnimationFrame(tdScroll)}}
const srcOf=e=>{if(e.target.closest('[data-rm]'))return null;const s=e.target.closest('#form .slot.full');if(s)return s;return e.target.closest('#tpool .tile')};
/* mouse and pen */
let pm=null;
vtm.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'||e.button!==0)return;const src=srcOf(e);if(!src)return;pm={src,x:e.clientX,y:e.clientY}});
window.addEventListener('pointermove',e=>{if(!pm)return;if(!td){if(Math.hypot(e.clientX-pm.x,e.clientY-pm.y)<6)return;if(!tdStart(pm.src,e.clientX,e.clientY)){pm=null;return}}tdMove(e.clientX,e.clientY)});
window.addEventListener('pointerup',e=>{if(pm&&td)tdEnd(e.clientX,e.clientY,true);pm=null});
window.addEventListener('pointercancel',()=>{if(pm&&td)tdEnd(0,0,false);pm=null});
/* touch: hold for a moment, then drag */
let tt=null;
vtm.addEventListener('touchstart',e=>{if(e.touches.length!==1)return;const src=srcOf(e);if(!src)return;const t=e.touches[0];
  tt={src,x:t.clientX,y:t.clientY,timer:setTimeout(()=>{if(tt&&tdStart(tt.src,tt.x,tt.y))tt.live=true},220)}},{passive:true});
document.addEventListener('touchmove',e=>{if(!tt)return;const t=e.touches[0];
  if(!tt.live){if(Math.hypot(t.clientX-tt.x,t.clientY-tt.y)>8){clearTimeout(tt.timer);tt=null}else{tt.x=t.clientX;tt.y=t.clientY}return}
  e.preventDefault();tt.x=t.clientX;tt.y=t.clientY;tdMove(t.clientX,t.clientY)},{passive:false});
document.addEventListener('touchend',e=>{if(!tt)return;clearTimeout(tt.timer);if(tt.live){e.preventDefault();tdEnd(tt.x,tt.y,true)}tt=null},{passive:false});
document.addEventListener('touchcancel',()=>{if(!tt)return;clearTimeout(tt.timer);if(tt.live)tdEnd(0,0,false);tt=null});
vtm.addEventListener('contextmenu',e=>{if(e.target.closest('#form .slot,#tpool .tile'))e.preventDefault()});
/* a drop is not also a tap */
vtm.addEventListener('click',e=>{if(Date.now()-suppress<120){e.stopImmediatePropagation();e.preventDefault()}},true);
}
"""
sub("\n/* ---------- start ---------- */", DRAG + "\n/* ---------- start ---------- */")

open(P, 'w', encoding='utf-8').write(h)
print('upgraded', P)
