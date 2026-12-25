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
.st{display:inline-block;min-width:76px;letter-spacing:1px}.st.p{color:#b57bff}.st.y{color:#ffe34d}.st.r{color:#ff4d5e}.st.o{color:#ff9a3c}.st.x{background:linear-gradient(90deg,#5fe6ff,#b57bff,#ff4d9a);-webkit-background-clip:text;background-clip:text;color:transparent}
@media(max-width:600px){.scout b{font-size:22px}.st{display:none}.body .startable{font-size:12.5px;min-width:0}.startable th,.startable td{white-space:normal!important}.startable th,.startable td{padding:8px 6px!important}.startable th{font-size:10px;letter-spacing:.04em}}
.credit a.ytc{display:inline-flex;align-items:center;gap:6px;color:#ff4d5e;font-weight:800;text-decoration:none;white-space:nowrap}
.credit a.ytc:hover{text-decoration:underline}
.credit a.ytc svg{width:22px;height:16px;flex:none}
.cost3 td:nth-child(n+2),.cost3 th:nth-child(n+2){text-align:right}

.mt{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:0}
.mt.p{background:#5fe6ff}.mt.s{background:#b9ff3a}.mt.n{background:#ff9a3c;border-radius:50%}
.sctab td:nth-child(n+2),.sctab th:nth-child(n+2){text-align:right;white-space:nowrap}
.sctab tr.eff td{color:#ffe34d;font-weight:800}
</style>

Supercharge (Charge) takes a bot from Lv.1 to Lv.40 and costs three materials, one after the other. The cost is **the same for every bot**. Only the last material depends on the bot: it has to be the Nexus Core of the bot's own Trait.

- **Pulse Cell** for Lv.1–10
- **Stasis Unit** for Lv.11–20
- **Nexus Core** of the bot's Trait (Fearless, Dynamic, Resourceful, Resolute or Inspiring) for Lv.21–40

Supercharge unlocks at **4 yellow stars**. Epic bots don't have it. The four Supercharge effects unlock at Lv.1, 10, 20 and 30; every level also adds a little Health, Attack, Defense and the bot's bonus stat.

## Supercharge cost calculator

<div class="starcalc" id="chargecalc">
<label>Current level<select id="cc-from"><option value="0">Not charged (Lv.0)</option><option value="1">Lv.1</option><option value="2">Lv.2</option><option value="3">Lv.3</option><option value="4">Lv.4</option><option value="5">Lv.5</option><option value="6">Lv.6</option><option value="7">Lv.7</option><option value="8">Lv.8</option><option value="9">Lv.9</option><option value="10">Lv.10</option><option value="11">Lv.11</option><option value="12">Lv.12</option><option value="13">Lv.13</option><option value="14">Lv.14</option><option value="15">Lv.15</option><option value="16">Lv.16</option><option value="17">Lv.17</option><option value="18">Lv.18</option><option value="19">Lv.19</option><option value="20">Lv.20</option><option value="21">Lv.21</option><option value="22">Lv.22</option><option value="23">Lv.23</option><option value="24">Lv.24</option><option value="25">Lv.25</option><option value="26">Lv.26</option><option value="27">Lv.27</option><option value="28">Lv.28</option><option value="29">Lv.29</option><option value="30">Lv.30</option><option value="31">Lv.31</option><option value="32">Lv.32</option><option value="33">Lv.33</option><option value="34">Lv.34</option><option value="35">Lv.35</option><option value="36">Lv.36</option><option value="37">Lv.37</option><option value="38">Lv.38</option><option value="39">Lv.39</option><option value="40">Lv.40</option></select></label>
<label>Target level<select id="cc-to"><option value="1">Lv.1</option><option value="2">Lv.2</option><option value="3">Lv.3</option><option value="4">Lv.4</option><option value="5">Lv.5</option><option value="6">Lv.6</option><option value="7">Lv.7</option><option value="8">Lv.8</option><option value="9">Lv.9</option><option value="10">Lv.10</option><option value="11">Lv.11</option><option value="12">Lv.12</option><option value="13">Lv.13</option><option value="14">Lv.14</option><option value="15">Lv.15</option><option value="16">Lv.16</option><option value="17">Lv.17</option><option value="18">Lv.18</option><option value="19">Lv.19</option><option value="20">Lv.20</option><option value="21">Lv.21</option><option value="22">Lv.22</option><option value="23">Lv.23</option><option value="24">Lv.24</option><option value="25">Lv.25</option><option value="26">Lv.26</option><option value="27">Lv.27</option><option value="28">Lv.28</option><option value="29">Lv.29</option><option value="30">Lv.30</option><option value="31">Lv.31</option><option value="32">Lv.32</option><option value="33">Lv.33</option><option value="34">Lv.34</option><option value="35">Lv.35</option><option value="36">Lv.36</option><option value="37">Lv.37</option><option value="38">Lv.38</option><option value="39">Lv.39</option><option value="40">Lv.40</option></select></label>
<label>Bot's Trait<select id="cc-tr"><option>Fearless</option><option>Dynamic</option><option>Resourceful</option><option>Resolute</option><option>Inspiring</option></select></label>
<div class="scout" id="cc-out" aria-live="polite"></div>
</div>

## Total to each effect

Counted from a bot that hasn't been charged yet.

<table class="sctab">
<thead><tr><th>Charge level</th><th><i class="mt p"></i>Pulse Cell</th><th><i class="mt s"></i>Stasis Unit</th><th><i class="mt n"></i>Nexus Core</th><th>Unlocks</th></tr></thead>
<tbody>
<tr><td>Lv.1</td><td>10</td><td>—</td><td>—</td><td>Effect 1</td></tr>
<tr><td>Lv.10</td><td>200</td><td>—</td><td>—</td><td>Effect 2</td></tr>
<tr><td>Lv.20</td><td>200</td><td>250</td><td>—</td><td>Effect 3</td></tr>
<tr><td>Lv.30</td><td>200</td><td>250</td><td>320</td><td>Effect 4</td></tr>
<tr><td>Lv.40</td><td>200</td><td>250</td><td>1,270</td><td>Max stats</td></tr>
</tbody>
</table>

**Lv.30 to Lv.40 is the expensive part.** It costs 950 Nexus Core, three quarters of all the Nexus Core you need, and gives no new effect, only the last stats. For the same 950 you can take about three other bots of the same Trait from Lv.20 to Lv.30 (320 each) and unlock their fourth effect.

## Cost of every level

Each row is what it costs to reach that level. Levels that unlock an effect are highlighted.

<table class="sctab">
<thead><tr><th>Level</th><th>Cost</th><th>Material</th><th>Total so far</th></tr></thead>
<tbody>
<tr class="eff"><td>Lv.1 · Effect 1</td><td>10</td><td><i class="mt p"></i>Pulse Cell</td><td>10</td></tr>
<tr><td>Lv.2</td><td>10</td><td><i class="mt p"></i>Pulse Cell</td><td>20</td></tr>
<tr><td>Lv.3</td><td>15</td><td><i class="mt p"></i>Pulse Cell</td><td>35</td></tr>
<tr><td>Lv.4</td><td>15</td><td><i class="mt p"></i>Pulse Cell</td><td>50</td></tr>
<tr><td>Lv.5</td><td>20</td><td><i class="mt p"></i>Pulse Cell</td><td>70</td></tr>
<tr><td>Lv.6</td><td>20</td><td><i class="mt p"></i>Pulse Cell</td><td>90</td></tr>
<tr><td>Lv.7</td><td>25</td><td><i class="mt p"></i>Pulse Cell</td><td>115</td></tr>
<tr><td>Lv.8</td><td>25</td><td><i class="mt p"></i>Pulse Cell</td><td>140</td></tr>
<tr><td>Lv.9</td><td>30</td><td><i class="mt p"></i>Pulse Cell</td><td>170</td></tr>
<tr class="eff"><td>Lv.10 · Effect 2</td><td>30</td><td><i class="mt p"></i>Pulse Cell</td><td>200</td></tr>
<tr><td>Lv.11</td><td>10</td><td><i class="mt s"></i>Stasis Unit</td><td>10</td></tr>
<tr><td>Lv.12</td><td>10</td><td><i class="mt s"></i>Stasis Unit</td><td>20</td></tr>
<tr><td>Lv.13</td><td>15</td><td><i class="mt s"></i>Stasis Unit</td><td>35</td></tr>
<tr><td>Lv.14</td><td>20</td><td><i class="mt s"></i>Stasis Unit</td><td>55</td></tr>
<tr><td>Lv.15</td><td>25</td><td><i class="mt s"></i>Stasis Unit</td><td>80</td></tr>
<tr><td>Lv.16</td><td>30</td><td><i class="mt s"></i>Stasis Unit</td><td>110</td></tr>
<tr><td>Lv.17</td><td>30</td><td><i class="mt s"></i>Stasis Unit</td><td>140</td></tr>
<tr><td>Lv.18</td><td>35</td><td><i class="mt s"></i>Stasis Unit</td><td>175</td></tr>
<tr><td>Lv.19</td><td>35</td><td><i class="mt s"></i>Stasis Unit</td><td>210</td></tr>
<tr class="eff"><td>Lv.20 · Effect 3</td><td>40</td><td><i class="mt s"></i>Stasis Unit</td><td>250</td></tr>
<tr><td>Lv.21</td><td>10</td><td><i class="mt n"></i>Nexus Core</td><td>10</td></tr>
<tr><td>Lv.22</td><td>15</td><td><i class="mt n"></i>Nexus Core</td><td>25</td></tr>
<tr><td>Lv.23</td><td>20</td><td><i class="mt n"></i>Nexus Core</td><td>45</td></tr>
<tr><td>Lv.24</td><td>25</td><td><i class="mt n"></i>Nexus Core</td><td>70</td></tr>
<tr><td>Lv.25</td><td>30</td><td><i class="mt n"></i>Nexus Core</td><td>100</td></tr>
<tr><td>Lv.26</td><td>35</td><td><i class="mt n"></i>Nexus Core</td><td>135</td></tr>
<tr><td>Lv.27</td><td>40</td><td><i class="mt n"></i>Nexus Core</td><td>175</td></tr>
<tr><td>Lv.28</td><td>45</td><td><i class="mt n"></i>Nexus Core</td><td>220</td></tr>
<tr><td>Lv.29</td><td>50</td><td><i class="mt n"></i>Nexus Core</td><td>270</td></tr>
<tr class="eff"><td>Lv.30 · Effect 4</td><td>50</td><td><i class="mt n"></i>Nexus Core</td><td>320</td></tr>
<tr><td>Lv.31</td><td>50</td><td><i class="mt n"></i>Nexus Core</td><td>370</td></tr>
<tr><td>Lv.32</td><td>50</td><td><i class="mt n"></i>Nexus Core</td><td>420</td></tr>
<tr><td>Lv.33</td><td>60</td><td><i class="mt n"></i>Nexus Core</td><td>480</td></tr>
<tr><td>Lv.34</td><td>60</td><td><i class="mt n"></i>Nexus Core</td><td>540</td></tr>
<tr><td>Lv.35</td><td>70</td><td><i class="mt n"></i>Nexus Core</td><td>610</td></tr>
<tr><td>Lv.36</td><td>80</td><td><i class="mt n"></i>Nexus Core</td><td>690</td></tr>
<tr><td>Lv.37</td><td>100</td><td><i class="mt n"></i>Nexus Core</td><td>790</td></tr>
<tr><td>Lv.38</td><td>120</td><td><i class="mt n"></i>Nexus Core</td><td>910</td></tr>
<tr><td>Lv.39</td><td>160</td><td><i class="mt n"></i>Nexus Core</td><td>1,070</td></tr>
<tr><td>Lv.40</td><td>200</td><td><i class="mt n"></i>Nexus Core</td><td>1,270</td></tr>
</tbody>
</table>

These numbers come from the game's own data (version 1.2.19) and match the in-game upgrade screen.

<script>
(function(){
var C=[10, 10, 15, 15, 20, 20, 25, 25, 30, 30, 10, 10, 15, 20, 25, 30, 30, 35, 35, 40, 10, 15, 20, 25, 30, 35, 40, 45, 50, 50, 50, 50, 60, 60, 70, 80, 100, 120, 160, 200];
var f=document.getElementById("cc-from"),g=document.getElementById("cc-to"),t=document.getElementById("cc-tr"),o=document.getElementById("cc-out");
function n(x){return x.toLocaleString("en-US")}
function up(){var a=+f.value,b=+g.value;if(b<=a){o.innerHTML='<p class="scwarn">Pick a target level above your current level.</p>';return}
 var p=0,s=0,c=0;for(var lv=a+1;lv<=b;lv++){var v=C[lv-1];if(lv<=10)p+=v;else if(lv<=20)s+=v;else c+=v}
 o.innerHTML='<div><b>'+n(p)+'</b><small>Pulse Cell</small></div><div><b>'+n(s)+'</b><small>Stasis Unit</small></div><div><b>'+n(c)+'</b><small>Nexus Core-'+t.value+'</small></div>'}
f.value="0";g.value="30";[f,g,t].forEach(function(e){e.addEventListener("change",up)});up();
})();
</script>
