() => {
  const st = document.createElement('style');
  st.textContent = `h1,h2,h3,h4,h5,caption,summary{break-after:avoid!important}
  table,figure,.keep{break-inside:avoid!important} thead{display:table-header-group} tr{break-inside:avoid}`;
  document.head.appendChild(st);
  document.querySelectorAll('h2,h3,h4,h5').forEach(h => {
    const grp=[h]; let n=h.nextElementSibling;
    while (n && n.tagName==='P' && n.textContent.length<140 && n.nextElementSibling) { grp.push(n); n=n.nextElementSibling; }
    if (n && !/^H[1-5]$/.test(n.tagName)) grp.push(n);
    if (grp.length<2) return;
    const tall = grp[grp.length-1].getBoundingClientRect().height;
    if (tall > 900) grp.pop();          // a block longer than a page may split; keep the title with its lead lines only
    if (grp.length<2) return;
    const w=document.createElement('div'); w.className='keep'; h.parentNode.insertBefore(w,h); grp.forEach(g=>w.appendChild(g));
  });
}
