#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成工作台 assets/constraint-collapse-station.html：单文件、零外部请求、数据构建时注入。

数据源：data/cases.csv（34 行）、data/case_aliases.json、命题 18.2 的 16 格树（与 classify.py 同源）。
用法：python analysis/make_station.py
"""
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "source")
OUT = os.path.join(ROOT, "assets", "constraint-collapse-station.html")


def chapters(keys, files):
    cnt = {n: sum(t.count(k) for k in keys) for n, t in files.items()}
    top = [n for n, c in sorted(cnt.items(), key=lambda x: (-x[1], x[0])) if c > 0][:3]
    return "、".join(map(str, sorted(top)))


def load():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "data/cases.csv"), encoding="utf-8-sig")))
    aliases = {re.sub(r"（.*?）", "", k).strip(): v for k, v in
               json.load(open(os.path.join(ROOT, "data/case_aliases.json"), encoding="utf-8")).items()}
    files = {int(re.findall(r"\d+", f)[0]): open(os.path.join(SRC, f), encoding="utf-8").read()
             for f in os.listdir(SRC) if re.fullmatch(r"ch\d+\.html", f)}
    out = []
    for r in rows:
        base = re.sub(r"（.*?）", "", r["案例"]).split("/")[0].strip()
        keys = [base] + aliases.get(base, [])
        z = re.match(r"(S\d[ab]?|B1|B2)", r["区"])
        out.append({"n": base, "z": z.group(1) if z else "N/A", "ch": chapters(keys, files),
                    "g": r.get("等级", "")[:8], "sig": r.get("签名", "")[:80],
                    "fail": r.get("反例", "")[:80], "src": r.get("来源", "")[:40]})
    return out


HTML = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>真空球 · 工作台</title>
<style>
:root{--ink:#1a1a1a;--ochre:#b8862f;--verm:#9c2b1f;--cyan:#2e86ab;--paper:#fbfaf6;--line:#d8d4c8}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.7 "Times New Roman",SimSun,serif}
header{padding:18px 20px 10px;border-bottom:2px solid var(--ochre)}
h1{margin:0;font-size:24px;font-weight:600}
.sub{color:#666;font-size:13px;margin-top:4px}
nav{display:flex;gap:6px;flex-wrap:wrap;padding:10px 20px;border-bottom:1px solid var(--line);position:sticky;top:0;background:var(--paper);z-index:5}
nav button{font:inherit;font-size:14px;padding:6px 12px;background:none;border:1px solid var(--line);border-radius:2px;cursor:pointer}
nav button[aria-selected=true]{border-color:var(--ochre);color:var(--ochre);font-weight:700}
main{max-width:1080px;margin:0 auto;padding:16px 20px 60px}
section{display:none}section.on{display:block}
h2{font-size:18px;margin:8px 0 10px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px}
.card{border:1px solid var(--line);background:#fff;padding:10px 12px;border-radius:3px}
.card h3{margin:0 0 4px;font-size:15px}
.card p{margin:2px 0;font-size:13px;color:#444}
svg{display:block;width:100%;height:auto;background:#fff;border:1px solid var(--line)}
.controls{display:flex;gap:14px;flex-wrap:wrap;align-items:center;margin:10px 0;font-size:14px}
label.ck{display:flex;gap:6px;align-items:center}
#counts{font-size:13px;color:#333;background:#f3f1ea;border-left:3px solid var(--ochre);padding:6px 10px;margin:8px 0}
#panel{font-size:14px;border:1px solid var(--line);background:#fff;padding:10px 12px;min-height:96px}
.sliders{display:grid;grid-template-columns:120px 1fr 60px;gap:6px 10px;align-items:center;font-size:14px;max-width:680px}
input[type=range]{width:100%}
#zoneout{font-size:15px;margin:10px 0;padding:8px 12px;border:1px solid var(--line);background:#fff}
#why{font-size:13px;color:#444}#why li{margin:2px 0}
.row{display:flex;gap:8px;align-items:center;border-bottom:1px solid #eee;padding:4px 0;font-size:13px;cursor:pointer}
.row:hover{background:#f7f5ee}
.row b{min-width:150px}
table{border-collapse:collapse;width:100%;font-size:13px}
th,td{border-bottom:1px solid #e6e3da;padding:4px 6px;text-align:left;vertical-align:top}
th{background:#f3f1ea}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:760px){.two{grid-template-columns:1fr}}
footer{max-width:1080px;margin:0 auto;padding:0 20px 40px;color:#777;font-size:12px}
@media print{nav,.controls{display:none}section{display:block}svg{page-break-inside:avoid}}
</style></head><body>
<header><h1>真空球 · 工作台</h1>
<div class="sub">四轴、四开关、七区与 34 行台账；十六格＝命题 18.2 的实物。单文件、断网可用。</div></header>
<nav role="tablist">
<button role="tab" aria-selected="true" data-t="read">读</button>
<button role="tab" aria-selected="false" data-t="fig">图</button>
<button role="tab" aria-selected="false" data-t="sand">沙盘</button>
<button role="tab" aria-selected="false" data-t="judge">裁决</button>
<button role="tab" aria-selected="false" data-t="ask">问</button>
</nav>
<main>
<section id="read" class="on">
<h2>七区速查</h2>
<div class="grid" id="cards"></div>
<p style="font-size:13px;color:#666">来源：第 9.1、15.1、18 章；等级 B（判据可核）。</p>
</section>

<section id="fig">
<h2>十六格超立方（命题 18.2）</h2>
<svg id="cube" viewBox="0 0 620 420" role="img" aria-label="十六格超立方，可拖拽旋转" tabindex="0"></svg>
<div class="controls">
<label class="ck"><input type="checkbox" id="ckA"> A（不对称：S4 劈成 S4a／S4b）</label>
<label class="ck"><input type="checkbox" id="ckN"> N（非对易：S3 分叉为 S3／S3*）</label>
<label class="ck"><input type="checkbox" id="ckM"> M（不可通约：跳出为并列线）</label>
<button id="reset">复位视角</button>
<span style="color:#666">拖拽旋转；Tab 聚焦后方向键微调</span>
</div>
<div id="counts"></div>
<div id="panel">点一个顶点（或用 Tab＋Enter）看它属于哪一格、对应哪个案例。</div>
</section>

<section id="sand">
<h2>沙盘：拨四个轴，看落到哪一格</h2>
<div class="sliders" id="axes"></div>
<div class="controls">
<label class="ck"><input type="checkbox" id="sA"> A＝1</label>
<label class="ck"><input type="checkbox" id="sN"> N＝1</label>
<label class="ck"><input type="checkbox" id="sM"> M＝1</label>
</div>
<div id="zoneout"></div>
<ol id="why"></ol>
<div class="two">
<div><h3 style="font-size:15px">代价归属 w</h3><svg id="wtri" viewBox="0 0 320 260" role="img" aria-label="代价归属三角"></svg></div>
<div><h3 style="font-size:15px">w 三分量</h3><div class="sliders" id="wsliders"></div><p style="font-size:12px;color:#666">只作示意：三项归一化显示，不代替台账的 w 列。</p></div>
</div>
</section>

<section id="judge">
<h2>台账 · 34 行</h2>
<div class="two"><div id="list"></div><div id="detail" class="card"><p>点左边一行，看它的编码、章号与失败线。</p></div></div>
</section>

<section id="ask">
<h2>九问</h2>
<div id="qform"></div>
<div id="qout" class="card"><p>填完九问，给出暂定区与待补项。</p></div>
</section>
</main>
<footer>源：data/cases.csv、命题 18.2、判定树十一步。十六格计数与 <code>analysis/classify.py</code> 同源；纸面静帧见图 9.3。未发布、不碰 DOI、不入合集。</footer>
<script>
// <pure>
function zone(k,r,s,t,a,n){
  if(r===0&&k===1)return "S1";
  if(r===0&&s===1&&t===1)return "B1";
  if(r===0&&s===1&&t===0)return "S2";
  if(r===1&&t===1)return a?"S4b":"S4a";
  if(r===1&&t===0)return n?"S3":"S3*";
  if(r===0&&s===0&&t===1)return "B2";
  return "S0";
}
function cells(){
  const out=[];
  for(let k=0;k<2;k++)for(let r=0;r<2;r++)for(let s=0;s<2;s++)for(let t=0;t<2;t++){
    const set=new Set(); for(const a of [0,1])for(const n of [0,1]) set.add(zone(k,r,s,t,a,n));
    out.push({k:k,r:r,s:s,t:t,z:[...set]});
  }
  return out;
}
function counts(){
  const c={};cells().forEach(cell=>{cell.z.forEach(z=>{c[z]=(c[z]||0)+1/cell.z.length;});});
  Object.keys(c).forEach(z=>{c[z]=Math.round(c[z]*100)/100;});
  return c;
}
// </pure>
const DATA=__CASES__;
const ZONES=[["S0","真空","怎么切都一样；零点，不占案例"],["S1","稀缺","容量击穿；角点与排队"],["S2","选择","阈值判决；可重选"],["S3","反身","次序依赖；无迟滞"],["S4a","反馈迟滞","码可换；2C 带"],["S4b","锁定迟滞","码不可换；棘轮"],["S5","不可通约","只能并列"],["B1","窟窿","有实例、不设机制"],["B2","窟窿","可证为空"],["S3*","签名存疑","N=0 的反身"]];
document.getElementById('cards').innerHTML=ZONES.map(([z,n,d])=>`<div class="card"><h3>${z} ${n}</h3><p>${d}</p><p style="color:#666">案例：${(DATA.find(x=>x.z===z)||{}).n||"—"}</p></div>`).join('');
// 图：4D→2D 正交投影
let ang={xy:0.5,zw:0.4,xw:0.3,yz:0.2};
const svg=document.getElementById('cube');
function proj(v){
  let [x,y,z,w]=v;
  const c1=Math.cos(ang.xy),s1=Math.sin(ang.xy);
  [x,y]=[x*c1-y*s1,x*s1+y*c1];
  const c2=Math.cos(ang.zw),s2=Math.sin(ang.zw);
  [z,w]=[z*c2-w*s2,z*s2+w*c2];
  const c3=Math.cos(ang.xw),s3=Math.sin(ang.xw);
  [x,w]=[x*c3-w*s3,x*s3+w*c3];
  const c4=Math.cos(ang.yz),s4=Math.sin(ang.yz);
  [y,z]=[y*c4-z*s4,y*s4+z*c4];
  const d=2.6/(3+w*0.45);
  return {x:310+x*180*d,y:210+y*180*d,d:w};
}
const verts=[];for(let i=0;i<16;i++){verts.push([(i&1)?1:-1,(i&2)?1:-1,(i&4)?1:-1,(i&8)?1:-1]);}
const edges=[];for(let i=0;i<16;i++)for(let b=0;b<4;b++){const j=i^(1<<b);if(j>i)edges.push([i,j]);}
const SHADE={"S0":"#fff","S1":"#3a3a3a","S2":"#777","S3":"#222","S4a":"#999","S4b":"#555","B1":"#bbb","B2":"#eee","S3*":"#ddd"};
function vertexZone(v){const bit=b=>v[b]>0?1:0;return zone(bit(0),bit(1),bit(2),bit(3),1,1);}
function draw(){
  const A=document.getElementById('ckA').checked,N=document.getElementById('ckN').checked,M=document.getElementById('ckM').checked;
  const P=verts.map(proj);let s='';
  edges.forEach(([i,j])=>{s+=`<line x1="${P[i].x.toFixed(1)}" y1="${P[i].y.toFixed(1)}" x2="${P[j].x.toFixed(1)}" y2="${P[j].y.toFixed(1)}" stroke="#c9c5b9" stroke-width="1"/>`;});
  verts.forEach((v,i)=>{
    let z=vertexZone(v); if(z==="S4a"&&A)z="S4a"; if(z==="S3"&&N)z="S3";
    const label=M?"S5":(z==="S3"&&N?"S3/S3*":(z.startsWith("S4")&&A?z:z));
    s+=`<circle data-i="${i}" tabindex="0" role="button" aria-label="${label}" cx="${P[i].x.toFixed(1)}" cy="${P[i].y.toFixed(1)}" r="8" fill="${M?'#ddd':SHADE[z]||'#888'}" stroke="#333" stroke-width="1.4"/>`;
    s+=`<text x="${(P[i].x+11).toFixed(1)}" y="${(P[i].y-9).toFixed(1)}" font-size="10" fill="#333">${label}</text>`;
  });
  if(M){s+=`<line x1="40" y1="380" x2="580" y2="380" stroke="#9c2b1f" stroke-width="2" stroke-dasharray="6 4"/><text x="40" y="370" font-size="11" fill="#9c2b1f">M=1：跳出为一条并列线，排序失效</text>`;}
  svg.innerHTML=s;
  svg.querySelectorAll('circle').forEach(c=>c.addEventListener('click',()=>pick(+c.dataset.i)));
  svg.querySelectorAll('circle').forEach(c=>c.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(+c.dataset.i);}}));
  const c=counts();
  document.getElementById('counts').textContent=`本页复现 16 格计数：S1 ${c.S1}｜S2 ${c.S2}｜S3 ${(c.S3||0)+(c['S3*']||0)}（其中 S3* ${c['S3*']||0}）｜S4a ${c.S4a}｜S4b ${c.S4b}｜S0 ${c.S0}｜B1 ${c.B1}｜B2 ${c.B2}`;
}
function pick(i){
  const v=verts[i],bit=b=>v[b]>0?1:0;
  const z=vertexZone(v);const A=document.getElementById('ckA').checked,N=document.getElementById('ckN').checked;
  const zz=(z==="S4a"&&A)?"S4a／S4b":(z==="S3"&&N?"S3／S3*":z);
  const ex=DATA.find(x=>x.z===z)||DATA.find(x=>x.z.startsWith(z))||{n:"（暂无）",ch:"—",g:"—"};
  document.getElementById('panel').innerHTML=`<b>顶点 ${i}：</b>κ${bit(0)?'>1':'≤1'}、ρ${bit(1)?'>1':'≤1'}、σ̃${bit(2)?'>1':'≤1'}、θ${bit(3)?'>θ*':'≤θ*'} → <b>${zz}</b><br>例：${ex.n}（章节 ${ex.ch}；等级 ${ex.g}）<br>判定：先问 M、G，再看 ρ 与 κ；ρ>1 时由 θ 与 A／N 分岔。`;
}
['ckA','ckN','ckM'].forEach(id=>document.getElementById(id).addEventListener('change',draw));
document.getElementById('reset').onclick=()=>{ang={xy:0.5,zw:0.4,xw:0.3,yz:0.2};draw();};
let drag=null;
svg.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY};svg.setPointerCapture(e.pointerId);});
svg.addEventListener('pointermove',e=>{if(!drag)return;ang.xy+=(e.clientX-drag.x)*0.006;ang.zw+=(e.clientY-drag.y)*0.006;drag={x:e.clientX,y:e.clientY};draw();});
svg.addEventListener('pointerup',()=>{drag=null;});
svg.addEventListener('keydown',e=>{const k=e.key;if(k==='ArrowLeft')ang.xy-=0.06;else if(k==='ArrowRight')ang.xy+=0.06;else if(k==='ArrowUp')ang.xw-=0.06;else if(k==='ArrowDown')ang.xw+=0.06;else return;e.preventDefault();draw();});
// 沙盘
const AX=[["κ","容量紧度"],["ρ","反身增益"],["σ̃","选择强度"],["θ","快慢比"]];
document.getElementById('axes').innerHTML=AX.map(([s,n],i)=>`<label for="ax${i}">${s} ${n}</label><input id="ax${i}" type="range" min="0" max="2" step="0.05" value="${i===0?1.2:0.8}"><output id="o${i}">—</output>`).join('');
function sand(){
  const val=i=>+document.getElementById('ax'+i).value;
  const [k,r,s,t]=[val(0),val(1),val(2),val(3)];
  [0,1,2,3].forEach(i=>document.getElementById('o'+i).textContent=val(i).toFixed(2));
  const A=document.getElementById('sA').checked?1:0,N=document.getElementById('sN').checked?1:0,M=document.getElementById('sM').checked?1:0;
  const z=M?"S5":zone(k>1?1:0,r>1?1:0,s>1?1:0,t>1?1:0,A,N);
  document.getElementById('zoneout').innerHTML=`落点：<b>${z}</b>　（κ${k>1?'>1':'≤1'}、ρ${r>1?'>1':'≤1'}、σ̃${s>1?'>1':'≤1'}、θ${t>1?'>θ*':'≤θ*'}；M=${M}、A=${A}、N=${N}）`;
  const steps=[];
  if(M)steps.push("步 1：M=1 → S5（总闸，后面不必问）");
  else if(r<=1&&k>1)steps.push("步 3：ρ≤1 且 κ>1 → S1（容量击穿，无论快慢）");
  else if(r<=1&&s>1)steps.push(t>1?"步 4：ρ≤1、σ̃>1、θ>θ* → B1（不可逆选择、无反馈）":"步 5：ρ≤1、σ̃>1、θ≤θ* → S2（阈值判决）");
  else if(r>1&&t>1)steps.push(A?"步 6：ρ>1、θ>θ*、A=1 → S4b（锁定迟滞）":"步 7：ρ>1、θ>θ*、A=0 → S4a（反馈迟滞）");
  else if(r>1&&t<=1)steps.push(N?"步 8：ρ>1、θ≤θ*、N=1 → S3（操作非对易）":"步 9：ρ>1、θ≤θ*、N=0 → S3*（签名存疑）");
  else if(r<=1&&s<=1&&t>1)steps.push("步 10：ρ≤1、σ̃≤1、θ>θ* → B2（可证为空）");
  else steps.push("步 11：其余 → S0（真空）");
  document.getElementById('why').innerHTML=steps.map(x=>`<li>${x}</li>`).join('');
}
[0,1,2,3].forEach(i=>document.getElementById('ax'+i).addEventListener('input',sand));
['sA','sN','sM'].forEach(id=>document.getElementById(id).addEventListener('change',sand));
const WS=[["w_c","编码"],["w_t","延迟"],["w_g","协调"]];
document.getElementById('wsliders').innerHTML=WS.map(([s,n],i)=>`<label for="w${i}">${n}</label><input id="w${i}" type="range" min="0" max="1" step="0.05" value="${i===0?0.5:0.25}"><output id="wo${i}">—</output>`).join('');
function wtri(){
  const w=[0,1,2].map(i=>+document.getElementById('w'+i).value);const sum=w[0]+w[1]+w[2]||1;
  const p=w.map(x=>x/sum);p.forEach((x,i)=>document.getElementById('wo'+i).textContent=x.toFixed(2));
  const P=[[160,40],[60,210],[260,210]];const x=p[0]*P[0][0]+p[1]*P[1][0]+p[2]*P[2][0],y=p[0]*P[0][1]+p[1]*P[1][1]+p[2]*P[2][1];
  document.getElementById('wtri').innerHTML=`<path d="M160,40 L60,210 L260,210 Z" fill="none" stroke="#333"/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="6" fill="#9c2b1f"/><text x="150" y="30" font-size="11">编码</text><text x="36" y="226" font-size="11">延迟</text><text x="240" y="226" font-size="11">协调</text>`;
}
[0,1,2].forEach(i=>document.getElementById('w'+i).addEventListener('input',wtri));
// 裁决
document.getElementById('list').innerHTML=DATA.map((d,i)=>`<div class="row" data-i="${i}" tabindex="0"><b>${d.n}</b><span>${d.z}</span><span style="color:#666">章 ${d.ch}</span></div>`).join('');
function detail(i){const d=DATA[i];document.getElementById('detail').innerHTML=`<h3 style="margin:0 0 6px">${d.n}</h3><p>区：<b>${d.z}</b>　等级：${d.g}　主要章节：${d.ch}</p><p>签名：${d.sig||"—"}</p><p>失败线：${d.fail||"—"}</p><p style="color:#666">来源：${d.src||"—"}</p>`;}
document.querySelectorAll('#list .row').forEach(r=>{r.addEventListener('click',()=>detail(+r.dataset.i));r.addEventListener('keydown',e=>{if(e.key==='Enter'){detail(+r.dataset.i);}});});
// 问
const Q=[["q1","有边界事件吗（击穿／翻转／锁定／不可逆）？"],["q2","观测层写清了吗（规范／存量／场／平台／包）？"],["q3","σ* 与 θ* 声明了吗？"],["q4","谁被切、切法贵不贵（κ）？"],["q5","有反馈吗（ρ）？"],["q6","选择压多大（σ̃）？"],["q7","慢变量多慢（θ）？"],["q8","码能不能换（A）？操作共享状态吗（N）？"],["q9","有没有共同量度（M）？有没有新层（G）？"]];
document.getElementById('qform').innerHTML=Q.map(([id,t])=>`<p style="font-size:14px;margin:6px 0">${t}<br><select id="${id}"><option value="">—</option><option value="1">是</option><option value="0">否</option><option value="na">N/A</option></select></p>`).join('')+`<button id="qgo">给出暂定区</button>`;
document.getElementById('qgo').onclick=()=>{
  const g=id=>document.getElementById(id).value;
  const miss=[];
  if(g('q1')!=='1')miss.push("准入：无边界事件 → N/A（不进图）");
  if(g('q3')!=='1')miss.push("阈值未声明 → 不可判");
  if(g('q2')!=='1')miss.push("观测层未写 → 区不可执行");
  let out="暂定：不可判（先补上面几项）";
  if(g('q1')==='1'&&g('q3')==='1'&&g('q2')==='1'){
    const M=g('q9')==='1'?"1":"0";
    out=M==="1"?"暂定：S5（并列）":"暂定：需按四轴符号判（用“沙盘”拨一下；本页不替你填读数）";
  }
  document.getElementById('qout').innerHTML=`<p>${out}</p>`+(miss.length?`<p>待补：</p><ul>${miss.map(x=>`<li>${x}</li>`).join('')}</ul>`:"");
};
// 切换
document.querySelectorAll('nav button').forEach(b=>b.onclick=()=>{document.querySelectorAll('nav button').forEach(x=>x.setAttribute('aria-selected',x===b));document.querySelectorAll('main section').forEach(s=>s.classList.toggle('on',s.id===b.dataset.t));if(b.dataset.t==='fig')draw();if(b.dataset.t==='sand'){sand();wtri();}});
draw();sand();wtri();
</script></body></html>
"""


def main():
    cases = load()
    html = HTML.replace("__CASES__", json.dumps(cases, ensure_ascii=False, separators=(",", ":")))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(html)
    print(f"wrote {OUT} {os.path.getsize(OUT)/1024:.0f} KB, {len(cases)} cases")


if __name__ == "__main__":
    main()
