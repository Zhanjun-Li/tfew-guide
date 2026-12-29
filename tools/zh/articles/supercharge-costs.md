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

形态超载把角色从 1 级提升到 40 级，依次消耗三种材料。**每个角色的花费都一样**。

- **脉冲电池**：1–10 级
- **稳态能量体**：11–20 级
- **Cosmic Originite**：21–40 级

形态超载在**黄4星**解锁。史诗角色没有。四个形态超载效果分别在 1、10、20 和 30 级解锁；每一级还会增加少量生命、攻击、防御和该角色的额外属性。

## 形态超载材料计算器

<div class="starcalc" id="chargecalc">
<label>当前等级<select id="cc-from"><option value="0">未超载（Lv.0）</option><option value="1">Lv.1</option><option value="2">Lv.2</option><option value="3">Lv.3</option><option value="4">Lv.4</option><option value="5">Lv.5</option><option value="6">Lv.6</option><option value="7">Lv.7</option><option value="8">Lv.8</option><option value="9">Lv.9</option><option value="10">Lv.10</option><option value="11">Lv.11</option><option value="12">Lv.12</option><option value="13">Lv.13</option><option value="14">Lv.14</option><option value="15">Lv.15</option><option value="16">Lv.16</option><option value="17">Lv.17</option><option value="18">Lv.18</option><option value="19">Lv.19</option><option value="20">Lv.20</option><option value="21">Lv.21</option><option value="22">Lv.22</option><option value="23">Lv.23</option><option value="24">Lv.24</option><option value="25">Lv.25</option><option value="26">Lv.26</option><option value="27">Lv.27</option><option value="28">Lv.28</option><option value="29">Lv.29</option><option value="30">Lv.30</option><option value="31">Lv.31</option><option value="32">Lv.32</option><option value="33">Lv.33</option><option value="34">Lv.34</option><option value="35">Lv.35</option><option value="36">Lv.36</option><option value="37">Lv.37</option><option value="38">Lv.38</option><option value="39">Lv.39</option><option value="40">Lv.40</option></select></label>
<label>目标等级<select id="cc-to"><option value="1">Lv.1</option><option value="2">Lv.2</option><option value="3">Lv.3</option><option value="4">Lv.4</option><option value="5">Lv.5</option><option value="6">Lv.6</option><option value="7">Lv.7</option><option value="8">Lv.8</option><option value="9">Lv.9</option><option value="10">Lv.10</option><option value="11">Lv.11</option><option value="12">Lv.12</option><option value="13">Lv.13</option><option value="14">Lv.14</option><option value="15">Lv.15</option><option value="16">Lv.16</option><option value="17">Lv.17</option><option value="18">Lv.18</option><option value="19">Lv.19</option><option value="20">Lv.20</option><option value="21">Lv.21</option><option value="22">Lv.22</option><option value="23">Lv.23</option><option value="24">Lv.24</option><option value="25">Lv.25</option><option value="26">Lv.26</option><option value="27">Lv.27</option><option value="28">Lv.28</option><option value="29">Lv.29</option><option value="30">Lv.30</option><option value="31">Lv.31</option><option value="32">Lv.32</option><option value="33">Lv.33</option><option value="34">Lv.34</option><option value="35">Lv.35</option><option value="36">Lv.36</option><option value="37">Lv.37</option><option value="38">Lv.38</option><option value="39">Lv.39</option><option value="40">Lv.40</option></select></label>
<div class="scout" id="cc-out" aria-live="polite"></div>
</div>

## 解锁每个效果的总花费

从还没有超载的角色开始计算。

<table class="sctab">
<thead><tr><th>超载等级</th><th><i class="mt p"></i>脉冲电池</th><th><i class="mt s"></i>稳态能量体</th><th><i class="mt n"></i>Cosmic Originite</th><th>解锁</th></tr></thead>
<tbody>
<tr><td>Lv.1</td><td>10</td><td>—</td><td>—</td><td>效果 1</td></tr>
<tr><td>Lv.10</td><td>200</td><td>—</td><td>—</td><td>效果 2</td></tr>
<tr><td>Lv.20</td><td>200</td><td>250</td><td>—</td><td>效果 3</td></tr>
<tr><td>Lv.30</td><td>200</td><td>250</td><td>320</td><td>效果 4</td></tr>
<tr><td>Lv.40</td><td>200</td><td>250</td><td>1,270</td><td>属性满级</td></tr>
</tbody>
</table>

**30 级到 40 级才是贵的部分。** 需要 950 个 Cosmic Originite，占全部的四分之三，却没有新效果，只有最后的属性。同样的 950 个，可以把大约三个其他角色从 20 级升到 30 级（每个 320），解锁他们的第四个效果。

## 每一级的花费

每一行是升到该等级的花费。解锁效果的等级已高亮。

<table class="sctab">
<thead><tr><th>等级</th><th>花费</th><th>材料</th><th>累计</th></tr></thead>
<tbody>
<tr class="eff"><td>Lv.1 · 效果 1</td><td>10</td><td><i class="mt p"></i>脉冲电池</td><td>10</td></tr>
<tr><td>Lv.2</td><td>10</td><td><i class="mt p"></i>脉冲电池</td><td>20</td></tr>
<tr><td>Lv.3</td><td>15</td><td><i class="mt p"></i>脉冲电池</td><td>35</td></tr>
<tr><td>Lv.4</td><td>15</td><td><i class="mt p"></i>脉冲电池</td><td>50</td></tr>
<tr><td>Lv.5</td><td>20</td><td><i class="mt p"></i>脉冲电池</td><td>70</td></tr>
<tr><td>Lv.6</td><td>20</td><td><i class="mt p"></i>脉冲电池</td><td>90</td></tr>
<tr><td>Lv.7</td><td>25</td><td><i class="mt p"></i>脉冲电池</td><td>115</td></tr>
<tr><td>Lv.8</td><td>25</td><td><i class="mt p"></i>脉冲电池</td><td>140</td></tr>
<tr><td>Lv.9</td><td>30</td><td><i class="mt p"></i>脉冲电池</td><td>170</td></tr>
<tr class="eff"><td>Lv.10 · 效果 2</td><td>30</td><td><i class="mt p"></i>脉冲电池</td><td>200</td></tr>
<tr><td>Lv.11</td><td>10</td><td><i class="mt s"></i>稳态能量体</td><td>10</td></tr>
<tr><td>Lv.12</td><td>10</td><td><i class="mt s"></i>稳态能量体</td><td>20</td></tr>
<tr><td>Lv.13</td><td>15</td><td><i class="mt s"></i>稳态能量体</td><td>35</td></tr>
<tr><td>Lv.14</td><td>20</td><td><i class="mt s"></i>稳态能量体</td><td>55</td></tr>
<tr><td>Lv.15</td><td>25</td><td><i class="mt s"></i>稳态能量体</td><td>80</td></tr>
<tr><td>Lv.16</td><td>30</td><td><i class="mt s"></i>稳态能量体</td><td>110</td></tr>
<tr><td>Lv.17</td><td>30</td><td><i class="mt s"></i>稳态能量体</td><td>140</td></tr>
<tr><td>Lv.18</td><td>35</td><td><i class="mt s"></i>稳态能量体</td><td>175</td></tr>
<tr><td>Lv.19</td><td>35</td><td><i class="mt s"></i>稳态能量体</td><td>210</td></tr>
<tr class="eff"><td>Lv.20 · 效果 3</td><td>40</td><td><i class="mt s"></i>稳态能量体</td><td>250</td></tr>
<tr><td>Lv.21</td><td>10</td><td><i class="mt n"></i>Cosmic Originite</td><td>10</td></tr>
<tr><td>Lv.22</td><td>15</td><td><i class="mt n"></i>Cosmic Originite</td><td>25</td></tr>
<tr><td>Lv.23</td><td>20</td><td><i class="mt n"></i>Cosmic Originite</td><td>45</td></tr>
<tr><td>Lv.24</td><td>25</td><td><i class="mt n"></i>Cosmic Originite</td><td>70</td></tr>
<tr><td>Lv.25</td><td>30</td><td><i class="mt n"></i>Cosmic Originite</td><td>100</td></tr>
<tr><td>Lv.26</td><td>35</td><td><i class="mt n"></i>Cosmic Originite</td><td>135</td></tr>
<tr><td>Lv.27</td><td>40</td><td><i class="mt n"></i>Cosmic Originite</td><td>175</td></tr>
<tr><td>Lv.28</td><td>45</td><td><i class="mt n"></i>Cosmic Originite</td><td>220</td></tr>
<tr><td>Lv.29</td><td>50</td><td><i class="mt n"></i>Cosmic Originite</td><td>270</td></tr>
<tr class="eff"><td>Lv.30 · 效果 4</td><td>50</td><td><i class="mt n"></i>Cosmic Originite</td><td>320</td></tr>
<tr><td>Lv.31</td><td>50</td><td><i class="mt n"></i>Cosmic Originite</td><td>370</td></tr>
<tr><td>Lv.32</td><td>50</td><td><i class="mt n"></i>Cosmic Originite</td><td>420</td></tr>
<tr><td>Lv.33</td><td>60</td><td><i class="mt n"></i>Cosmic Originite</td><td>480</td></tr>
<tr><td>Lv.34</td><td>60</td><td><i class="mt n"></i>Cosmic Originite</td><td>540</td></tr>
<tr><td>Lv.35</td><td>70</td><td><i class="mt n"></i>Cosmic Originite</td><td>610</td></tr>
<tr><td>Lv.36</td><td>80</td><td><i class="mt n"></i>Cosmic Originite</td><td>690</td></tr>
<tr><td>Lv.37</td><td>100</td><td><i class="mt n"></i>Cosmic Originite</td><td>790</td></tr>
<tr><td>Lv.38</td><td>120</td><td><i class="mt n"></i>Cosmic Originite</td><td>910</td></tr>
<tr><td>Lv.39</td><td>160</td><td><i class="mt n"></i>Cosmic Originite</td><td>1,070</td></tr>
<tr><td>Lv.40</td><td>200</td><td><i class="mt n"></i>Cosmic Originite</td><td>1,270</td></tr>
</tbody>
</table>

这些数字来自游戏自身的数据（1.2.19 版），和游戏内的升级界面一致。

<script>
(function(){
var C=[10, 10, 15, 15, 20, 20, 25, 25, 30, 30, 10, 10, 15, 20, 25, 30, 30, 35, 35, 40, 10, 15, 20, 25, 30, 35, 40, 45, 50, 50, 50, 50, 60, 60, 70, 80, 100, 120, 160, 200];
var f=document.getElementById("cc-from"),g=document.getElementById("cc-to"),o=document.getElementById("cc-out");
function n(x){return x.toLocaleString("en-US")}
function up(){var a=+f.value,b=+g.value;if(b<=a){o.innerHTML='<p class="scwarn">请选择高于当前等级的目标。</p>';return}
 var p=0,s=0,c=0;for(var lv=a+1;lv<=b;lv++){var v=C[lv-1];if(lv<=10)p+=v;else if(lv<=20)s+=v;else c+=v}
 o.innerHTML='<div><b>'+n(p)+'</b><small>脉冲电池</small></div><div><b>'+n(s)+'</b><small>稳态能量体</small></div><div><b>'+n(c)+'</b><small>Cosmic Originite</small></div>'}
f.value="0";g.value="30";[f,g].forEach(function(e){e.addEventListener("change",up)});up();
})();
</script>
