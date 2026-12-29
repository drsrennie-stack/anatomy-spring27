(function(){
  var KEY='bio004-sp27-lab-packet', $=function(s,r){return [].slice.call((r||document).querySelectorAll(s));}, st={};
  try{ st=JSON.parse(localStorage.getItem(KEY))||{}; }catch(e){}
  function save(){ try{ localStorage.setItem(KEY,JSON.stringify(st)); }catch(e){} }
  function count(){ $('details').forEach(function(d){ var c=d.querySelector(':scope > summary > .ct'); if(!c) return;
    var b=$('input[type=checkbox]',d); c.textContent=b.length?b.filter(function(x){return x.checked;}).length+' of '+b.length+' checked':''; }); }
  var F=$('.prac input, .prac textarea');
  F.forEach(function(f){ if(f.id in st){ if(f.type==='checkbox') f.checked=!!st[f.id]; else f.value=st[f.id]; } });
  document.addEventListener('input',function(e){ var f=e.target; if(F.indexOf(f)<0) return;
    var v=f.type==='checkbox'?(f.checked?1:0):f.value; if(v) st[f.id]=v; else delete st[f.id]; save(); if(f.type==='checkbox') count(); });
  count();
  // open the practical that comes next, or the one in the link (#pIII)
  function byHash(){ var e=location.hash.length>1&&document.getElementById(location.hash.slice(1)); if(!e||e.tagName!=='DETAILS') return false; e.open=true; e.scrollIntoView(); return true; }
  if(!byHash()){ var n=new Date(), t=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2);
    var p=$('details.prac').filter(function(d){return d.dataset.date>=t;})[0]; if(p) p.open=true; }
  addEventListener('hashchange',byHash);
  // wide charts scroll sideways; let the keyboard reach them
  function wide(){ $('.tw').forEach(function(w){ if(w.scrollWidth>w.clientWidth+1) w.tabIndex=0; else w.removeAttribute('tabindex'); }); }
  addEventListener('resize',wide); document.addEventListener('toggle',wide,true); wide();
  addEventListener('beforeprint',function(){ $('details').forEach(function(d){d.open=true;}); });
  // two presses to clear, so one slip does not erase the semester
  var c=document.getElementById('clr'), m=document.getElementById('msg'), armed=false;
  c.addEventListener('click',function(){ if(!armed){ armed=true; c.textContent='Yes, clear everything'; m.textContent='This erases every check and answer on this page. Press the button again to clear.'; return; }
    armed=false; c.textContent='Clear my checks and answers'; st={}; save(); F.forEach(function(f){ if(f.type==='checkbox') f.checked=false; else f.value=''; }); count(); m.textContent='Cleared.'; });
  c.addEventListener('blur',function(){ if(armed){ armed=false; c.textContent='Clear my checks and answers'; m.textContent=''; } });
  // iframe height sender for Canvas and Kajabi embeds
  function send(){ var h=document.documentElement.scrollHeight; try{ parent.postMessage({id:'bio004-semester-lab-packet',type:'resize',height:h},'*'); }catch(e){} }
  addEventListener('load',send); addEventListener('resize',send); if('ResizeObserver' in window) new ResizeObserver(send).observe(document.body); send();
})();
