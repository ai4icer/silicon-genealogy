/* 芯谱共享动效工具：渐进加载、数字滚动、入场观察。纯原生。 */
window.Motion=(function(){
  const reduced=matchMedia("(prefers-reduced-motion: reduce)").matches;
  function countUp(el,target,fmt){
    fmt=fmt||(n=>Math.round(n).toLocaleString());
    if(reduced||!isFinite(target)){el.textContent=fmt(target);return}
    const t0=performance.now(),D=1100;
    (function step(t){
      const k=Math.min(1,(t-t0)/D), e=1-Math.pow(1-k,3);
      el.textContent=fmt(target*e);
      if(k<1)requestAnimationFrame(step);
    })(t0);
  }
  function countStats(root){
    root.querySelectorAll("b[data-count]").forEach(b=>{
      const v=parseFloat(b.dataset.count);
      if(isFinite(v))countUp(b,v,n=>(b.dataset.dec?n.toFixed(+b.dataset.dec)
        :Math.round(n).toLocaleString())+(b.dataset.suffix||""));
    });
  }
  /* 先出界面骨架，数据脚本异步灌入后回调 init；失败给出可读提示而非白屏 */
  function load(srcs,init){
    let i=0;
    const boot=document.getElementById("boot");
    (function next(){
      if(i>=srcs.length){
        if(boot){boot.classList.add("done");setTimeout(()=>boot.remove(),450)}
        try{init()}catch(err){
          if(boot){boot.classList.remove("done");
            boot.querySelector(".boot-t").textContent="数据渲染出错，请刷新重试。/ Render error, please reload."}
          throw err;
        }
        observe();
        return;
      }
      const s=document.createElement("script");
      s.src=srcs[i++];
      s.onload=next;
      s.onerror=()=>{if(boot)boot.querySelector(".boot-t").textContent=
        "数据加载失败，请检查网络后刷新。/ Failed to load data, please reload."};
      document.body.appendChild(s);
    })();
  }
  function observe(){
    const els=document.querySelectorAll(".reveal-io:not(.in)");
    if(reduced||!("IntersectionObserver" in window)){els.forEach(e=>e.classList.add("in"));return}
    const io=new IntersectionObserver(es=>es.forEach(e=>{
      if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}
    }),{threshold:.08});
    els.forEach(e=>io.observe(e));
  }
  return{reduced,countUp,countStats,load,observe};
})();
