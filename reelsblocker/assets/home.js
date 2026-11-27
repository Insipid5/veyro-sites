(function(){
  var d=document,reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp=function(x){return x<0?0:x>1?1:x};
  var prog=function(el){var r=el.getBoundingClientRect(),h=r.height-innerHeight;return h>0?clamp(-r.top/h):(r.top<innerHeight?1:0)};
  var seg=function(p,a,b){return clamp((p-a)/(b-a))};

  // header counter: time on this page (not on Reels)
  var ctr=d.querySelector('[data-here]'),t0=Date.now();
  if(ctr)setInterval(function(){var s=Math.floor((Date.now()-t0)/1000);ctr.textContent=Math.floor(s/60)+':'+('0'+s%60).slice(-2)},1000);

  // reveal-once sections
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}})},{threshold:.35});
  d.querySelectorAll('[data-reveal]').forEach(function(el){io.observe(el)});

  if(reduce){d.querySelectorAll('.wd,.hl').forEach(function(w){w.classList.add('on')});d.querySelectorAll('.tg').forEach(function(t){t.classList.add('show','on')});return}

  var hero=d.querySelector('[data-hero]'),S={},PIX={p:0};
  d.querySelectorAll('[data-sticky]').forEach(function(el){S[el.getAttribute('data-sticky')]=el});

  // removes: words + phones
  var rem=S.rem,remW,remPh,remI=-1;
  if(rem){remW=rem.getAttribute('data-words').split('|').map(function(x){return x.split('~')});remPh=rem.querySelectorAll('.dev')}
  var setRem=function(i){
    if(i===remI)return;remI=i;
    var w=rem.querySelector('.w'),c=remW[i][1];
    w.textContent=remW[i][0];w.className='w'+(c==='g'?' g':'');w.style.color=c==='g'?'':c;
    remPh.forEach(function(p,j){p.setAttribute('data-s',j===i?'in':j<i?'out':'next')});
  };

  // lit words
  var lit=S.lit,wds=lit?lit.querySelectorAll('.wd'):[];

  // feed sequence
  var feed=S.feed;
  var tgs=feed?feed.querySelectorAll('.tg'):[],ph=feed?feed.querySelector('.ph'):null;

  // quotes arc carousel
  var qs=d.querySelectorAll('.carousel .q'),qi=0;
  var spin=function(){qs.forEach(function(q,j){var k=((j-qi)%qs.length+qs.length)%qs.length;if(k>qs.length/2)k-=qs.length;q.style.transform='rotate('+(k*14)+'deg)';q.style.opacity=Math.abs(k)>2?0:1-Math.abs(k)*.2})};
  if(qs.length){spin();setInterval(function(){qi=(qi+1)%qs.length;spin()},3200)}

  var tick=function(){
    if(hero){var o=clamp(-hero.getBoundingClientRect().top/(innerHeight*.6));hero.style.setProperty('--out',o.toFixed(3))}
    if(S.fan){var p=prog(S.fan);S.fan.style.setProperty('--p',seg(p,0,.55).toFixed(3));
      var a=seg(p,.35,.75);var arc=S.fan.querySelector('.arc');arc.style.setProperty('--a',a.toFixed(3));
      arc.querySelector('path').setAttribute('d','M60 220 Q600 '+(40+seg(p,.5,1)*150).toFixed(0)+' 1140 220')}
    if(S.pix){S.pix.style.setProperty('--p',seg(prog(S.pix),0,.4).toFixed(3));PIX.p=prog(S.pix)}
    if(rem){var rp=prog(rem);setRem(Math.min(remW.length-1,Math.floor(rp*remW.length*0.999)))}
    if(feed){var f=prog(feed);
      feed.style.setProperty('--t',(seg(f,0,.08)-seg(f,.12,.18)).toFixed(3));   // "Your feed, your rules"
      feed.style.setProperty('--z',(seg(f,.12,.25)-seg(f,.9,1)).toFixed(3));   // card fills the screen
      feed.style.setProperty('--u',seg(f,.15,.3).toFixed(3));                   // phone stands up
      var on1=f>.42,on2=f>.58,on3=f>.7;
      tgs[0].classList.toggle('show',f>.34&&f<.92);tgs[0].classList.toggle('on',on1);
      tgs[1].classList.toggle('show',f>.52&&f<.92);tgs[1].classList.toggle('on',on2);
      tgs[2].classList.toggle('show',f>.64&&f<.92);tgs[2].classList.toggle('on',on3);
      ph.classList.toggle('ok',on1);
      feed.style.setProperty('--b',(seg(f,.4,.5)-seg(f,.8,.9)).toFixed(3));
      var tint=f>.36&&f<.9?(on1?'#3a2e2c':'#e9d6d2'):'#000';feed.querySelector('.stick').style.setProperty('--tint',tint)}
    if(S.flip)S.flip.style.setProperty('--p',seg(prog(S.flip),.1,.6).toFixed(3));
    if(lit){var lp=prog(lit),n=Math.round(seg(lp,.05,.8)*wds.length);
      wds.forEach(function(w,i){w.classList.toggle('on',i<n)});
      var hl=lit.querySelector('.hl');lit.style.setProperty('--ul',hl&&hl.classList.contains('on')?seg(lp,.45,.65).toFixed(3):0);
      lit.style.setProperty('--p',lp.toFixed(3))}
  };
  var raf=0;addEventListener('scroll',function(){if(!raf)raf=requestAnimationFrame(function(){raf=0;tick()})},{passive:true});
  addEventListener('resize',tick);tick();

  // pixel canvas: endless tiles pile up, threads tangle, then a stop bar freezes it
  var cv=d.querySelector('[data-pix]');
  if(cv){
    var x=cv.getContext('2d'),W=cv.width,H=cv.height,cols=['#ff4f2e','#ffcf33','#4d7bff','#ff4f8b','#14e0d8','#8f4dff','#222'],T=[],th=[],fr=0;
    for(var i=0;i<5;i++)th.push({a:Math.random()*6,b:Math.random()*6,s:.3+Math.random()*.4});
    var spawn=function(){T.push({x:60+Math.random()*(W-120)|0,y:-30,v:1+Math.random()*1.5,c:cols[Math.random()*cols.length|0],s:22+(Math.random()*14|0),k:Math.random()*3|0})};
    var paper=function(){x.fillStyle='#e9e5da';x.fillRect(0,0,W,H);for(var i=0;i<260;i++){x.fillStyle='rgba(0,0,0,'+(Math.random()*.035)+')';x.fillRect(Math.random()*W|0,Math.random()*H|0,1,1)}};
    var draw=function(){
      var p=PIX.p,stop=p>.55;fr++;
      paper();
      x.font='italic 26px Georgia,serif';x.fillStyle='rgba(30,28,24,.85)';
      x.fillText(stop?'has an end':'the feed',stop?190:40,stop?150:44);
      // threads
      x.strokeStyle='rgba(190,30,30,.6)';x.lineWidth=1.4;
      th.forEach(function(t,i){x.beginPath();for(var k=0;k<=40;k++){var u=k/40,yy=H*(.15+.7*u)+Math.sin(u*6+t.a+fr*(stop?0:.01)*t.s)*40;var xx=W*u+Math.cos(u*4+t.b)*30;k?x.lineTo(xx,yy):x.moveTo(xx,yy)}x.stroke()});
      if(!stop&&fr%9===0&&T.length<70)spawn();
      T.forEach(function(t){
        if(!stop){t.y+=t.v;var floor=H-10-t.s;T.forEach(function(o){if(o!==t&&Math.abs(o.x-t.x)<t.s&&o.y>t.y&&o.y-t.y<t.s)floor=Math.min(floor,o.y-t.s)});if(t.y>floor){t.y=floor;t.v=0}}
        x.fillStyle=t.c;x.fillRect(t.x,t.y,t.s,t.s);
        x.fillStyle='#fff';var c=t.s/2;
        if(t.k===0){x.beginPath();x.moveTo(t.x+c-4,t.y+c-6);x.lineTo(t.x+c+6,t.y+c);x.lineTo(t.x+c-4,t.y+c+6);x.fill()}
        else if(t.k===1){x.fillRect(t.x+5,t.y+5,t.s-10,3);x.fillRect(t.x+5,t.y+t.s-8,t.s-10,3)}
        else{x.fillRect(t.x+c-2,t.y+5,4,t.s-10)}
      });
      if(T.length>=70&&!stop){T.splice(0,10)}
      // redaction bars, then the stop bar
      if(p>.3&&!stop){x.fillStyle='#111';x.fillRect(20,20,90,22);x.fillRect(W-120,H-50,100,24)}
      if(stop){var w=clamp((p-.55)/.15)*W;x.fillStyle='#ff4f2e';x.fillRect(0,H*.55,w,12)}
      requestAnimationFrame(draw);
    };
    draw();
  }
})();
