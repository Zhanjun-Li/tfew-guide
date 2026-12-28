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

La Surcharge fait passer un Bot du niv.1 au niv.40 et coûte trois matériaux, l’un après l’autre. Le coût est **le même pour tous les Bots**. Seul le dernier matériau dépend du Bot : il faut le Noyau de Nexus de sa propre Caractéristique.

- **Cellule d’impulsion** pour les niv.1–10
- **Unité de Stase** pour les niv.11–20
- **Noyau de Nexus** de la Caractéristique du Bot (Intrépide, Dynamique, Ingénieux, Résolu ou Inspirant) pour les niv.21–40

La Surcharge se débloque à **4 étoiles jaunes**. Les Bots Épiques n’en ont pas. Les quatre effets se débloquent aux niv.1, 10, 20 et 30 ; chaque niveau ajoute aussi un peu de PV, d’attaque, de défense et la statistique bonus du Bot.

## Calculateur

<div class="starcalc" id="chargecalc">
<label>Niveau actuel<select id="cc-from"><option value="0">Pas de Surcharge (niv.0)</option><option value="1">Niv.1</option><option value="2">Niv.2</option><option value="3">Niv.3</option><option value="4">Niv.4</option><option value="5">Niv.5</option><option value="6">Niv.6</option><option value="7">Niv.7</option><option value="8">Niv.8</option><option value="9">Niv.9</option><option value="10">Niv.10</option><option value="11">Niv.11</option><option value="12">Niv.12</option><option value="13">Niv.13</option><option value="14">Niv.14</option><option value="15">Niv.15</option><option value="16">Niv.16</option><option value="17">Niv.17</option><option value="18">Niv.18</option><option value="19">Niv.19</option><option value="20">Niv.20</option><option value="21">Niv.21</option><option value="22">Niv.22</option><option value="23">Niv.23</option><option value="24">Niv.24</option><option value="25">Niv.25</option><option value="26">Niv.26</option><option value="27">Niv.27</option><option value="28">Niv.28</option><option value="29">Niv.29</option><option value="30">Niv.30</option><option value="31">Niv.31</option><option value="32">Niv.32</option><option value="33">Niv.33</option><option value="34">Niv.34</option><option value="35">Niv.35</option><option value="36">Niv.36</option><option value="37">Niv.37</option><option value="38">Niv.38</option><option value="39">Niv.39</option><option value="40">Niv.40</option></select></label>
<label>Niveau visé<select id="cc-to"><option value="1">Niv.1</option><option value="2">Niv.2</option><option value="3">Niv.3</option><option value="4">Niv.4</option><option value="5">Niv.5</option><option value="6">Niv.6</option><option value="7">Niv.7</option><option value="8">Niv.8</option><option value="9">Niv.9</option><option value="10">Niv.10</option><option value="11">Niv.11</option><option value="12">Niv.12</option><option value="13">Niv.13</option><option value="14">Niv.14</option><option value="15">Niv.15</option><option value="16">Niv.16</option><option value="17">Niv.17</option><option value="18">Niv.18</option><option value="19">Niv.19</option><option value="20">Niv.20</option><option value="21">Niv.21</option><option value="22">Niv.22</option><option value="23">Niv.23</option><option value="24">Niv.24</option><option value="25">Niv.25</option><option value="26">Niv.26</option><option value="27">Niv.27</option><option value="28">Niv.28</option><option value="29">Niv.29</option><option value="30">Niv.30</option><option value="31">Niv.31</option><option value="32">Niv.32</option><option value="33">Niv.33</option><option value="34">Niv.34</option><option value="35">Niv.35</option><option value="36">Niv.36</option><option value="37">Niv.37</option><option value="38">Niv.38</option><option value="39">Niv.39</option><option value="40">Niv.40</option></select></label>
<label>Caractéristique<select id="cc-tr"><option>Intrépide</option><option>Dynamique</option><option>Ingénieux</option><option>Résolu</option><option>Inspirant</option></select></label>
<div class="scout" id="cc-out" aria-live="polite"></div>
</div>

## Total jusqu’à chaque effet

Compté à partir d’un Bot sans Surcharge.

<table class="sctab">
<thead><tr><th>Niveau</th><th><i class="mt p"></i>Cellule d’impulsion</th><th><i class="mt s"></i>Unité de Stase</th><th><i class="mt n"></i>Noyau de Nexus</th><th>Débloque</th></tr></thead>
<tbody>
<tr><td>Niv.1</td><td>10</td><td>—</td><td>—</td><td>Effet 1</td></tr>
<tr><td>Niv.10</td><td>200</td><td>—</td><td>—</td><td>Effet 2</td></tr>
<tr><td>Niv.20</td><td>200</td><td>250</td><td>—</td><td>Effet 3</td></tr>
<tr><td>Niv.30</td><td>200</td><td>250</td><td>320</td><td>Effet 4</td></tr>
<tr><td>Niv.40</td><td>200</td><td>250</td><td>1 270</td><td>Stats max</td></tr>
</tbody>
</table>

**Du niv.30 au niv.40, c’est la partie chère.** Elle coûte 950 Noyaux de Nexus, les trois quarts du total, et ne donne aucun nouvel effet, seulement les dernières statistiques. Pour les mêmes 950, vous pouvez faire passer environ trois autres Bots de la même Caractéristique du niv.20 au niv.30 (320 chacun) et débloquer leur quatrième effet.

## Coût de chaque niveau

Chaque ligne donne le coût pour atteindre ce niveau. Les niveaux qui débloquent un effet sont surlignés.

<table class="sctab">
<thead><tr><th>Niveau</th><th>Coût</th><th>Matériau</th><th>Total</th></tr></thead>
<tbody>
<tr class="eff"><td>Niv.1 · Effet 1</td><td>10</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>10</td></tr>
<tr><td>Niv.2</td><td>10</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>20</td></tr>
<tr><td>Niv.3</td><td>15</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>35</td></tr>
<tr><td>Niv.4</td><td>15</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>50</td></tr>
<tr><td>Niv.5</td><td>20</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>70</td></tr>
<tr><td>Niv.6</td><td>20</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>90</td></tr>
<tr><td>Niv.7</td><td>25</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>115</td></tr>
<tr><td>Niv.8</td><td>25</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>140</td></tr>
<tr><td>Niv.9</td><td>30</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>170</td></tr>
<tr class="eff"><td>Niv.10 · Effet 2</td><td>30</td><td><i class="mt p"></i>Cellule d’impulsion</td><td>200</td></tr>
<tr><td>Niv.11</td><td>10</td><td><i class="mt s"></i>Unité de Stase</td><td>10</td></tr>
<tr><td>Niv.12</td><td>10</td><td><i class="mt s"></i>Unité de Stase</td><td>20</td></tr>
<tr><td>Niv.13</td><td>15</td><td><i class="mt s"></i>Unité de Stase</td><td>35</td></tr>
<tr><td>Niv.14</td><td>20</td><td><i class="mt s"></i>Unité de Stase</td><td>55</td></tr>
<tr><td>Niv.15</td><td>25</td><td><i class="mt s"></i>Unité de Stase</td><td>80</td></tr>
<tr><td>Niv.16</td><td>30</td><td><i class="mt s"></i>Unité de Stase</td><td>110</td></tr>
<tr><td>Niv.17</td><td>30</td><td><i class="mt s"></i>Unité de Stase</td><td>140</td></tr>
<tr><td>Niv.18</td><td>35</td><td><i class="mt s"></i>Unité de Stase</td><td>175</td></tr>
<tr><td>Niv.19</td><td>35</td><td><i class="mt s"></i>Unité de Stase</td><td>210</td></tr>
<tr class="eff"><td>Niv.20 · Effet 3</td><td>40</td><td><i class="mt s"></i>Unité de Stase</td><td>250</td></tr>
<tr><td>Niv.21</td><td>10</td><td><i class="mt n"></i>Noyau de Nexus</td><td>10</td></tr>
<tr><td>Niv.22</td><td>15</td><td><i class="mt n"></i>Noyau de Nexus</td><td>25</td></tr>
<tr><td>Niv.23</td><td>20</td><td><i class="mt n"></i>Noyau de Nexus</td><td>45</td></tr>
<tr><td>Niv.24</td><td>25</td><td><i class="mt n"></i>Noyau de Nexus</td><td>70</td></tr>
<tr><td>Niv.25</td><td>30</td><td><i class="mt n"></i>Noyau de Nexus</td><td>100</td></tr>
<tr><td>Niv.26</td><td>35</td><td><i class="mt n"></i>Noyau de Nexus</td><td>135</td></tr>
<tr><td>Niv.27</td><td>40</td><td><i class="mt n"></i>Noyau de Nexus</td><td>175</td></tr>
<tr><td>Niv.28</td><td>45</td><td><i class="mt n"></i>Noyau de Nexus</td><td>220</td></tr>
<tr><td>Niv.29</td><td>50</td><td><i class="mt n"></i>Noyau de Nexus</td><td>270</td></tr>
<tr class="eff"><td>Niv.30 · Effet 4</td><td>50</td><td><i class="mt n"></i>Noyau de Nexus</td><td>320</td></tr>
<tr><td>Niv.31</td><td>50</td><td><i class="mt n"></i>Noyau de Nexus</td><td>370</td></tr>
<tr><td>Niv.32</td><td>50</td><td><i class="mt n"></i>Noyau de Nexus</td><td>420</td></tr>
<tr><td>Niv.33</td><td>60</td><td><i class="mt n"></i>Noyau de Nexus</td><td>480</td></tr>
<tr><td>Niv.34</td><td>60</td><td><i class="mt n"></i>Noyau de Nexus</td><td>540</td></tr>
<tr><td>Niv.35</td><td>70</td><td><i class="mt n"></i>Noyau de Nexus</td><td>610</td></tr>
<tr><td>Niv.36</td><td>80</td><td><i class="mt n"></i>Noyau de Nexus</td><td>690</td></tr>
<tr><td>Niv.37</td><td>100</td><td><i class="mt n"></i>Noyau de Nexus</td><td>790</td></tr>
<tr><td>Niv.38</td><td>120</td><td><i class="mt n"></i>Noyau de Nexus</td><td>910</td></tr>
<tr><td>Niv.39</td><td>160</td><td><i class="mt n"></i>Noyau de Nexus</td><td>1 070</td></tr>
<tr><td>Niv.40</td><td>200</td><td><i class="mt n"></i>Noyau de Nexus</td><td>1 270</td></tr>
</tbody>
</table>

Ces chiffres viennent des données du jeu (version 1.2.19) et correspondent à l’écran d’amélioration.

<script>
(function(){
var C=[10, 10, 15, 15, 20, 20, 25, 25, 30, 30, 10, 10, 15, 20, 25, 30, 30, 35, 35, 40, 10, 15, 20, 25, 30, 35, 40, 45, 50, 50, 50, 50, 60, 60, 70, 80, 100, 120, 160, 200];
var f=document.getElementById("cc-from"),g=document.getElementById("cc-to"),t=document.getElementById("cc-tr"),o=document.getElementById("cc-out");
function n(x){return x.toLocaleString("fr-FR")}
function up(){var a=+f.value,b=+g.value;if(b<=a){o.innerHTML='<p class="scwarn">Choisissez un niveau visé au-dessus du niveau actuel.</p>';return}
 var p=0,s=0,c=0;for(var lv=a+1;lv<=b;lv++){var v=C[lv-1];if(lv<=10)p+=v;else if(lv<=20)s+=v;else c+=v}
 o.innerHTML='<div><b>'+n(p)+'</b><small>Cellule d’impulsion</small></div><div><b>'+n(s)+'</b><small>Unité de Stase</small></div><div><b>'+n(c)+'</b><small>Noyau de Nexus - '+t.value+'</small></div>'}
f.value="0";g.value="30";[f,g,t].forEach(function(e){e.addEventListener("change",up)});up();
})();
</script>
