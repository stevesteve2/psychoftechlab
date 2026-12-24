# Homepage body + scripts for the Psychology of Technology Lab site.
# Imported by build_site.py.

INDEX_BODY = """
<header class="hero wrap" id="top">
  <div class="hero-grid hero-v2">
    <div>
      <div class="eyebrow pop p1">Carnegie Mellon University · Human-Computer Interaction Institute</div>
      <h1 class="lab-title pop p2">The Psychology of Technology&nbsp;Lab</h1>
      <p class="lede pop p3">We study how emerging technologies, such as <strong>social media</strong> and
        <strong>AI</strong>, impact us, building on theory and methods from psychology.</p>
      <p class="director pop p4">Principal Investigator: <strong>Steve Rathje</strong>, Assistant Professor,
        Human-Computer Interaction Institute, School of Computer Science, Carnegie Mellon University</p>
      <div class="cta-row pop p5">
        <a class="btn primary" href="#inside">Learn about us</a>
        <a class="btn ghost" href="publications.html">Read our work</a>
      </div>
    </div>
    <div class="brain-wrap pop p3" aria-hidden="true">
      <canvas id="brain" width="560" height="460"></canvas>
    </div>
  </div>
</header>



<section id="inside" class="inside-home">
  <div class="wrap inside-grid">
    <div class="section-head">
      <h2>About</h2>
      <div class="lab-goals goals-live">
        <p>The goals of the Psychology of Technology Lab are to:</p>
        <ol type="a">
          <li tabindex="0"><span><b>conduct rigorous research</b> to help understand how emerging technologies impact
              important psychological variables, such as polarization and well-being</span></li>
          <li tabindex="0"><span><b>train</b> the next generation of scientists</span></li>
          <li tabindex="0"><span><b>communicate</b> our scientific results to impact the real world</span></li>
        </ol>
      </div>
      <p class="about-links"><a href="https://www.cmu.edu/news/stories/archives/2026/december/the-surprising-ways-social-media-and-ai-impact-users-on-and-offline" target="_blank" rel="noopener">Read a profile of our work</a><span>·</span><a href="inside.html">See more of the lab</a></p>
    </div>
    <div class="slideshow" aria-roledescription="carousel" aria-label="Photos from inside the lab">
      <figure class="slide on"><img src="images/lab-conversation.jpg" alt="Steve Rathje talking with a student at a laptop in the lab"><figcaption>Weekly lab meeting</figcaption></figure>
      <figure class="slide"><img loading="lazy" src="images/lab-meeting.jpg" alt="A lab meeting"><figcaption>Weekly lab meeting</figcaption></figure>
      <figure class="slide"><img src="images/lab-1on1.jpg" alt="Steve Rathje talking with a PhD student across a desk" loading="lazy"><figcaption>Weekly 1:1 meeting with PhD student</figcaption></figure>
      <figure class="slide"><img src="images/lab-theater.jpg" alt="Lab members holding up programs at a musical" loading="lazy" style="object-position:50% 40%"><figcaption>Lab theater trip</figcaption></figure>
      <figure class="slide"><img src="images/lab-whiteboard.jpg" alt="Steve Rathje writing on a whiteboard" loading="lazy"><figcaption>Weekly 1:1 meeting with PhD student</figcaption></figure>
      <figure class="slide"><img src="images/lab-room.jpg" alt="Lab members around a table during a presentation" loading="lazy"><figcaption>Weekly lab meeting</figcaption></figure>
      <button class="ss-nav ss-prev" type="button" aria-label="Previous photo">‹</button>
      <button class="ss-nav ss-next" type="button" aria-label="Next photo">›</button>
      <div class="ss-dots"></div>
    </div>
  </div>
</section>

<section id="methods">
  <div class="wrap">
    <div class="section-head">
      <h2>Our work uses a variety of methods, including:</h2>
    </div>
    <div class="methods">
      <div class="method">
        <div class="micon-frame"><canvas id="mData" width="220" height="150"></canvas></div>
        <h3>Big Data Analysis</h3>
        <div class="links"><span class="links-label">Example publications</span>
          <a href="https://doi.org/10.1073/pnas.2024292118" target="_blank" rel="noopener">Out-group animosity drives engagement on social media</a>
          <span class="venue">PNAS</span>
          <a href="https://doi.org/10.1073/pnas.2308950121" target="_blank" rel="noopener">GPT is an effective tool for multilingual psychological text analysis</a>
          <span class="venue">PNAS</span>
          <a href="https://arxiv.org/abs/2611.35492" target="_blank" rel="noopener">AI writing on social media is associated with greater engagement and productivity</a>
          <span class="venue">Preprint</span>
        </div>
      </div>
      <div class="method">
        <div class="micon-frame"><canvas id="mRct" width="220" height="150"></canvas></div>
        <h3>Lab &amp; Field Experiments</h3>
        <div class="links"><span class="links-label">Example publications</span>
          <a href="https://osf.io/preprints/psyarxiv/vmyek_v1" target="_blank" rel="noopener">The impact of sycophantic AI on attitudes and decisions</a>
          <span class="venue">Invited revision, Nature Human Behaviour</span>
          <a href="https://doi.org/10.31234/osf.io/acbwg" target="_blank" rel="noopener">Unfollowing partisan accounts reduces out-party animosity and increases social media satisfaction</a>
          <span class="venue">Invited revision, Nature Communications</span>
          <a href="https://doi.org/10.1038/s41562-023-01540-w" target="_blank" rel="noopener">Accuracy and social motivations shape belief in (mis)information</a>
          <span class="venue">Nature Human Behaviour</span>
        </div>
      </div>
      <div class="method">
        <div class="micon-frame"><canvas id="mGlobe" width="220" height="150"></canvas></div>
        <h3>Global Studies</h3>
        <div class="links"><span class="links-label">Example publications</span>
          <a href="https://osf.io/preprints/psyarxiv/ujtxa_v1" target="_blank" rel="noopener">Testing the causal impact of social media reduction around the globe</a>
          <span class="venue">In Principle Acceptance of Registered Report, Nature</span>
          <a href="https://doi.org/10.1016/j.chb.2026.109270" target="_blank" rel="noopener">Perceived (mis)alignment in generative artificial intelligence varies across countries</a>
          <span class="venue">Computers in Human Behavior</span>
        </div>
      </div>
    </div>
  </div>
</section>



<section id="key-pubs">
  <div class="wrap">
    <div class="section-head">
      <h2>Read some of our work:</h2>
    </div>
    <div class="kp-grid">
__KP_GRID__
    </div>
  </div>
</section>

<section id="more" class="more-home">
  <div class="wrap">
    <div class="more-links">
      <a href="publications.html"><span>Check out more of our publications</span><i aria-hidden="true">→</i></a>
      <a href="grants.html"><span>See our current grants and projects</span><i aria-hidden="true">→</i></a>
      <a href="people.html"><span>Meet the people in the lab</span><i aria-hidden="true">→</i></a>
      <a href="inside.html"><span>See inside the lab</span><i aria-hidden="true">→</i></a>
      <a href="media.html"><span>See our media coverage</span><i aria-hidden="true">→</i></a>
      <a href="join.html"><span>Work with us</span><i aria-hidden="true">→</i></a>
    </div>
  </div>
</section>
"""

INDEX_SCRIPT = """
<script>
// ===== lab goals: one is in focus at a time; hover, tap or tab to pick one =====
(function(){
  const box=document.querySelector('.goals-live'); if(!box) return;
  const items=[...box.querySelectorAll('li')], DUR=4200; let i=0, timer=null;
  const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(reduce) return;                      // stays a plain list
  box.classList.add('on');
  const go=n=>{i=(n+items.length)%items.length; items.forEach((el,k)=>{el.classList.remove('active'); if(k===i){void el.offsetWidth; el.classList.add('active');}});};
  const stop=()=>{clearInterval(timer);timer=null;box.classList.add('paused');};
  const start=()=>{box.classList.remove('paused'); if(!timer) timer=setInterval(()=>go(i+1),DUR);};
  items.forEach((el,k)=>{el.addEventListener('mouseenter',()=>{stop();go(k);box.classList.add('paused');});
    el.addEventListener('focus',()=>{stop();go(k);box.classList.add('paused');});
    el.addEventListener('click',()=>{stop();go(k);box.classList.add('paused');});});
  box.addEventListener('mouseleave',()=>{go(i);start();}); box.addEventListener('focusout',start);
  document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
  go(0); start();
})();

// ===== photo slideshow: rotates on its own, pauses on hover/focus =====
(function(){
  const ss=document.querySelector('.slideshow'); if(!ss) return;
  const slides=[...ss.querySelectorAll('.slide')], dots=ss.querySelector('.ss-dots'); let i=0, timer=null;
  slides.forEach((_,k)=>{const b=document.createElement('button'); b.type='button'; b.setAttribute('aria-label','Photo '+(k+1));
    b.addEventListener('click',()=>{go(k);restart();}); dots.appendChild(b);});
  const go=n=>{i=(n+slides.length)%slides.length;
    slides.forEach((s,k)=>s.classList.toggle('on',k===i)); [...dots.children].forEach((d,k)=>d.classList.toggle('on',k===i));};
  const stop=()=>{clearInterval(timer);timer=null;};
  const start=()=>{if(!timer && !matchMedia('(prefers-reduced-motion: reduce)').matches) timer=setInterval(()=>go(i+1),4500);};
  const restart=()=>{stop();start();};
  ss.querySelector('.ss-prev').addEventListener('click',()=>{go(i-1);restart();});
  ss.querySelector('.ss-next').addEventListener('click',()=>{go(i+1);restart();});
  ss.addEventListener('mouseenter',stop); ss.addEventListener('mouseleave',start);
  ss.addEventListener('focusin',stop); ss.addEventListener('focusout',start);
  document.addEventListener('visibilitychange',()=>document.hidden?stop():start());
  go(0); start();
})();

// ===== stat counters =====
const fmt=n=>n>=1e6?(n/1e6)+'M':n.toLocaleString();
const animate=el=>{const target=+el.dataset.count,suffix=el.dataset.suffix||'';
  const t0=performance.now(),dur=1400;
  const step=t=>{const p=Math.min(1,(t-t0)/dur),eased=1-Math.pow(1-p,3);
    el.textContent=fmt(Math.round(target*eased))+(p===1?suffix:'');
    if(p<1)requestAnimationFrame(step);};
  requestAnimationFrame(step);};
const io=new IntersectionObserver(es=>es.forEach(e=>{
  if(e.isIntersecting){animate(e.target);io.unobserve(e.target);}}),{threshold:.6});
document.querySelectorAll('[data-count]').forEach(el=>io.observe(el));

const reduceMotion=matchMedia('(prefers-reduced-motion: reduce)').matches;
const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const hiDPI=(cv,LW,LH)=>{const d=window.devicePixelRatio||1;cv.width=LW*d;cv.height=LH*d;
  const x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return x;};

// ===== brain: neurons + wires that spark near the cursor =====
(function(){
  const cv=document.getElementById('brain'); if(!cv) return;
  const W=560,H=460,ctx=hiDPI(cv,W,H);
  // brain silhouette = union of blobs (side profile, facing left)
  const blobs=[
    [0.50,0.42,0.34,0.27],  // main hemisphere
    [0.28,0.46,0.17,0.20],  // frontal lobe
    [0.66,0.34,0.20,0.18],  // parietal
    [0.76,0.60,0.13,0.11],  // cerebellum
    [0.42,0.62,0.22,0.12],  // temporal
  ];
  const inBrain=(x,y)=>blobs.some(([cx,cy,rx,ry])=>{
    const dx=(x-cx)/rx, dy=(y-cy)/ry; return dx*dx+dy*dy<=1;});
  // sample neurons
  const N=80, nodes=[];
  let guard=0;
  while(nodes.length<N && guard++<20000){
    const x=Math.random(), y=Math.random();
    if(inBrain(x,y)) nodes.push({x:x*W, y:y*H, r:2+Math.random()*2, ph:Math.random()*6.28});
  }
  // brain stem tail
  nodes.push({x:0.80*W,y:0.74*H,r:2.5,ph:0},{x:0.84*W,y:0.82*H,r:2.5,ph:1});
  // edges: k nearest
  const edges=[];
  nodes.forEach((a,i)=>{
    const near=nodes.map((b,j)=>({j,d:Math.hypot(a.x-b.x,a.y-b.y)}))
      .filter(o=>o.j!==i).sort((p,q)=>p.d-q.d).slice(0,3);
    near.forEach(o=>{ if(i<o.j) edges.push([i,o.j]); });
  });
  let mouse={x:-999,y:-999}, dragging=null;
  const pos=e=>{const r=cv.getBoundingClientRect();
    return {x:(e.clientX-r.left)*(W/r.width), y:(e.clientY-r.top)*(H/r.height)};};
  cv.addEventListener('pointerdown',e=>{
    const p=pos(e);
    let best=null,bd=20;
    nodes.forEach(n=>{const d=Math.hypot(p.x-n.x,p.y-n.y); if(d<bd){bd=d;best=n;}});
    if(best){dragging=best; cv.setPointerCapture(e.pointerId); cv.style.cursor='grabbing';}
  });
  cv.addEventListener('pointermove',e=>{
    mouse=pos(e);
    if(dragging){
      dragging.x=Math.max(6,Math.min(W-6,mouse.x));
      dragging.y=Math.max(6,Math.min(H-6,mouse.y));
    } else {
      let near=false;
      nodes.forEach(n=>{if(Math.hypot(mouse.x-n.x,mouse.y-n.y)<20)near=true;});
      cv.style.cursor=near?'grab':'crosshair';
    }
  });
  const release=e=>{dragging=null; cv.style.cursor='crosshair';};
  cv.addEventListener('pointerup',release);
  cv.addEventListener('pointercancel',release);
  cv.addEventListener('pointerleave',e=>{if(!dragging)mouse={x:-999,y:-999};});
  const distToSeg=(p,a,b)=>{
    const l2=(a.x-b.x)**2+(a.y-b.y)**2; if(!l2) return Math.hypot(p.x-a.x,p.y-a.y);
    let t=((p.x-a.x)*(b.x-a.x)+(p.y-a.y)*(b.y-a.y))/l2; t=Math.max(0,Math.min(1,t));
    return Math.hypot(p.x-(a.x+t*(b.x-a.x)), p.y-(a.y+t*(b.y-a.y)));};
  // idle traveling pulses
  const pulses=[];
  const spawnPulse=()=>{ if(pulses.length<5) pulses.push({e:Math.floor(Math.random()*edges.length),t:0}); };
  setInterval(spawnPulse, 700);
  function jaggedLine(a,b,mag){
    ctx.beginPath(); ctx.moveTo(a.x,a.y);
    const segs=6;
    for(let s=1;s<segs;s++){
      const t=s/segs, nx=b.y-a.y, ny=a.x-b.x, len=Math.hypot(nx,ny)||1;
      const off=(Math.random()-0.5)*mag;
      ctx.lineTo(a.x+(b.x-a.x)*t+nx/len*off, a.y+(b.y-a.y)*t+ny/len*off);
    }
    ctx.lineTo(b.x,b.y); ctx.stroke();
  }
  function draw(t){
    ctx.clearRect(0,0,W,H);
    const accent=css('--accent')||'#E0402F', mutedC=css('--muted')||'#888', hair=css('--hairline')||'#ddd';
    // soft silhouette
    ctx.save(); ctx.globalAlpha=0.35;
    blobs.forEach(([cx,cy,rx,ry])=>{ ctx.beginPath();
      ctx.ellipse(cx*W,cy*H,rx*W,ry*H,0,0,6.29); ctx.fillStyle=hair; ctx.fill(); });
    ctx.restore();
    // wires
    edges.forEach(([i,j],k)=>{
      const a=nodes[i],b=nodes[j];
      const d=distToSeg(mouse,a,b);
      if(d<42){ // ⚡ electrified
        ctx.lineWidth=1.8; ctx.strokeStyle=accent;
        ctx.shadowColor=accent; ctx.shadowBlur=10;
        jaggedLine(a,b,7); ctx.shadowBlur=0;
      } else {
        ctx.lineWidth=1; ctx.strokeStyle=mutedC; ctx.globalAlpha=0.4;
        ctx.beginPath(); ctx.moveTo(a.x,a.y); ctx.lineTo(b.x,b.y); ctx.stroke();
        ctx.globalAlpha=1;
      }
    });
    // idle pulses
    for(let k=pulses.length-1;k>=0;k--){
      const p=pulses[k]; p.t+=0.02;
      if(p.t>=1){pulses.splice(k,1);continue;}
      const [i,j]=edges[p.e], a=nodes[i], b=nodes[j];
      ctx.beginPath();
      ctx.arc(a.x+(b.x-a.x)*p.t, a.y+(b.y-a.y)*p.t, 2.2, 0, 6.29);
      ctx.fillStyle=accent; ctx.globalAlpha=0.8; ctx.fill(); ctx.globalAlpha=1;
    }
    // neurons
    nodes.forEach(n=>{
      const d=Math.hypot(mouse.x-n.x, mouse.y-n.y);
      const hot=d<46;
      const r=n.r+(hot?2.5:Math.sin(t/700+n.ph)*0.6);
      ctx.beginPath(); ctx.arc(n.x,n.y,Math.max(1,r),0,6.29);
      ctx.fillStyle=hot?accent:mutedC;
      if(hot){ctx.shadowColor=accent;ctx.shadowBlur=12;}
      ctx.fill(); ctx.shadowBlur=0;
    });
    if(!reduceMotion) requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();

// ===== unified method tiles: shared palette + fades =====
const tileColors=()=>({acc:css('--accent'),mut:css('--muted'),bg:css('--bg'),hair:css('--hairline')});
function edgeFade(ctx,W,H,bg){
  let g=ctx.createLinearGradient(0,0,0,18); g.addColorStop(0,bg); g.addColorStop(1,bg+'00');
  try{ctx.fillStyle=g;}catch(e){ctx.fillStyle=bg;}
  ctx.save();
  const top=ctx.createLinearGradient(0,0,0,20), bot=ctx.createLinearGradient(0,H-20,0,H);
  const toRgba=(hex,a)=>{const n=parseInt(hex.replace('#',''),16);
    return `rgba(${n>>16&255},${n>>8&255},${n&255},${a})`;};
  top.addColorStop(0,toRgba(bg,1)); top.addColorStop(1,toRgba(bg,0));
  bot.addColorStop(0,toRgba(bg,0)); bot.addColorStop(1,toRgba(bg,1));
  ctx.fillStyle=top; ctx.fillRect(0,0,W,20);
  ctx.fillStyle=bot; ctx.fillRect(0,H-20,W,20);
  ctx.restore();
}

// ---- big data: scrolling feed, click to like a post ----
(function(){
  const cv=document.getElementById('mData'); if(!cv) return;
  cv.style.cursor='pointer'; cv.title='Click a post to like it';
  const W=280,H=190,ctx=hiDPI(cv,W,H),PAD=26,ROW=44;
  const NROWS=Math.ceil(H/ROW)+2;
  const mkRow=()=>({w1:0.4+Math.random()*0.4, w2:0.25+Math.random()*0.45,
    hot:Math.random()<0.25, n:Math.floor(Math.random()*90)+10, liked:false, burst:0});
  const rows=Array.from({length:NROWS},mkRow);
  let off=0;
  cv.addEventListener('pointerdown',e=>{
    const r=cv.getBoundingClientRect();
    const y=(e.clientY-r.top)*(H/r.height);
    const i=Math.round((y+off+10-12)/ROW);
    if(rows[i]){ rows[i].liked=!rows[i].liked; rows[i].burst=1; }
  });
  function draw(){
    const {acc,mut,bg}=tileColors();
    ctx.clearRect(0,0,W,H);
    off+=0.35;
    if(off>=ROW){ off-=ROW; rows.pop(); rows.unshift(mkRow()); }
    rows.forEach((r,i)=>{
      const y=i*ROW-off-10;
      const on=r.hot||r.liked;
      ctx.beginPath(); ctx.arc(PAD+9,y+12,8,0,6.29);
      ctx.fillStyle=on?acc:mut; ctx.globalAlpha=on?1:0.35; ctx.fill(); ctx.globalAlpha=1;
      ctx.fillStyle=on?acc:mut; ctx.globalAlpha=on?0.9:0.4;
      ctx.beginPath(); ctx.roundRect(PAD+26,y+4,(W-2*PAD-30)*r.w1,6,3); ctx.fill();
      ctx.beginPath(); ctx.roundRect(PAD+26,y+14,(W-2*PAD-30)*r.w2,6,3); ctx.fill();
      ctx.globalAlpha=1;
      ctx.font='9px Archivo,sans-serif';
      ctx.fillStyle=on?acc:mut; ctx.globalAlpha=on?1:0.55;
      const count=r.liked?(r.n*137+1).toLocaleString():(r.hot?(r.n*137).toLocaleString():r.n);
      ctx.fillText((r.liked?'\u2764 ':'\u2661 ')+count+(r.liked?'  \u27f3 '+Math.floor(r.n/2):''), PAD+26, y+31);
      ctx.globalAlpha=1;
      if(r.burst>0){ // like burst
        ctx.beginPath(); ctx.arc(PAD+9,y+12,8+(1-r.burst)*16,0,6.29);
        ctx.strokeStyle=acc; ctx.globalAlpha=r.burst*0.7; ctx.lineWidth=2; ctx.stroke();
        ctx.globalAlpha=1; r.burst-=0.03;
      }
    });
    edgeFade(ctx,W,H,bg);
    if(!reduceMotion) requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();

// ---- randomization: click to reverse assignment ----
(function(){
  const cv=document.getElementById('mRct'); if(!cv) return;
  cv.style.cursor='pointer'; cv.title='Click to re-randomize';
  const W=280,H=190,ctx=hiDPI(cv,W,H),cx=W/2;
  const binY=H-34, leftX=W*0.27, rightX=W*0.73;
  const bins={l:[],r:[]};
  const parts=[];
  let flash=0;
  setInterval(()=>{ if(parts.length<3) parts.push({side:Math.random()<0.5?-1:1,t:0}); }, 900);
  cv.addEventListener('pointerdown',()=>{
    parts.forEach(p=>p.side*=-1);
    const tmp=bins.l.length; bins.l.length=bins.r.length; bins.r.length=tmp;
    flash=1;
  });
  function person(x,y,s,color,alpha){
    ctx.strokeStyle=color; ctx.fillStyle=color; ctx.globalAlpha=alpha; ctx.lineWidth=1.5;
    ctx.beginPath(); ctx.arc(x,y,3.2*s,0,6.29); ctx.fill();
    ctx.beginPath(); ctx.arc(x,y+7*s,5*s,Math.PI,0,false); ctx.fill();
    ctx.globalAlpha=1;
  }
  function draw(){
    const {acc,mut,bg}=tileColors();
    ctx.clearRect(0,0,W,H);
    person(cx,26,1.4,mut,0.8);
    ctx.strokeStyle=mut; ctx.globalAlpha=0.55; ctx.lineWidth=1.5;
    [[leftX,-1],[rightX,1]].forEach(([bx])=>{
      ctx.beginPath(); ctx.moveTo(cx,44);
      ctx.quadraticCurveTo(cx,64,bx,64); ctx.lineTo(bx,binY-14); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(bx-4,binY-20); ctx.lineTo(bx,binY-13); ctx.lineTo(bx+4,binY-20); ctx.stroke();
    });
    ctx.globalAlpha=1;
    ctx.beginPath(); ctx.arc(cx,64,8+flash*3,0,6.29);
    ctx.fillStyle=bg; ctx.fill();
    ctx.strokeStyle=acc; ctx.lineWidth=1.5+flash*1.5; ctx.stroke();
    ctx.fillStyle=acc; ctx.font='bold 9px Archivo'; ctx.fillText('R',cx-3,67);
    if(flash>0) flash-=0.05;
    for(let k=parts.length-1;k>=0;k--){
      const p=parts[k]; p.t+=0.012;
      if(p.t>=1){ (p.side<0?bins.l:bins.r).push(1); parts.splice(k,1); continue; }
      const bx=p.side<0?leftX:rightX;
      let x,y;
      if(p.t<0.35){ x=cx; y=26+(p.t/0.35)*38; }
      else if(p.t<0.6){ const u=(p.t-0.35)/0.25; x=cx+(bx-cx)*u; y=64; }
      else { const u=(p.t-0.6)/0.4; x=bx; y=64+(binY-14-64)*u; }
      person(x,y,1,acc,0.9);
    }
    [[bins.l,leftX],[bins.r,rightX]].forEach(([b,bx])=>{
      const show=Math.min(b.length,5);
      for(let i=0;i<show;i++) person(bx+(i-(show-1)/2)*13, binY, 1, acc, 0.85);
    });
    if(bins.l.length+bins.r.length>10){ bins.l.length=Math.min(bins.l.length,5); bins.r.length=Math.min(bins.r.length,5); }
    edgeFade(ctx,W,H,bg);
    if(!reduceMotion) requestAnimationFrame(draw);
  }
  requestAnimationFrame(draw);
})();

// ---- globe: drag to spin, with inertia ----
(function(){
  const cv=document.getElementById('mGlobe'); if(!cv) return;
  cv.style.cursor='grab'; cv.title='Drag to spin the globe';
  cv.style.touchAction='none';
  const W=280,H=190,ctx=hiDPI(cv,W,H),R=62,cx=W/2,cy=H/2;
  let ph=0, vel=0.007, dragging=false, lastX=0;
  cv.addEventListener('pointerdown',e=>{dragging=true; lastX=e.clientX; vel=0;
    cv.setPointerCapture(e.pointerId); cv.style.cursor='grabbing';});
  cv.addEventListener('pointermove',e=>{
    if(!dragging) return;
    const dx=e.clientX-lastX; lastX=e.clientX;
    ph+=dx*0.012; vel=dx*0.012;
  });
  const release=()=>{dragging=false; cv.style.cursor='grab';};
  cv.addEventListener('pointerup',release); cv.addEventListener('pointercancel',release);
  const sites=[[-0.45,0.4],[0.15,1.6],[0.5,2.9],[-0.1,4.1],[0.35,5.2],[-0.6,2.2]];
  const sitePos=(lat,lon)=>{
    const y=cy+lat*R*0.92, r=Math.sqrt(1-(lat*0.92)**2)*R, a=lon+ph;
    return {x:cx+Math.sin(a)*r, z:Math.cos(a), y};};
  function draw(){
    const {acc,mut}=tileColors();
    ctx.clearRect(0,0,W,H);
    if(!dragging){
      // inertia decays toward gentle default spin (keeps direction)
      const target=(vel<0?-1:1)*0.007;
      vel+=(target-vel)*0.02;
      ph+=vel;
    }
    ctx.beginPath(); ctx.arc(cx,cy,R,0,6.29);
    ctx.strokeStyle=mut; ctx.globalAlpha=0.8; ctx.lineWidth=1.5; ctx.stroke(); ctx.globalAlpha=1;
    ctx.lineWidth=1; ctx.strokeStyle=mut;
    [-0.6,-0.3,0,0.3,0.6].forEach(f=>{
      const r=Math.sqrt(1-f*f)*R;
      ctx.beginPath(); ctx.ellipse(cx,cy+f*R,r,r*0.24,0,0,6.29);
      ctx.globalAlpha=0.3; ctx.stroke();});
    for(let k=0;k<4;k++){
      const a=ph+k*Math.PI/4, rx=Math.abs(Math.cos(a))*R;
      ctx.beginPath(); ctx.ellipse(cx,cy,Math.max(rx,0.5),R,0,0,6.29);
      ctx.globalAlpha=0.3; ctx.stroke();}
    ctx.globalAlpha=1;
    const front=sites.map(([la,lo])=>sitePos(la,lo)).filter(p=>p.z>0.15);
    ctx.strokeStyle=acc; ctx.lineWidth=1;
    for(let i=0;i<front.length-1;i++){
      const a=front[i], b=front[i+1], mx=(a.x+b.x)/2, my=Math.min(a.y,b.y)-12;
      ctx.globalAlpha=0.35*Math.min(a.z,b.z);
      ctx.beginPath(); ctx.moveTo(a.x,a.y); ctx.quadraticCurveTo(mx,my,b.x,b.y); ctx.stroke();}
    ctx.globalAlpha=1;
    sites.forEach(([la,lo])=>{
      const p=sitePos(la,lo); if(p.z<=0.05) return;
      ctx.beginPath(); ctx.arc(p.x,p.y,2.2+p.z*1.4,0,6.29);
      ctx.fillStyle=acc; ctx.globalAlpha=0.35+0.65*p.z; ctx.fill(); ctx.globalAlpha=1;});
    if(!reduceMotion) requestAnimationFrame(draw); else { /* static */ }
  }
  requestAnimationFrame(draw);
})();
</script>"""
