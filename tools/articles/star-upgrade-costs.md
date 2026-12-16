<style>
.starcalc{display:flex;flex-wrap:wrap;gap:12px 16px;align-items:flex-end;padding:18px;border:1.5px solid var(--line,#283257);border-radius:14px;background:rgba(5,8,18,.45);margin:14px 0 8px}
.starcalc label{display:flex;flex-direction:column;gap:6px;font:800 12px Montserrat,sans-serif;color:#8f9bb8;text-transform:uppercase;letter-spacing:.06em;flex:1 1 180px}
.starcalc select{height:44px;border-radius:10px;border:1.5px solid #3a4670;background:#0c1022;color:#fff;font:700 15px Montserrat,sans-serif;padding:0 10px}
.scout{flex:1 1 100%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:4px}
.scout div{border:1.5px solid #283257;border-radius:12px;padding:12px 10px;text-align:center;background:#0c1022}
.scout b{display:block;font:900 italic 28px Montserrat,sans-serif;color:#ffe34d}
.scout small{display:block;font:700 12px Montserrat,sans-serif;color:#8f9bb8;margin-top:2px}
.scwarn{grid-column:1/-1;margin:0;color:#ff9a3c;font-weight:700}
.startable td:nth-child(n+2),.startable th:nth-child(n+2){text-align:right;white-space:nowrap}
.startable td:first-child{white-space:nowrap}
.st{display:inline-block;min-width:76px;letter-spacing:1px}.st.p{color:#b57bff}.st.y{color:#ffe34d}.st.r{color:#ff4d5e}.st.o{color:#ff9a3c}
@media(max-width:600px){.scout b{font-size:22px}.st{display:none}.body .startable{font-size:12.5px;min-width:0}.startable th,.startable td{white-space:normal!important}.startable th,.startable td{padding:8px 6px!important}.startable th{font-size:10px;letter-spacing:.04em}}
</style>

Every copy of a bot you recruit turns into **20 shards**. Stars cost shards, and the price goes up each time the star colour changes: **20** per purple star, **40** per yellow star, **70** per red star and **120** for the first orange star.

On a **UP Recruit**, the featured bot is guaranteed every **40 pulls** (pity), and each guaranteed copy is 20 shards. So the number of copies you need tells you the most pulls it can take.

## Star cost calculator

<div class="starcalc" id="starcalc">
<label>Current star<select id="sc-from"></select></label>
<label>Target star<select id="sc-to"></select></label>
<div class="scout" id="sc-out" aria-live="polite"></div>
</div>

## Full table

<table class="startable">
<thead><tr><th>Star</th><th>Shards</th><th>Total shards</th><th>Copies</th><th>Pulls at pity</th></tr></thead>
<tbody>
<tr><td>Unlock (0 stars)</td><td>20</td><td>20</td><td>1</td><td>40</td></tr>
<tr><td><span class="st p">★</span> 1 Purple</td><td>20</td><td>40</td><td>2</td><td>80</td></tr>
<tr><td><span class="st p">★★</span> 2 Purple</td><td>20</td><td>60</td><td>3</td><td>120</td></tr>
<tr><td><span class="st p">★★★</span> 3 Purple</td><td>20</td><td>80</td><td>4</td><td>160</td></tr>
<tr><td><span class="st p">★★★★</span> 4 Purple</td><td>20</td><td>100</td><td>5</td><td>200</td></tr>
<tr><td><span class="st p">★★★★★</span> 5 Purple</td><td>20</td><td>120</td><td>6</td><td>240</td></tr>
<tr><td><span class="st y">★</span> 1 Yellow</td><td>40</td><td>160</td><td>8</td><td>320</td></tr>
<tr><td><span class="st y">★★</span> 2 Yellow</td><td>40</td><td>200</td><td>10</td><td>400</td></tr>
<tr><td><span class="st y">★★★</span> 3 Yellow</td><td>40</td><td>240</td><td>12</td><td>480</td></tr>
<tr><td><span class="st r">★</span> 1 Red</td><td>70</td><td>310</td><td>16</td><td>640</td></tr>
<tr><td><span class="st r">★★</span> 2 Red</td><td>70</td><td>380</td><td>19</td><td>760</td></tr>
<tr><td><span class="st r">★★★</span> 3 Red</td><td>70</td><td>450</td><td>23</td><td>920</td></tr>
<tr><td><span class="st r">★★★★</span> 4 Red</td><td>70</td><td>520</td><td>26</td><td>1,040</td></tr>
<tr><td><span class="st r">★★★★★</span> 5 Red</td><td>70</td><td>590</td><td>30</td><td>1,200</td></tr>
<tr><td><span class="st o">★</span> 1 Orange</td><td>120</td><td>710</td><td>36</td><td>1,440</td></tr>
</tbody>
</table>

## How to read it

- **Shards** is the cost of that one star. **Copies** is the total shards divided by 20, rounded up. Red stars cost 70, which isn't a multiple of 20, so 1, 3 and 5 red stars leave you 10 spare shards that carry over to the next star.
- **Pulls at pity** is the most UP Recruit pulls it can take, if every copy comes from the guaranteed pull at 40. You'll often get the bot earlier, so your real number is usually lower.
- Copies of a bot from anywhere else (normal summons, selectors, shop shards) count the same way, 20 shards per copy.

<script>
(function(){
var S=[ ["Unlock (0 stars)",20],["1 Purple",20],["2 Purple",20],["3 Purple",20],["4 Purple",20],["5 Purple",20],["1 Yellow",40],["2 Yellow",40],["3 Yellow",40],["1 Red",70],["2 Red",70],["3 Red",70],["4 Red",70],["5 Red",70],["1 Orange",120]];
var tot=[],t=0;S.forEach(function(s){t+=s[1];tot.push(t)});
var f=document.getElementById("sc-from"),g=document.getElementById("sc-to"),o=document.getElementById("sc-out");
f.innerHTML='<option value="-1">Not unlocked</option>'+S.map(function(s,i){return '<option value="'+i+'">'+s[0]+'</option>'}).join("");
g.innerHTML=S.map(function(s,i){return '<option value="'+i+'">'+s[0]+'</option>'}).join("");
f.value="-1";g.value="13";
function n(x){return x.toLocaleString("en-US")}
function up(){var a=+f.value,b=+g.value;
 if(b<=a){o.innerHTML='<p class="scwarn">Pick a target star above your current star.</p>';return}
 var have=a<0?0:tot[a],need=tot[b]-have,c=Math.ceil(need/20);
 o.innerHTML='<div><b>'+n(need)+'</b><small>shards</small></div><div><b>'+n(c)+'</b><small>copies</small></div><div><b>'+n(c*40)+'</b><small>UP Recruit pulls at most</small></div>';}
f.addEventListener("change",up);g.addEventListener("change",up);up();
})();
</script>
