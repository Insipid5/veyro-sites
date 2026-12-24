(function(){
  var d=document,root=d.documentElement;
  // Theme toggle
  var t=d.getElementById('theme');
  if(t)t.addEventListener('click',function(){
    var cur=root.getAttribute('data-theme')||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
    var next=cur==='dark'?'light':'dark';
    root.setAttribute('data-theme',next);
    t.setAttribute('aria-label',next==='dark'?'Switch to light mode':'Switch to dark mode');
    try{localStorage.setItem('theme',next)}catch(e){}
  });
  // Mobile menu
  var m=d.getElementById('menu'),n=d.getElementById('nav');
  if(m&&n)m.addEventListener('click',function(){var o=n.classList.toggle('open');m.setAttribute('aria-expanded',o)});
  // Header border on scroll
  var top=d.querySelector('.top');
  if(top){var f=function(){top.classList.toggle('scrolled',scrollY>8)};addEventListener('scroll',f,{passive:true});f()}
  // Screen-time calculator
  d.querySelectorAll('[data-calc]').forEach(function(c){
    var r=c.querySelector('input[type=range]'),q=function(s){return c.querySelector('[data-o='+s+']')};
    var fmt=function(x){return Math.round(x).toLocaleString('en-US')};
    var run=function(){
      var m=+r.value,h=m*365/60,days=m*3650/1440,wake=m/(16*60)*100;
      q('min').textContent=m;
      q('hours').textContent=fmt(h)+' h';
      q('days').textContent=fmt(days)+' days';
      if(q('pct'))q('pct').textContent=(Math.round(wake*10)/10)+'%';
      if(q('weeks'))q('weeks').textContent=(Math.round(h/40*10)/10)+' weeks';
      if(q('share'))q('share').value=m+' minutes a day of short videos is '+fmt(h)+' hours a year, or '+fmt(days)+' full days over 10 years. Worked out on reelsblocker.app/calculator/';
      r.setAttribute('aria-valuetext',m+' minutes a day');
    };
    r.addEventListener('input',run);
    c.querySelectorAll('[data-m]').forEach(function(b){b.addEventListener('click',function(){r.value=b.getAttribute('data-m');run()})});
    var cp=c.querySelector('[data-copy]');
    if(cp)cp.addEventListener('click',function(){
      var txt=q('share').value,done=function(){cp.textContent='Copied';setTimeout(function(){cp.textContent='Copy result'},1800)};
      if(navigator.clipboard){navigator.clipboard.writeText(txt).then(done,function(){q('share').select()})}
      else{q('share').select()}
    });
    run();
  });
})();

/* iPhone waitlist: progressive enhancement of the plain POST form */
(function(){
  document.querySelectorAll('form[data-waitlist]').forEach(function(f){
    var msg=f.querySelector('.wl-msg'),d2=function(){f.dispatchEvent(new CustomEvent('waitlist-ok',{bubbles:true}))};
    if(/[?&]waitlist=ok\b/.test(location.search)){msg.textContent=f.getAttribute('data-ok')}
    f.addEventListener('submit',function(e){
      if(!window.fetch||!window.FormData)return;
      e.preventDefault();
      var b=f.querySelector('button[type=submit]');b.disabled=true;msg.className='wl-msg';msg.textContent='…';
      fetch(f.action,{method:'POST',body:new FormData(f),headers:{'Accept':'application/json'}})
        .then(function(r){return r.json().then(function(j){return{ok:r.ok,j:j}})})
        .then(function(x){msg.textContent=x.j.message||f.getAttribute(x.ok?'data-ok':'data-err');if(x.ok){f.reset();d2()}else{msg.className='wl-msg err'}})
        .catch(function(){msg.className='wl-msg err';msg.textContent=f.getAttribute('data-err')})
        .then(function(){b.disabled=false});
    });
  });
})();

/* Button counts: which button, on which page. No cookies, no visitor ID (see the privacy policy). */
(function(){
  var send=function(ev){try{navigator.sendBeacon('/api/click',JSON.stringify({event:ev,page:location.pathname}))}catch(e){}};
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;
    if(a.href.indexOf('https://play.google.com/store/apps/details')===0&&a.href.indexOf('app.reelquit.android')>0)send('play');
    else if(/^mailto:.*subject=/i.test(a.href)&&/notify/i.test(a.href))send('notify');
  });
  document.addEventListener('waitlist-ok',function(){send('waitlist')});
})();
