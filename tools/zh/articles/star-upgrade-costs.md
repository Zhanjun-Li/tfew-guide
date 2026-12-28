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

升星需要碎片，数量取决于角色的品质和星星的颜色。一共有五种颜色：紫色、金色（黄色）、红色、鎏金（橙色）和炫彩，**每种颜色 5 颗星**。后一种颜色每颗星都比前一种贵，而传说和史诗角色的最后两颗紫星已经比前三颗贵了。

<p class="credit">非常感谢 <a class="ytc" href="https://www.youtube.com/@TheRealBehemothPlays" target="_blank" rel="noopener"><svg viewBox="0 0 28 20" aria-hidden="true"><rect width="28" height="20" rx="5" fill="#ff0033"/><path d="M11 5.5v9l8-4.5z" fill="#fff"/></svg>TheRealBehemothPlays</a> 提供各品质的碎片数量，去看看他的频道吧！</p>

## 每颗星的花费

<table class="cost3">
<thead><tr><th>星星颜色</th><th>神话</th><th>传说</th><th>史诗</th></tr></thead>
<tbody>
<tr><td><span class="st p">★</span> 紫1–3星</td><td>20</td><td>20</td><td>30</td></tr>
<tr><td><span class="st p">★</span> 紫4–5星</td><td>20</td><td>30</td><td>40</td></tr>
<tr><td><span class="st y">★</span> 黄星</td><td>40</td><td>60</td><td>90</td></tr>
<tr><td><span class="st r">★</span> 红星</td><td>70</td><td>100</td><td>150</td></tr>
<tr><td><span class="st o">★</span> 橙星</td><td>120</td><td>180</td><td>270</td></tr>
<tr><td><span class="st x">★</span> 炫彩星</td><td>200</td><td>300</td><td>400</td></tr>
</tbody>
</table>

传说角色前三颗紫星和神话一样，之后大约是 1.5 倍。史诗角色前三颗紫星是神话的 1.5 倍，之后大约 2 倍。

## 升星碎片计算器

<div class="starcalc" id="starcalc">
<label>品质<select id="sc-r"><option value="Myth">神话</option><option value="Legendary">传说</option><option value="Epic">史诗</option></select></label>
<label>当前星级<select id="sc-from"></select></label>
<label>目标星级<select id="sc-to"></select></label>
<div class="scout" id="sc-out" aria-live="polite"></div>
</div>

## 升到每颗星的碎片总数

从已解锁的 0 星角色开始计算（不含解锁本身）。

<table class="startable cost3">
<thead><tr><th>星级</th><th>神话</th><th>传说</th><th>史诗</th></tr></thead>
<tbody>
<tr><td><span class="st p">★</span> 紫1星</td><td>20</td><td>20</td><td>30</td></tr>
<tr><td><span class="st p">★★</span> 紫2星</td><td>40</td><td>40</td><td>60</td></tr>
<tr><td><span class="st p">★★★</span> 紫3星</td><td>60</td><td>60</td><td>90</td></tr>
<tr><td><span class="st p">★★★★</span> 紫4星</td><td>80</td><td>90</td><td>130</td></tr>
<tr><td><span class="st p">★★★★★</span> 紫5星</td><td>100</td><td>120</td><td>170</td></tr>
<tr><td><span class="st y">★</span> 黄1星</td><td>140</td><td>180</td><td>260</td></tr>
<tr><td><span class="st y">★★</span> 黄2星</td><td>180</td><td>240</td><td>350</td></tr>
<tr><td><span class="st y">★★★</span> 黄3星</td><td>220</td><td>300</td><td>440</td></tr>
<tr><td><span class="st y">★★★★</span> 黄4星</td><td>260</td><td>360</td><td>530</td></tr>
<tr><td><span class="st y">★★★★★</span> 黄5星</td><td>300</td><td>420</td><td>620</td></tr>
<tr><td><span class="st r">★</span> 红1星</td><td>370</td><td>520</td><td>770</td></tr>
<tr><td><span class="st r">★★</span> 红2星</td><td>440</td><td>620</td><td>920</td></tr>
<tr><td><span class="st r">★★★</span> 红3星</td><td>510</td><td>720</td><td>1,070</td></tr>
<tr><td><span class="st r">★★★★</span> 红4星</td><td>580</td><td>820</td><td>1,220</td></tr>
<tr><td><span class="st r">★★★★★</span> 红5星</td><td>650</td><td>920</td><td>1,370</td></tr>
<tr><td><span class="st o">★</span> 橙1星</td><td>770</td><td>1,100</td><td>1,640</td></tr>
<tr><td><span class="st o">★★</span> 橙2星</td><td>890</td><td>1,280</td><td>1,910</td></tr>
<tr><td><span class="st o">★★★</span> 橙3星</td><td>1,010</td><td>1,460</td><td>2,180</td></tr>
<tr><td><span class="st o">★★★★</span> 橙4星</td><td>1,130</td><td>1,640</td><td>2,450</td></tr>
<tr><td><span class="st o">★★★★★</span> 橙5星</td><td>1,250</td><td>1,820</td><td>2,720</td></tr>
<tr><td><span class="st x">★</span> 炫彩1星</td><td>1,450</td><td>2,120</td><td>3,120</td></tr>
<tr><td><span class="st x">★★</span> 炫彩2星</td><td>1,650</td><td>2,420</td><td>3,520</td></tr>
<tr><td><span class="st x">★★★</span> 炫彩3星</td><td>1,850</td><td>2,720</td><td>3,920</td></tr>
<tr><td><span class="st x">★★★★</span> 炫彩4星</td><td>2,050</td><td>3,020</td><td>4,320</td></tr>
<tr><td><span class="st x">★★★★★</span> 炫彩5星</td><td>2,250</td><td>3,320</td><td>4,720</td></tr>
</tbody>
</table>

## 神话角色：副本数和概率提升召唤保底

每召唤到一个神话角色的副本，会变成 **20 个碎片**，解锁一个角色也需要 20 个。在**概率提升召唤**中，每 **40 抽**必得当期角色（保底），所以知道需要几个副本，就知道最多需要多少抽。

<table class="startable">
<thead><tr><th>星级</th><th>碎片</th><th>碎片总数</th><th>副本</th><th>保底抽数</th></tr></thead>
<tbody>
<tr><td>解锁（0 星）</td><td>20</td><td>20</td><td>1</td><td>40</td></tr>
<tr><td><span class="st p">★</span> 紫1星</td><td>20</td><td>40</td><td>2</td><td>80</td></tr>
<tr><td><span class="st p">★★</span> 紫2星</td><td>20</td><td>60</td><td>3</td><td>120</td></tr>
<tr><td><span class="st p">★★★</span> 紫3星</td><td>20</td><td>80</td><td>4</td><td>160</td></tr>
<tr><td><span class="st p">★★★★</span> 紫4星</td><td>20</td><td>100</td><td>5</td><td>200</td></tr>
<tr><td><span class="st p">★★★★★</span> 紫5星</td><td>20</td><td>120</td><td>6</td><td>240</td></tr>
<tr><td><span class="st y">★</span> 黄1星</td><td>40</td><td>160</td><td>8</td><td>320</td></tr>
<tr><td><span class="st y">★★</span> 黄2星</td><td>40</td><td>200</td><td>10</td><td>400</td></tr>
<tr><td><span class="st y">★★★</span> 黄3星</td><td>40</td><td>240</td><td>12</td><td>480</td></tr>
<tr><td><span class="st y">★★★★</span> 黄4星</td><td>40</td><td>280</td><td>14</td><td>560</td></tr>
<tr><td><span class="st y">★★★★★</span> 黄5星</td><td>40</td><td>320</td><td>16</td><td>640</td></tr>
<tr><td><span class="st r">★</span> 红1星</td><td>70</td><td>390</td><td>20</td><td>800</td></tr>
<tr><td><span class="st r">★★</span> 红2星</td><td>70</td><td>460</td><td>23</td><td>920</td></tr>
<tr><td><span class="st r">★★★</span> 红3星</td><td>70</td><td>530</td><td>27</td><td>1,080</td></tr>
<tr><td><span class="st r">★★★★</span> 红4星</td><td>70</td><td>600</td><td>30</td><td>1,200</td></tr>
<tr><td><span class="st r">★★★★★</span> 红5星</td><td>70</td><td>670</td><td>34</td><td>1,360</td></tr>
<tr><td><span class="st o">★</span> 橙1星</td><td>120</td><td>790</td><td>40</td><td>1,600</td></tr>
<tr><td><span class="st o">★★</span> 橙2星</td><td>120</td><td>910</td><td>46</td><td>1,840</td></tr>
<tr><td><span class="st o">★★★</span> 橙3星</td><td>120</td><td>1,030</td><td>52</td><td>2,080</td></tr>
<tr><td><span class="st o">★★★★</span> 橙4星</td><td>120</td><td>1,150</td><td>58</td><td>2,320</td></tr>
<tr><td><span class="st o">★★★★★</span> 橙5星</td><td>120</td><td>1,270</td><td>64</td><td>2,560</td></tr>
<tr><td><span class="st x">★</span> 炫彩1星</td><td>200</td><td>1,470</td><td>74</td><td>2,960</td></tr>
<tr><td><span class="st x">★★</span> 炫彩2星</td><td>200</td><td>1,670</td><td>84</td><td>3,360</td></tr>
<tr><td><span class="st x">★★★</span> 炫彩3星</td><td>200</td><td>1,870</td><td>94</td><td>3,760</td></tr>
<tr><td><span class="st x">★★★★</span> 炫彩4星</td><td>200</td><td>2,070</td><td>104</td><td>4,160</td></tr>
<tr><td><span class="st x">★★★★★</span> 炫彩5星</td><td>200</td><td>2,270</td><td>114</td><td>4,560</td></tr>
</tbody>
</table>

## 怎么看这张表

- **副本**是碎片总数除以 20，向上取整。红星每颗 70，不是 20 的倍数，所以有时会多出 10 个碎片，可以留给下一颗星。
- **保底抽数**是概率提升召唤最多需要的抽数，也就是每个副本都要等到第 40 抽保底。你常常会提前抽到，所以实际数字通常更低。
- 从其他途径获得的副本（普通召唤、自选、商店碎片）算法相同，每个副本 20 个碎片。

<script>
(function(){
var R={"Myth": [ ["紫1星", 20], ["紫2星", 20], ["紫3星", 20], ["紫4星", 20], ["紫5星", 20], ["黄1星", 40], ["黄2星", 40], ["黄3星", 40], ["黄4星", 40], ["黄5星", 40], ["红1星", 70], ["红2星", 70], ["红3星", 70], ["红4星", 70], ["红5星", 70], ["橙1星", 120], ["橙2星", 120], ["橙3星", 120], ["橙4星", 120], ["橙5星", 120], ["炫彩1星", 200], ["炫彩2星", 200], ["炫彩3星", 200], ["炫彩4星", 200], ["炫彩5星", 200]], "Legendary": [ ["紫1星", 20], ["紫2星", 20], ["紫3星", 20], ["紫4星", 30], ["紫5星", 30], ["黄1星", 60], ["黄2星", 60], ["黄3星", 60], ["黄4星", 60], ["黄5星", 60], ["红1星", 100], ["红2星", 100], ["红3星", 100], ["红4星", 100], ["红5星", 100], ["橙1星", 180], ["橙2星", 180], ["橙3星", 180], ["橙4星", 180], ["橙5星", 180], ["炫彩1星", 300], ["炫彩2星", 300], ["炫彩3星", 300], ["炫彩4星", 300], ["炫彩5星", 300]], "Epic": [ ["紫1星", 30], ["紫2星", 30], ["紫3星", 30], ["紫4星", 40], ["紫5星", 40], ["黄1星", 90], ["黄2星", 90], ["黄3星", 90], ["黄4星", 90], ["黄5星", 90], ["红1星", 150], ["红2星", 150], ["红3星", 150], ["红4星", 150], ["红5星", 150], ["橙1星", 270], ["橙2星", 270], ["橙3星", 270], ["橙4星", 270], ["橙5星", 270], ["炫彩1星", 400], ["炫彩2星", 400], ["炫彩3星", 400], ["炫彩4星", 400], ["炫彩5星", 400]]};
var r=document.getElementById("sc-r"),f=document.getElementById("sc-from"),g=document.getElementById("sc-to"),o=document.getElementById("sc-out");
function n(x){return x.toLocaleString("en-US")}
function fill(){var M=r.value==="Myth",S=(M?[ ["解锁（0 星）",20] ]:[ ["已解锁（0 星）",0] ]).concat(R[r.value]);
 f.innerHTML=(M?'<option value="-1">未解锁</option>':'')+S.map(function(s,i){return '<option value="'+i+'">'+s[0]+'</option>'}).join("");
 g.innerHTML=S.map(function(s,i){return i?'<option value="'+i+'">'+s[0]+'</option>':''}).join("");
 f.value=M?"-1":"0";g.value="15";fill.S=S;up()}
function up(){var S=fill.S,M=r.value==="Myth",a=+f.value,b=+g.value,tot=[],t=0;S.forEach(function(s){t+=s[1];tot.push(t)});
 if(b<=a){o.innerHTML='<p class="scwarn">请选择高于当前星级的目标。</p>';return}
 var need=tot[b]-(a<0?0:tot[a]);
 if(!M){o.innerHTML='<div style="grid-column:1/-1"><b>'+n(need)+'</b><small>碎片</small></div>';return}
 var c=Math.ceil(need/20);
 o.innerHTML='<div><b>'+n(need)+'</b><small>碎片</small></div><div><b>'+n(c)+'</b><small>副本</small></div><div><b>'+n(c*40)+'</b><small>概率提升召唤最多抽数</small></div>';}
r.addEventListener("change",fill);f.addEventListener("change",up);g.addEventListener("change",up);fill();
})();
</script>
