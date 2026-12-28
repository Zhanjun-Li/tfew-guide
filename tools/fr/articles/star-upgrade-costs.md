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
.starcalc label{flex:1 1 150px}
</style>

Les étoiles coûtent des fragments, et le prix dépend de la rareté du Bot et de la couleur de l’étoile. Il y a cinq couleurs : violette, jaune (dorée), rouge, orange et prismatique, et **chaque couleur a 5 étoiles**. Chaque couleur coûte plus cher par étoile que la précédente, et pour les Bots Légendaires et Épiques, les deux dernières étoiles violettes coûtent déjà plus que les trois premières.

<p class="credit">Un grand merci à <a class="ytc" href="https://www.youtube.com/@TheRealBehemothPlays" target="_blank" rel="noopener"><svg viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#ff0033"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>TheRealBehemothPlays</a> pour les coûts en fragments selon la rareté. Allez voir sa chaîne !</p>

## Coût d’une étoile

<table class="cost3">
<thead><tr><th>Couleur</th><th>Mythique</th><th>Légendaire</th><th>Épique</th></tr></thead>
<tbody>
<tr><td><span class="st p">★</span> Violette 1–3</td><td>20</td><td>20</td><td>30</td></tr>
<tr><td><span class="st p">★</span> Violette 4–5</td><td>20</td><td>30</td><td>40</td></tr>
<tr><td><span class="st y">★</span> Jaune</td><td>40</td><td>60</td><td>90</td></tr>
<tr><td><span class="st r">★</span> Rouge</td><td>70</td><td>100</td><td>150</td></tr>
<tr><td><span class="st o">★</span> Orange</td><td>120</td><td>180</td><td>270</td></tr>
<tr><td><span class="st x">★</span> Prismatique</td><td>200</td><td>300</td><td>400</td></tr>
</tbody>
</table>

Les Bots Légendaires coûtent autant que les Mythiques pour les trois premières étoiles violettes, puis environ 1,5 fois plus. Les Épiques coûtent 1,5 fois plus que les Mythiques pour les trois premières, puis environ 2 fois plus.

## Calculateur

<div class="starcalc" id="starcalc">
<label>Rareté<select id="sc-r"><option value="Myth">Mythique</option><option value="Legendary">Légendaire</option><option value="Epic">Épique</option></select></label>
<label>Étoile actuelle<select id="sc-from"></select></label>
<label>Étoile visée<select id="sc-to"></select></label>
<div class="scout" id="sc-out" aria-live="polite"></div>
</div>

## Total de fragments pour chaque étoile

Compté à partir d’un Bot débloqué avec 0 étoile (le déblocage lui-même n’est pas inclus).

<table class="startable cost3">
<thead><tr><th>Étoile</th><th>Mythique</th><th>Légendaire</th><th>Épique</th></tr></thead>
<tbody>
<tr><td><span class="st p">★</span> 1 violette</td><td>20</td><td>20</td><td>30</td></tr>
<tr><td><span class="st p">★★</span> 2 violettes</td><td>40</td><td>40</td><td>60</td></tr>
<tr><td><span class="st p">★★★</span> 3 violettes</td><td>60</td><td>60</td><td>90</td></tr>
<tr><td><span class="st p">★★★★</span> 4 violettes</td><td>80</td><td>90</td><td>130</td></tr>
<tr><td><span class="st p">★★★★★</span> 5 violettes</td><td>100</td><td>120</td><td>170</td></tr>
<tr><td><span class="st y">★</span> 1 jaune</td><td>140</td><td>180</td><td>260</td></tr>
<tr><td><span class="st y">★★</span> 2 jaunes</td><td>180</td><td>240</td><td>350</td></tr>
<tr><td><span class="st y">★★★</span> 3 jaunes</td><td>220</td><td>300</td><td>440</td></tr>
<tr><td><span class="st y">★★★★</span> 4 jaunes</td><td>260</td><td>360</td><td>530</td></tr>
<tr><td><span class="st y">★★★★★</span> 5 jaunes</td><td>300</td><td>420</td><td>620</td></tr>
<tr><td><span class="st r">★</span> 1 rouge</td><td>370</td><td>520</td><td>770</td></tr>
<tr><td><span class="st r">★★</span> 2 rouges</td><td>440</td><td>620</td><td>920</td></tr>
<tr><td><span class="st r">★★★</span> 3 rouges</td><td>510</td><td>720</td><td>1 070</td></tr>
<tr><td><span class="st r">★★★★</span> 4 rouges</td><td>580</td><td>820</td><td>1 220</td></tr>
<tr><td><span class="st r">★★★★★</span> 5 rouges</td><td>650</td><td>920</td><td>1 370</td></tr>
<tr><td><span class="st o">★</span> 1 orange</td><td>770</td><td>1 100</td><td>1 640</td></tr>
<tr><td><span class="st o">★★</span> 2 orange</td><td>890</td><td>1 280</td><td>1 910</td></tr>
<tr><td><span class="st o">★★★</span> 3 orange</td><td>1 010</td><td>1 460</td><td>2 180</td></tr>
<tr><td><span class="st o">★★★★</span> 4 orange</td><td>1 130</td><td>1 640</td><td>2 450</td></tr>
<tr><td><span class="st o">★★★★★</span> 5 orange</td><td>1 250</td><td>1 820</td><td>2 720</td></tr>
<tr><td><span class="st x">★</span> 1 prismatique</td><td>1 450</td><td>2 120</td><td>3 120</td></tr>
<tr><td><span class="st x">★★</span> 2 prismatiques</td><td>1 650</td><td>2 420</td><td>3 520</td></tr>
<tr><td><span class="st x">★★★</span> 3 prismatiques</td><td>1 850</td><td>2 720</td><td>3 920</td></tr>
<tr><td><span class="st x">★★★★</span> 4 prismatiques</td><td>2 050</td><td>3 020</td><td>4 320</td></tr>
<tr><td><span class="st x">★★★★★</span> 5 prismatiques</td><td>2 250</td><td>3 320</td><td>4 720</td></tr>
</tbody>
</table>

## Bots Mythiques : copies et garantie du recrutement à taux boosté

Chaque copie d’un Bot Mythique recrutée se change en **20 fragments**, et il en faut 20 pour le débloquer. En **recrutement à taux boosté**, le Bot mis en avant est garanti tous les **40 tirages**, donc le nombre de copies nécessaires vous donne le nombre maximal de tirages.

<table class="startable">
<thead><tr><th>Étoile</th><th>Fragments</th><th>Total</th><th>Copies</th><th>Tirages max</th></tr></thead>
<tbody>
<tr><td>Déblocage (0 étoile)</td><td>20</td><td>20</td><td>1</td><td>40</td></tr>
<tr><td><span class="st p">★</span> 1 violette</td><td>20</td><td>40</td><td>2</td><td>80</td></tr>
<tr><td><span class="st p">★★</span> 2 violettes</td><td>20</td><td>60</td><td>3</td><td>120</td></tr>
<tr><td><span class="st p">★★★</span> 3 violettes</td><td>20</td><td>80</td><td>4</td><td>160</td></tr>
<tr><td><span class="st p">★★★★</span> 4 violettes</td><td>20</td><td>100</td><td>5</td><td>200</td></tr>
<tr><td><span class="st p">★★★★★</span> 5 violettes</td><td>20</td><td>120</td><td>6</td><td>240</td></tr>
<tr><td><span class="st y">★</span> 1 jaune</td><td>40</td><td>160</td><td>8</td><td>320</td></tr>
<tr><td><span class="st y">★★</span> 2 jaunes</td><td>40</td><td>200</td><td>10</td><td>400</td></tr>
<tr><td><span class="st y">★★★</span> 3 jaunes</td><td>40</td><td>240</td><td>12</td><td>480</td></tr>
<tr><td><span class="st y">★★★★</span> 4 jaunes</td><td>40</td><td>280</td><td>14</td><td>560</td></tr>
<tr><td><span class="st y">★★★★★</span> 5 jaunes</td><td>40</td><td>320</td><td>16</td><td>640</td></tr>
<tr><td><span class="st r">★</span> 1 rouge</td><td>70</td><td>390</td><td>20</td><td>800</td></tr>
<tr><td><span class="st r">★★</span> 2 rouges</td><td>70</td><td>460</td><td>23</td><td>920</td></tr>
<tr><td><span class="st r">★★★</span> 3 rouges</td><td>70</td><td>530</td><td>27</td><td>1 080</td></tr>
<tr><td><span class="st r">★★★★</span> 4 rouges</td><td>70</td><td>600</td><td>30</td><td>1 200</td></tr>
<tr><td><span class="st r">★★★★★</span> 5 rouges</td><td>70</td><td>670</td><td>34</td><td>1 360</td></tr>
<tr><td><span class="st o">★</span> 1 orange</td><td>120</td><td>790</td><td>40</td><td>1 600</td></tr>
<tr><td><span class="st o">★★</span> 2 orange</td><td>120</td><td>910</td><td>46</td><td>1 840</td></tr>
<tr><td><span class="st o">★★★</span> 3 orange</td><td>120</td><td>1 030</td><td>52</td><td>2 080</td></tr>
<tr><td><span class="st o">★★★★</span> 4 orange</td><td>120</td><td>1 150</td><td>58</td><td>2 320</td></tr>
<tr><td><span class="st o">★★★★★</span> 5 orange</td><td>120</td><td>1 270</td><td>64</td><td>2 560</td></tr>
<tr><td><span class="st x">★</span> 1 prismatique</td><td>200</td><td>1 470</td><td>74</td><td>2 960</td></tr>
<tr><td><span class="st x">★★</span> 2 prismatiques</td><td>200</td><td>1 670</td><td>84</td><td>3 360</td></tr>
<tr><td><span class="st x">★★★</span> 3 prismatiques</td><td>200</td><td>1 870</td><td>94</td><td>3 760</td></tr>
<tr><td><span class="st x">★★★★</span> 4 prismatiques</td><td>200</td><td>2 070</td><td>104</td><td>4 160</td></tr>
<tr><td><span class="st x">★★★★★</span> 5 prismatiques</td><td>200</td><td>2 270</td><td>114</td><td>4 560</td></tr>
</tbody>
</table>

## Comment lire ce tableau

- **Copies** : le total de fragments divisé par 20, arrondi au-dessus. Les étoiles rouges coûtent 70, ce qui n’est pas un multiple de 20, donc il reste parfois 10 fragments pour l’étoile suivante.
- **Tirages max** : le nombre maximal de tirages à taux boosté, si chaque copie vient du tirage garanti à 40. Vous aurez souvent le Bot plus tôt, donc le vrai nombre est en général plus bas.
- Les copies venues d’ailleurs (invocations normales, sélecteurs, fragments de boutique) comptent de la même façon, 20 fragments par copie.

<script>
(function(){
var R={"Myth": [ ["1 violette", 20], ["2 violettes", 20], ["3 violettes", 20], ["4 violettes", 20], ["5 violettes", 20], ["1 jaune", 40], ["2 jaunes", 40], ["3 jaunes", 40], ["4 jaunes", 40], ["5 jaunes", 40], ["1 rouge", 70], ["2 rouges", 70], ["3 rouges", 70], ["4 rouges", 70], ["5 rouges", 70], ["1 orange", 120], ["2 orange", 120], ["3 orange", 120], ["4 orange", 120], ["5 orange", 120], ["1 prismatique", 200], ["2 prismatiques", 200], ["3 prismatiques", 200], ["4 prismatiques", 200], ["5 prismatiques", 200]], "Legendary": [ ["1 violette", 20], ["2 violettes", 20], ["3 violettes", 20], ["4 violettes", 30], ["5 violettes", 30], ["1 jaune", 60], ["2 jaunes", 60], ["3 jaunes", 60], ["4 jaunes", 60], ["5 jaunes", 60], ["1 rouge", 100], ["2 rouges", 100], ["3 rouges", 100], ["4 rouges", 100], ["5 rouges", 100], ["1 orange", 180], ["2 orange", 180], ["3 orange", 180], ["4 orange", 180], ["5 orange", 180], ["1 prismatique", 300], ["2 prismatiques", 300], ["3 prismatiques", 300], ["4 prismatiques", 300], ["5 prismatiques", 300]], "Epic": [ ["1 violette", 30], ["2 violettes", 30], ["3 violettes", 30], ["4 violettes", 40], ["5 violettes", 40], ["1 jaune", 90], ["2 jaunes", 90], ["3 jaunes", 90], ["4 jaunes", 90], ["5 jaunes", 90], ["1 rouge", 150], ["2 rouges", 150], ["3 rouges", 150], ["4 rouges", 150], ["5 rouges", 150], ["1 orange", 270], ["2 orange", 270], ["3 orange", 270], ["4 orange", 270], ["5 orange", 270], ["1 prismatique", 400], ["2 prismatiques", 400], ["3 prismatiques", 400], ["4 prismatiques", 400], ["5 prismatiques", 400]]};
var r=document.getElementById("sc-r"),f=document.getElementById("sc-from"),g=document.getElementById("sc-to"),o=document.getElementById("sc-out");
function n(x){return x.toLocaleString("fr-FR")}
function fill(){var M=r.value==="Myth",S=(M?[ ["Déblocage (0 étoile)",20] ]:[ ["Débloqué (0 étoile)",0] ]).concat(R[r.value]);
 f.innerHTML=(M?'<option value="-1">Pas débloqué</option>':'')+S.map(function(s,i){return '<option value="'+i+'">'+s[0]+'</option>'}).join("");
 g.innerHTML=S.map(function(s,i){return i?'<option value="'+i+'">'+s[0]+'</option>':''}).join("");
 f.value=M?"-1":"0";g.value="15";fill.S=S;up()}
function up(){var S=fill.S,M=r.value==="Myth",a=+f.value,b=+g.value,tot=[],t=0;S.forEach(function(s){t+=s[1];tot.push(t)});
 if(b<=a){o.innerHTML='<p class="scwarn">Choisissez une étoile visée au-dessus de l’étoile actuelle.</p>';return}
 var need=tot[b]-(a<0?0:tot[a]);
 if(!M){o.innerHTML='<div style="grid-column:1/-1"><b>'+n(need)+'</b><small>fragments</small></div>';return}
 var c=Math.ceil(need/20);
 o.innerHTML='<div><b>'+n(need)+'</b><small>fragments</small></div><div><b>'+n(c)+'</b><small>copies</small></div><div><b>'+n(c*40)+'</b><small>tirages à taux boosté au plus</small></div>';}
r.addEventListener("change",fill);f.addEventListener("change",up);g.addEventListener("change",up);fill();
})();
</script>
