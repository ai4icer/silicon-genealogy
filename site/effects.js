/* Silicon Genealogy visual effects layer.
   Batch 1: 1 signal-trace path pulse / 2 wafer die institution map / 3 orbit radial tree.
   Reads window.GRAPH / window.INST only; never mutates data. */
(function(){
"use strict";
var reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,function(c){
  return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
function waitFor(cond,cb){var n=0;(function t(){if(cond())return cb();
  if(++n>300)return; setTimeout(t,100);})();}

waitFor(function(){return window.GRAPH&&window.GRAPH.persons&&window.GRAPH.persons.length;},init);

function init(){
var G=window.GRAPH, byId=new Map(G.persons.map(function(p){return[p.id,p];}));
var advOf=new Map(), stuOf=new Map(), coAdj=new Map(), advKind=new Map();
(G.advisor_edges||[]).forEach(function(e){
  if(!advOf.has(e.student))advOf.set(e.student,[]);
  if(!stuOf.has(e.advisor))stuOf.set(e.advisor,[]);
  advOf.get(e.student).push(e.advisor); stuOf.get(e.advisor).push(e.student);
  advKind.set(e.student+"|"+e.advisor,e.relation_type||"phd");
});
(G.edges||[]).forEach(function(e){
  if(!coAdj.has(e.source))coAdj.set(e.source,[]);
  if(!coAdj.has(e.target))coAdj.set(e.target,[]);
  coAdj.get(e.source).push(e.target); coAdj.get(e.target).push(e.source);
});
function nameOf(id){var p=byId.get(id);return p?(p.name_zh||p.name):id;}
function resolve(q){
  q=(q||"").trim(); if(!q)return null;
  var lq=q.toLowerCase(), hit=null;
  for(var i=0;i<G.persons.length;i++){var p=G.persons[i];
    if(p.name.toLowerCase()===lq||p.name_zh===q)return p;}
  var toks=lq.split(/\s+/).filter(Boolean);
  for(var j=0;j<G.persons.length;j++){var p2=G.persons[j],ln=p2.name.toLowerCase();
    if(toks.every(function(t){return ln.includes(t);})||(p2.name_zh&&p2.name_zh.includes(q))){hit=p2;break;}}
  return hit;
}
var allAdj=new Map();
function neighbors(id){
  var r=allAdj.get(id);
  if(!r){r=(advOf.get(id)||[]).concat(stuOf.get(id)||[],coAdj.get(id)||[]);
    allAdj.set(id,r);}
  return r;
}
function bfs(a,b){ /* bidirectional: coauthor graph is dense, one-way BFS explodes */
  if(a===b)return[a];
  var prevA=new Map([[a,null]]),prevB=new Map([[b,null]]);
  var frontA=[a],frontB=[b];
  function expand(front,prev,other){
    var next=[];
    for(var i=0;i<front.length;i++){var nbs=neighbors(front[i]);
      for(var j=0;j<nbs.length;j++){var nb=nbs[j];
        if(prev.has(nb))continue; prev.set(nb,front[i]);
        if(other.has(nb))return nb;
        next.push(nb);}}
    front.length=0; for(var k=0;k<next.length;k++)front.push(next[k]);
    return null;
  }
  while(frontA.length&&frontB.length){
    var meet=frontA.length<=frontB.length
      ?expand(frontA,prevA,prevB):expand(frontB,prevB,prevA);
    if(meet){
      var left=[],c=meet;
      while(c){left.unshift(c);c=prevA.get(c);}
      c=prevB.get(meet);
      while(c){left.push(c);c=prevB.get(c);}
      return left;
    }
  }
  return null;
}
function kindOf(a,b){
  if(advKind.has(a+"|"+b))return advKind.get(a+"|"+b)==="phd"?"导师 mentor":advKind.get(a+"|"+b);
  if(advKind.has(b+"|"+a))return advKind.get(b+"|"+a)==="phd"?"学生 student":advKind.get(b+"|"+a);
  return "合作 coauthor";
}

/* ---------- 1. signal trace path pulse ---------- */
var traceAnim=null;
function renderTrace(host,path){
  if(!host||!path||path.length<2)return;
  var old=host.querySelector(".fx-trace"); if(old)old.remove();
  var W=760,H=104,n=path.length;
  var xs=path.map(function(_,i){return n===1?W/2:56+(W-112)*i/(n-1);});
  var ys=path.map(function(_,i){return i%2?66:34;});
  var pts=[];
  for(var i=0;i<n;i++){
    if(i>0){var mx=(xs[i-1]+xs[i])/2;pts.push([mx,ys[i-1]],[mx,ys[i]]);}
    pts.push([xs[i],ys[i]]);
  }
  var d="M"+pts.map(function(p){return p[0].toFixed(1)+" "+p[1];}).join(" L");
  var s='<div class="fx-cap">SIGNAL TRACE · 信号寻径（师承+合作最短） · '+(n-1)+' hops</div>'
    +'<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="signal trace path">'
    +'<path class="fx-wire" d="'+d+'"/><path class="fx-wire-lit" d="'+d+'"/>';
  path.forEach(function(id,i){
    var nm=nameOf(id); if(nm.length>14)nm=nm.slice(0,13)+"…";
    var above=ys[i]<50;
    s+='<circle class="fx-via'+(i===0||i===n-1?" on":"")+'" cx="'+xs[i]+'" cy="'+ys[i]+'" r="6"/>'
      +'<text x="'+xs[i]+'" y="'+(above?ys[i]-13:ys[i]+22)+'" text-anchor="middle">'+esc(nm)+'</text>';
    if(i<n-1)s+='<text class="fx-kind" x="'+((xs[i]+xs[i+1])/2)+'" y="'+(H-4)+'" text-anchor="middle">'
      +esc(kindOf(path[i],path[i+1]))+'</text>';
  });
  s+='<circle class="fx-pulse" r="5" cx="'+xs[0]+'" cy="'+ys[0]+'"/></svg>';
  var box=document.createElement("div");box.className="fx-trace";box.innerHTML=s;
  host.appendChild(box);
  if(reduced)return;
  var wire=box.querySelector(".fx-wire"),pulse=box.querySelector(".fx-pulse");
  var L=wire.getTotalLength(),t0=performance.now();
  if(traceAnim)cancelAnimationFrame(traceAnim);
  (function frame(now){
    if(!box.isConnected)return;
    var k=((now-t0)%2800)/2800, pt=wire.getPointAtLength(k*L);
    pulse.setAttribute("cx",pt.x);pulse.setAttribute("cy",pt.y);
    traceAnim=requestAnimationFrame(frame);
  })(t0);
}
function hookTrace(btnId,aId,bId,outId){
  var btn=document.getElementById(btnId); if(!btn)return;
  btn.addEventListener("click",function(){
    setTimeout(function(){
      var pa=resolve(document.getElementById(aId).value),
          pb=resolve(document.getElementById(bId).value);
      if(pa&&pb)renderTrace(document.getElementById(outId),bfs(pa.id,pb.id));
    },60);
  });
}
hookTrace("distBtn","distA","distB","distResult");
(function(){var q=new URLSearchParams(location.search);
  if(q.get("a")&&q.get("b")&&document.getElementById("distA")){
    document.getElementById("distA").value=q.get("a");
    document.getElementById("distB").value=q.get("b");
    waitFor(function(){return window.SG;},function(){document.getElementById("distBtn").click();});}})();
hookTrace("kinBtn","kinA","kinB","kinOut");
var randOut=document.getElementById("randOut");
if(randOut)new MutationObserver(function(){
  var bs=randOut.querySelectorAll("b");
  if(bs.length>=2&&!randOut.querySelector(".fx-trace")){
    var pa=resolve(bs[0].textContent),pb=resolve(bs[1].textContent);
    if(pa&&pb)renderTrace(randOut,bfs(pa.id,pb.id));
  }
}).observe(randOut,{childList:true});

/* ---------- 2. wafer die institution map ---------- */
var inst=document.getElementById("inst");
if(inst)waitFor(function(){return window.INST;},function(){
  function draw(){
    if(inst.querySelector(".fx-wafer"))return;
    var table=inst.querySelector(".tblwrap"); if(!table)return;
    var zh=(document.getElementById("langBtn")||{}).textContent!=="中文";
    var rows=window.INST.institutions.filter(function(x){return x.m&&x.m.power>0;})
      .sort(function(a,b){return b.m.power-a.m.power;}).slice(0,49);
    if(!rows.length)return;
    var max=rows[0].m.power, cols=9, cell=100/cols, pos=[];
    for(var r=0;r<cols;r++)for(var c=0;c<cols;c++){
      var dx=c-(cols-1)/2,dy=r-(cols-1)/2;
      if(dx*dx+dy*dy<=17)pos.push({c:c,r:r,d:dx*dx+dy*dy});
    }
    pos.sort(function(a,b){return a.d-b.d;});
    var dies=rows.slice(0,pos.length).map(function(x,i){
      var p=pos[i],k=Math.sqrt(x.m.power/max);
      var bg="rgba(168,74,24,"+(0.14+0.72*k).toFixed(2)+")";
      var nm=zh&&x.name_zh?x.name_zh:x.name;
      var lab=i<16?'<b>'+esc(nm.length>10?nm.slice(0,9)+"…":nm)+'</b>'
        +'<span class="fx-die-v">'+Math.round(x.m.power)+'</span>':"";
      return '<div class="fx-die" role="button" tabindex="0" data-fxinst="'+esc(x.name)+'"'
        +' title="'+esc(nm)+" · "+(zh?"战力":"power")+" "+x.m.power+" · "+x.m.scholars+(zh?" 学者":" scholars")+'"'
        +' style="left:'+(p.c*cell)+'%;top:'+(p.r*cell)+'%;width:'+cell+'%;height:'+cell+'%;background:'+bg+'">'
        +lab+"</div>";
    }).join("");
    var box=document.createElement("div");box.className="fx-wafer";
    box.innerHTML='<div class="fx-cap">WAFER MAP · '+(zh?"机构晶圆图":"Institution wafer map")+'</div>'
      +'<div class="fx-wafer-in">'+dies+"</div>"
      +'<div class="fx-note">'+(zh
        ?"每颗 die 是一个机构，铜色深浅 = 成员加权分合计（战力），中心为最高；点 die 展开下方榜单对应机构。口径同机构榜：库内覆盖，非机构质量排名。"
        :"Each die is an institution; copper depth = summed member weighted score, highest at center. Click a die to open it in the table below. Same method as the institution board: in-library coverage, not a quality ranking.")
      +"</div>";
    table.parentNode.insertBefore(box,table);
    box.querySelectorAll("[data-fxinst]").forEach(function(el){
      function go(){var a=inst.querySelector('[data-inst="'+CSS.escape(el.dataset.fxinst)+'"]');
        if(a){a.click();a.scrollIntoView({block:"center",behavior:reduced?"auto":"smooth"});}}
      el.addEventListener("click",go);
      el.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();go();}});
    });
  }
  new MutationObserver(function(){draw();}).observe(inst,{childList:true});
  draw();
});

/* ---------- 3. orbit radial tree ---------- */
var focusEl=document.getElementById("focus");
if(focusEl){
  var bar=document.createElement("div");bar.className="fx-viewbar";
  bar.innerHTML='<button type="button" class="on" data-fxview="focus">聚焦式 Focus</button>'
    +'<button type="button" data-fxview="orbit">Orbit 轨道</button>';
  focusEl.parentNode.insertBefore(bar,focusEl);
  var orbit=document.createElement("div");orbit.className="fx-orbit";orbit.hidden=true;
  focusEl.parentNode.insertBefore(orbit,focusEl.nextSibling);
  var orbitOn=false;
  function focusId(){
    if(window.SG&&window.SG.focus)return window.SG.focus();
    var q=new URLSearchParams(location.search).get("person");
    return q&&byId.has(q)?q:null;
  }
  function ring(ids,r,cx,cy,cls,cap,labelEvery){
    var s="",list=ids.slice(0,cap);
    list.forEach(function(id,i){
      var a=2*Math.PI*i/Math.max(list.length,1)-Math.PI/2;
      var x=cx+r*Math.cos(a),y=cy+r*Math.sin(a);
      s+='<line class="fx-spoke" x1="'+cx+'" y1="'+cy+'" x2="'+x.toFixed(1)+'" y2="'+y.toFixed(1)+'"/>'
        +'<g class="fx-onode '+cls+'" data-fxid="'+esc(id)+'"><title>'+esc(nameOf(id))+'</title>'
        +'<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+(cls==="adv"?11:8)+'"/>';
      if(i%labelEvery===0){
        var nm=nameOf(id); if(nm.length>10)nm=nm.slice(0,9)+"…";
        var anchor=Math.cos(a)>0.35?"start":Math.cos(a)<-0.35?"end":"middle";
        s+='<text x="'+(x+14*Math.cos(a)).toFixed(1)+'" y="'+(y+14*Math.sin(a)+4).toFixed(1)
          +'" text-anchor="'+anchor+'">'+esc(nm)+"</text>";
      }
      s+="</g>";
    });
    return s;
  }
  function drawOrbit(){
    var id=focusId(); if(!id){orbit.innerHTML='<div class="fx-note">先在上方输入名字聚焦一位学者，再看 Orbit。Focus a scholar above first.</div>';return;}
    var cx=380,cy=300;
    var advs=(advOf.get(id)||[]).slice();
    var grand=[];advs.forEach(function(a){(advOf.get(a)||[]).forEach(function(g){
      if(grand.indexOf(g)<0&&g!==id)grand.push(g);});});
    var kids=(stuOf.get(id)||[]).slice();
    var grandKids=[];kids.forEach(function(k){(stuOf.get(k)||[]).forEach(function(g){
      if(grandKids.indexOf(g)<0)grandKids.push(g);});});
    var s='<svg viewBox="0 0 760 600" role="img" aria-label="orbit radial tree">';
    [86,150,228,282].forEach(function(r){s+='<circle class="fx-ring" cx="'+cx+'" cy="'+cy+'" r="'+r+'"/>';});
    [[282,"徒孙 GRAND-STUDENTS "+grandKids.length],[228,"学生 STUDENTS "+kids.length],
     [150,"师祖 GRAND-MENTORS "+grand.length],[86,"导师 MENTORS "+advs.length]]
     .forEach(function(rl){s+='<text class="fx-ringlab" text-anchor="end" x="'
       +(cx-rl[0]*0.71).toFixed(0)+'" y="'+(cy-rl[0]*0.71-4).toFixed(0)+'">'+rl[1]+"</text>";});
    s+=ring(grandKids,282,cx,cy,"gk",72,6);
    s+=ring(kids,228,cx,cy,"kid",40,2);
    s+=ring(grand,150,cx,cy,"adv",16,1);
    s+=ring(advs,86,cx,cy,"adv",12,1);
    var p=byId.get(id);
    s+='<rect x="'+(cx-34)+'" y="'+(cy-34)+'" width="68" height="68" fill="var(--hl,#f7e3c8)" stroke="var(--poly,#a84a18)" stroke-width="2.4"/>'
      +'<text class="fx-center-name" x="'+cx+'" y="'+(cy+58)+'" text-anchor="middle">'+esc(nameOf(id))+'</text>'
      +(p&&p.name_zh?'<text x="'+cx+'" y="'+(cy+76)+'" text-anchor="middle" fill="var(--muted)">'+esc(p.name)+"</text>":"")
      +"</svg>"
      +'<div class="fx-note">中心为本人（die），内环导师/师祖，外环学生/徒孙；点任一节点换他为中心。Center is the scholar; inner rings mentors, outer rings students. Click a node to re-center.'
      +(kids.length>40||grandKids.length>72?" 图中学生/徒孙已截断显示，完整名单见聚焦式。":"")+"</div>";
    orbit.innerHTML=s;
    orbit.querySelectorAll("[data-fxid]").forEach(function(g){
      g.addEventListener("click",function(){
        if(window.SG&&window.SG.setFocus)window.SG.setFocus(g.dataset.fxid,false);
        setTimeout(drawOrbit,80);
      });
    });
  }
  bar.querySelectorAll("[data-fxview]").forEach(function(b){
    b.addEventListener("click",function(){
      orbitOn=b.dataset.fxview==="orbit";
      bar.querySelectorAll("button").forEach(function(x){x.classList.toggle("on",x===b);});
      orbit.hidden=!orbitOn;
      focusEl.style.display=orbitOn?"none":"";
      var tree=document.getElementById("tree"),pager=document.getElementById("pager");
      if(tree)tree.style.display=orbitOn?"none":"";
      if(pager)pager.style.display=orbitOn?"none":"";
      if(orbitOn)drawOrbit();
    });
  });
  if(location.hash.indexOf("orbit")>=0)
    bar.querySelector('[data-fxview="orbit"]').click();
  new MutationObserver(function(){if(orbitOn)drawOrbit();})
    .observe(focusEl,{childList:true});

}
/* ---------- 5/6/7. terrain + overlay/density + depth + showcase (index) ---------- */
var distEl=document.getElementById("dist");
if(distEl){
  var FIELDS=["pll","analog","rf","rfic","rfid","trx","adc","power","serdes","digital","eda","device"];
  var FCOL=["#245a8f","#a84a18","#2e6b4f","#7a4a8f","#b03a5b","#1f7a7a",
            "#8f6a1f","#4a5db0","#6b8f2e","#90502e","#2e7ab0","#5b4a8f"];
  var pts=G.persons.filter(function(p){return p.first_year&&p.weighted&&p.weighted.score>0;})
    .map(function(p){return{y:p.first_year,s:p.weighted.score,
      f:FIELDS.indexOf((p.fields||[])[0]),id:p.id};});
  pts.sort(function(a,b){return b.s-a.s;});
  if(pts.length>6000)pts=pts.slice(0,6000);
  var years=pts.map(function(p){return p.y;});
  var yMin=Math.max(1950,Math.min.apply(null,years)),yMax=Math.max.apply(null,years);
  var panel=document.createElement("div");panel.className="fx-panel";panel.id="fxTerrainPanel";
  panel.innerHTML='<h2>年代地形 · 生长回放 <span style="color:var(--muted);font-size:13px">Terrain &amp; replay</span></h2>'
    +'<p class="fx-sub">横轴 = 库内首篇论文年（活跃年代代理，非出生/学位年），纵轴 = 加权分（对数）。'
    +'拖年份滑杆或点播放，看 IC 谱系逐年点亮；Overlay 按年代换色，Density 看领域最忙处。'
    +' X = first in-library paper year (activity proxy), Y = weighted score (log).</p>'
    +'<div class="fx-modes" role="tablist">'
    +'<button type="button" class="on" data-fxmode="terrain">年代地形 Terrain</button>'
    +'<button type="button" data-fxmode="overlay">Overlay 年代</button>'
    +'<button type="button" data-fxmode="density">Density 热力</button></div>'
    +'<div class="fx-yearbar"><button type="button" id="fxPlay">▶ 回放 Replay</button>'
    +'<input type="range" id="fxYear" min="'+yMin+'" max="'+yMax+'" value="'+yMax+'" step="1" aria-label="year">'
    +'<span class="fx-year" id="fxYearLab"></span></div>'
    +'<canvas id="fxTerrain"></canvas>'
    +'<div class="fx-depthbar"><b>深度展开 Depth</b>'
    +'<input type="range" id="fxDepth" min="1" max="3" step="1" value="2" aria-label="depth">'
    +'<span class="fx-dlab" id="fxDepthLab"></span></div>'
    +'<svg id="fxEgo" viewBox="0 0 760 520" role="img" aria-label="ego depth view"></svg>'
    +'<p class="fx-sub">深度图以当前中心学者为 die，环 = 跳数（师承+合作），点节点换中心。'
    +' Rings are hops from the current center scholar; click to re-center.</p>';
  distEl.parentNode.insertBefore(panel,distEl.nextSibling);
  var cv=document.getElementById("fxTerrain"),ctx=cv.getContext("2d");
  var mode="terrain",year=yMax,playing=false,playTimer=null;
  var yearEl=document.getElementById("fxYear"),yearLab=document.getElementById("fxYearLab");
  function drawTerrain(){
    var r=cv.getBoundingClientRect(),dpr=Math.min(2,devicePixelRatio||1);
    if(cv.width!==Math.round(r.width*dpr)){cv.width=r.width*dpr;cv.height=340*dpr;}
    var W=cv.width,H=cv.height,padL=44*dpr,padB=26*dpr,padT=12*dpr,padR=12*dpr;
    var dark=matchMedia("(prefers-color-scheme: dark)").matches;
    ctx.clearRect(0,0,W,H);
    var sMax=Math.log10(Math.max.apply(null,pts.map(function(p){return p.s;}))+1);
    function X(y){return padL+(W-padL-padR)*(y-yMin)/Math.max(1,yMax-yMin);}
    function Y(s){return H-padB-(H-padT-padB)*Math.log10(s+1)/sMax;}
    ctx.strokeStyle=dark?"#2c3846":"#c7d0da";ctx.fillStyle=dark?"#a7b4c2":"#4d5a68";
    ctx.font=(11*dpr)+"px monospace";ctx.lineWidth=dpr;
    for(var gy=Math.ceil(yMin/10)*10;gy<=yMax;gy+=10){
      ctx.beginPath();ctx.moveTo(X(gy),padT);ctx.lineTo(X(gy),H-padB);ctx.stroke();
      ctx.fillText(gy,X(gy)-14*dpr,H-8*dpr);}
    [1,10,100].forEach(function(s){if(Math.log10(s+1)<=sMax){
      ctx.fillText(s,8*dpr,Y(s)+4*dpr);}});
    var shown=pts.filter(function(p){return p.y<=year;});
    if(mode==="density"){
      var bins={},bw=(W-padL-padR)/56,bh=(H-padT-padB)/28;
      shown.forEach(function(p){
        var bx=Math.min(55,Math.floor((X(p.y)-padL)/bw)),
            by=Math.min(27,Math.floor((Y(p.s)-padT)/bh));
        bins[bx+","+by]=(bins[bx+","+by]||0)+1;});
      var bmax=Math.max.apply(null,Object.values(bins).concat([1]));
      Object.keys(bins).forEach(function(k){
        var xy=k.split(","),v=bins[k]/bmax;
        ctx.fillStyle="rgba(168,74,24,"+(0.08+0.82*Math.sqrt(v)).toFixed(2)+")";
        ctx.fillRect(padL+xy[0]*bw,padT+xy[1]*bh,bw-1,bh-1);});
    }else{
      shown.forEach(function(p){
        if(mode==="overlay"){
          var t=(p.y-yMin)/Math.max(1,yMax-yMin);
          ctx.fillStyle="rgba("+Math.round(36+168*t)+","+Math.round(90-16*t)+","
            +Math.round(143-111*t)+",.75)";
        }else ctx.fillStyle=(p.f>=0?FCOL[p.f]:"#8a94a2")+"";
        ctx.globalAlpha=mode==="terrain"?0.72:1;
        ctx.beginPath();ctx.arc(X(p.y),Y(p.s),Math.max(1.2,Math.sqrt(p.s)/4)*dpr,0,7);ctx.fill();
      });
      ctx.globalAlpha=1;
    }
    yearLab.textContent=year+" · 样本 "+shown.length.toLocaleString()+" 人";
  }
  panel.querySelectorAll("[data-fxmode]").forEach(function(b){
    b.addEventListener("click",function(){mode=b.dataset.fxmode;
      panel.querySelectorAll("[data-fxmode]").forEach(function(x){
        x.classList.toggle("on",x===b);});
      drawTerrain();});
  });
  yearEl.addEventListener("input",function(){year=+yearEl.value;
    requestAnimationFrame(drawTerrain);});
  document.getElementById("fxPlay").addEventListener("click",function(){
    var btn=this;
    if(playing){playing=false;clearInterval(playTimer);btn.textContent="▶ 回放 Replay";return;}
    if(reduced){year=yMax;yearEl.value=year;drawTerrain();return;}
    playing=true;btn.textContent="⏸ 暂停 Pause";year=yMin;
    playTimer=setInterval(function(){
      year+=2;if(year>=yMax){year=yMax;playing=false;
        clearInterval(playTimer);btn.textContent="▶ 回放 Replay";}
      yearEl.value=year;drawTerrain();
    },90);
  });
  new IntersectionObserver(function(es){
    if(es[0].isIntersecting)drawTerrain();
  },{threshold:0.05}).observe(cv);
  addEventListener("resize",function(){requestAnimationFrame(drawTerrain);});

  /* depth ego view */
  var depthEl=document.getElementById("fxDepth"),
      depthLab=document.getElementById("fxDepthLab"),
      ego=document.getElementById("fxEgo");
  function drawEgo(){
    var center=window.SG&&window.SG.center();
    if(!center||!byId.has(center)){ego.innerHTML="";return;}
    var depth=+depthEl.value,cap=[0,28,70,120][depth];
    var seen=new Map([[center,0]]),front=[center];
    for(var d=1;d<=depth;d++){var next=[];
      front.forEach(function(id){neighbors(id).forEach(function(nb){
        if(!seen.has(nb)&&seen.size<cap){seen.set(nb,d);next.push(nb);}});});
      front=next;}
    var byHop=[[],[],[],[]];
    seen.forEach(function(h,id){if(h>0)byHop[h].push(id);});
    var cx=380,cy=260,s="";
    [86,158,228].slice(0,depth).forEach(function(r){
      s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+r+'" fill="none" stroke="var(--line)" stroke-dasharray="3 5"/>';});
    var pos=new Map([[center,[cx,cy]]]);
    byHop.forEach(function(ids,h){if(!h)return;
      var r=[0,86,158,228][h];
      ids.forEach(function(id,i){
        var a=2*Math.PI*i/Math.max(ids.length,1)-Math.PI/2+h*0.35;
        pos.set(id,[cx+r*Math.cos(a)*1.42,cy+r*Math.sin(a)]);});});
    seen.forEach(function(h,id){if(!h)return;
      var p=pos.get(id);
      s+='<line class="fx-spoke" x1="'+cx+'" y1="'+cy+'" x2="'+p[0].toFixed(1)+'" y2="'+p[1].toFixed(1)+'"/>';});
    seen.forEach(function(h,id){if(!h)return;var p=pos.get(id);
      s+='<g class="fx-enode" data-fxid="'+esc(id)+'"><title>'+esc(nameOf(id))+'</title>'
        +'<circle cx="'+p[0].toFixed(1)+'" cy="'+p[1].toFixed(1)+'" r="'+(h===1?9:6)+'"/>';
      if(h===1&&byHop[1].indexOf(id)%Math.max(1,Math.ceil(byHop[1].length/14))===0){
        var nm=nameOf(id);if(nm.length>10)nm=nm.slice(0,9)+"…";
        s+='<text x="'+p[0].toFixed(1)+'" y="'+(p[1]+22).toFixed(1)+'" text-anchor="middle">'+esc(nm)+"</text>";}
      s+="</g>";});
    s+='<rect x="'+(cx-26)+'" y="'+(cy-26)+'" width="52" height="52" fill="var(--hl,#f7e3c8)" stroke="var(--poly,#a84a18)" stroke-width="2.4"/>'
      +'<text x="'+cx+'" y="'+(cy+46)+'" text-anchor="middle" font-weight="700" font-size="13">'
      +esc(nameOf(center))+"</text>";
    ego.innerHTML=s;
    depthLab.textContent=depth+" 跳 · "+seen.size+" 人 hops · scholars";
    ego.querySelectorAll("[data-fxid]").forEach(function(g){
      g.addEventListener("click",function(){
        if(window.SG)window.SG.goto(g.dataset.fxid);
        setTimeout(drawEgo,80);});
    });
  }
  depthEl.addEventListener("input",drawEgo);
  var cardEl=document.getElementById("card");
  if(cardEl)new MutationObserver(function(){
    clearTimeout(drawEgo._t);drawEgo._t=setTimeout(drawEgo,120);
  }).observe(cardEl,{childList:true});
  waitFor(function(){return window.SG;},drawEgo);
}
/* showcase: hovering the ego graph fades the rest of the page */
var graphSvg=document.getElementById("graph");
if(graphSvg){
  graphSvg.addEventListener("mouseover",function(e){
    if(e.target.closest&&e.target.closest(".node"))
      document.body.classList.add("fx-showcase");});
  graphSvg.addEventListener("mouseleave",function(){
    document.body.classList.remove("fx-showcase");});
}

/* ---------- 8/9/10. hero trace + story / fingerprint+badge / atmosphere ---------- */
var descMemo=new Map();
function descCount(id,seen){
  if(descMemo.has(id))return descMemo.get(id);
  seen=seen||new Set();if(seen.has(id))return 0;seen.add(id);
  var n=0;(stuOf.get(id)||[]).forEach(function(k){n+=1+descCount(k,seen);});
  descMemo.set(id,n);return n;
}
if(document.getElementById("stats")&&document.getElementById("graph")){
  /* 8a hero trace under stats */
  var statsEl=document.getElementById("stats");
  var trace=document.createElementNS("http://www.w3.org/2000/svg","svg");
  trace.setAttribute("class","fx-hero-trace");trace.setAttribute("viewBox","0 0 760 34");
  trace.setAttribute("aria-hidden","true");
  trace.innerHTML='<path d="M20 17 H180 l14-10 h120 l14 20 h104 l14-20 h120 l14 10 H740"/>'
    +[95,285,475,665].map(function(x){
      return '<circle cx="'+x+'" cy="17" r="5"/>';}).join("");
  statsEl.parentNode.insertBefore(trace,statsEl.nextSibling);
  requestAnimationFrame(function(){trace.classList.add("go");});

  /* 8b scroll narrative before footer */
  var M=G.meta||{};
  var roots=0;stuOf.forEach(function(_,id){if(!(advOf.get(id)||[]).length)roots++;});
  var story=document.createElement("section");story.className="fx-story";
  var avg=(window.FUN&&window.FUN.stats&&window.FUN.stats.avg_path)||"—";
  story.innerHTML='<div class="fx-step"><div class="fx-big">'+roots.toLocaleString()
    +' 支源头</div><p>库内无导师记录的谱系源头。每一支都从一位祖师开始，沿带证据的师承边向下生长。'
    +' Lineage roots with no advisor on record.</p></div>'
    +'<div class="fx-step"><div class="fx-big">'+(M.advisor_edges||0).toLocaleString()
    +' 条师承边</div><p>每条边都挂公开证据并逐页核对，合著不作师承证据，争议先隐藏。'
    +' Every advisor edge carries a public evidence link.</p></div>'
    +'<div class="fx-step"><div class="fx-big">'+(M.persons||G.persons.length).toLocaleString()
    +' 位学者</div><p>覆盖 PLL、模拟、RF、ADC、电源、SerDes、数字、EDA、器件十二线，'
    +'搜索任一名字即可围绕他展开谱系。 Twelve field lines, searchable by name.</p></div>'
    +'<div class="fx-step"><div class="fx-big" id="fxAvg">'+avg+' 步</div><p>任意两人平均最短路径（师承+合作图实测）。'
    +'IC 圈比想象中小——去查查你和导师的导师隔几步。 Measured average shortest path.</p></div>';
  waitFor(function(){return window.FUN&&window.FUN.stats&&window.FUN.stats.avg_path;},
    function(){var el=document.getElementById("fxAvg");
      if(el)el.textContent=window.FUN.stats.avg_path+" 步";});
  var footer=document.querySelector("footer");
  footer.parentNode.insertBefore(story,footer);
  if(reduced||!("IntersectionObserver" in window)){
    story.querySelectorAll(".fx-step").forEach(function(el){el.classList.add("in");});
  }else{
    var io=new IntersectionObserver(function(es){es.forEach(function(e){
      if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target);}});},
      {threshold:0.35});
    story.querySelectorAll(".fx-step").forEach(function(el){io.observe(el);});
  }
}
/* 9 fingerprint + descendant badge in person card; badge on tree center */
var F12=["pll","analog","rf","rfic","rfid","trx","adc","power","serdes","digital","eda","device"];
var FC12=["#245a8f","#a84a18","#2e6b4f","#7a4a8f","#b03a5b","#1f7a7a",
          "#8f6a1f","#4a5db0","#6b8f2e","#90502e","#2e7ab0","#5b4a8f"];
function addFingerprint(){
  var card=document.getElementById("card");
  var center=window.SG&&window.SG.center&&window.SG.center();
  if(!card||!center||card.querySelector(".fx-finger"))return;
  var p=byId.get(center);if(!p)return;
  var tiers=(p.weighted&&p.weighted.tiers)||{};
  var tmax=Math.max.apply(null,Object.values(tiers).concat([1]));
  var box=document.createElement("div");box.className="fx-finger";
  box.innerHTML='<span class="fx-badge">后代 +'+descCount(center).toLocaleString()
    +' descendants</span>'
    +'<h3>领域指纹 Field fingerprint</h3>'
    +F12.map(function(f,i){
      var on=(p.fields||[]).indexOf(f)>=0;
      return '<div class="fx-frow"><span class="fx-flab">'+f.toUpperCase()+'</span>'
        +'<span class="fx-fbar"><span class="fx-ffill" style="width:'+(on?100:6)
        +'%;background:'+(on?FC12[i]:"#c7d0da")+'"></span></span></div>';}).join("")
    +'<h3 style="margin-top:10px">加权分层级 Weighted tiers</h3>'
    +["T1","T2","T3","T4","T5","T6"].map(function(t){
      var v=tiers[t]||0;
      return '<div class="fx-frow"><span class="fx-flab">'+t+'</span>'
        +'<span class="fx-fbar"><span class="fx-ffill" style="width:'
        +Math.round(100*v/tmax)+'%;background:var(--poly,#a84a18)"></span></span>'
        +'<span>'+v+'</span></div>';}).join("");
  card.appendChild(box);
}
var cardEl2=document.getElementById("card");
if(cardEl2){
  new MutationObserver(function(){
    clearTimeout(addFingerprint._t);
    addFingerprint._t=setTimeout(addFingerprint,60);
  }).observe(cardEl2,{childList:true});
  waitFor(function(){return window.SG;},addFingerprint);
}
/* 10 atmosphere: litho wave + strong-edge pulse + probe tooltip */
if(graphSvg){
  var probe=document.createElement("div");probe.className="fx-probe";
  document.body.appendChild(probe);
  function pulseEdges(){
    graphSvg.querySelectorAll(".edge").forEach(function(l){
      if(l.getAttribute("stroke")==="#5f7f5a")l.classList.add("fx-pulse-edge");});
  }
  new MutationObserver(function(){pulseEdges();})
    .observe(graphSvg,{childList:true});
  pulseEdges();
  graphSvg.addEventListener("mouseover",function(e){
    var g=e.target.closest&&e.target.closest(".node");
    if(!g)return;
    var p=byId.get(g.dataset.id);if(!p)return;
    var c=g.querySelector("circle");
    if(c&&!reduced){
      var wave=document.createElementNS("http://www.w3.org/2000/svg","circle");
      wave.setAttribute("class","fx-wave");
      wave.setAttribute("cx",c.getAttribute("cx"));
      wave.setAttribute("cy",c.getAttribute("cy"));
      wave.setAttribute("r","8");
      graphSvg.appendChild(wave);
      setTimeout(function(){wave.remove();},950);
    }
    var tiers=(p.weighted&&p.weighted.tiers)||{};
    var vals=["T1","T2","T3","T4","T5","T6"].map(function(t){return tiers[t]||0;});
    var vmax=Math.max.apply(null,vals.concat([1]));
    var pts2=vals.map(function(v,i){
      return (i*18)+","+(26-22*v/vmax).toFixed(1);}).join(" ");
    probe.innerHTML="<b>"+esc(p.name_zh||p.name)+"</b>"
      +'<div class="fx-pmeta">PROBE · '+(p.fields||[]).join("/").toUpperCase()
      +" · score "+((p.weighted&&p.weighted.score)||0)
      +" · 后代 +"+descCount(p.id)+"</div>"
      +'<svg width="96" height="30"><polyline points="'+pts2
      +'" fill="none" stroke="var(--poly,#a84a18)" stroke-width="2"/></svg>';
    probe.style.display="block";
  });
  graphSvg.addEventListener("mousemove",function(e){
    probe.style.left=Math.min(innerWidth-270,e.clientX+14)+"px";
    probe.style.top=Math.min(innerHeight-130,e.clientY+14)+"px";
  });
  graphSvg.addEventListener("mouseleave",function(){probe.style.display="none";});
}
}
})();
