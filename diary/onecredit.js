/* Budget Book: one credit amount per day (no morning / evening), Credit page shows Daily and Monthly only */
(function(){const tidy=()=>{const v=document.getElementById('view');if(!v)return;
  for(const t of v.querySelectorAll('table')){if(t.dataset.bbt==='1')continue;const hs=[...(t.tHead?t.tHead.rows[0].cells:[])];const hide=new Set();hs.forEach((h,i)=>{if(h.classList.contains('te')||h.classList.contains('tm')||/^Business$/.test(h.textContent.trim()))hide.add(i)});
    if(hide.size){for(const tr of t.rows){let col=0;for(const c of[...tr.cells]){const span=c.colSpan||1;let n=0;for(let k=col;k<col+span;k++)if(hide.has(k))n++;if(n===span)c.style.display='none';else if(n)c.colSpan=span-n;col+=span}}}
    for(const tr of t.tBodies[0]?t.tBodies[0].rows:[]){const c=tr.cells[0];if(c&&/^(Evening|Credit|Business)$/.test(c.textContent.trim()))tr.style.display='none'}t.dataset.bbt='1'}
  for(const s of v.querySelectorAll('.legend span'))if(/^(Evening|Credit|Business)\b/.test(s.textContent.trim()))s.style.display='none';
  for(const sp of v.querySelectorAll('span'))if(/^(Business( amount)?|Nett credit)$/.test(sp.textContent.trim())&&sp.parentElement&&sp.parentElement!==v)sp.parentElement.style.display='none';
  const eb=document.getElementById('eb');if(eb){const l=eb.closest('label');if(l)l.style.display='none'}
  for(const b of v.querySelectorAll('[data-iv]')){if(b.dataset.iv==='mavg'||b.dataset.iv==='weekly')b.style.display='none';if(b.dataset.iv==='mtotal'&&b.textContent!=='Monthly')b.textContent='Monthly'}
  const fe=document.getElementById('fe');if(fe){const l=fe.closest('label');if(l)l.style.display='none'}};
  let q=0;const run=()=>{if(q)return;q=requestAnimationFrame(()=>{q=0;tidy()})};
  const start=()=>{const v=document.getElementById('view');if(!v)return setTimeout(start,50);new MutationObserver(run).observe(v,{childList:true,subtree:true});run()};start()})();
