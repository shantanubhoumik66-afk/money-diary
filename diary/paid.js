async function licCheck(){if(!SHARE)return LIC={ok:true};let P=null;try{P=JSON.parse(localStorage.getItem('bb.paid')||'null')}catch(e){}
  if(!P||!/^\d{4}-\d{2}-\d{2}$/.test(P.exp||''))return LIC={ok:false,exp:'',why:'new'};const t=licToday();
  return LIC={ok:t<=P.exp,exp:P.exp,why:t<=P.exp?'':'expired',left:Math.round((new Date(P.exp+'T00:00')-new Date(t+'T00:00'))/864e5)}}
const bbYear=d=>{const[y,m,dd]=d.split('-').map(Number);const x=new Date(y+1,m-1,dd);x.setDate(x.getDate()-1);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
const bbPlus=d=>{const[y,m,dd]=d.split('-').map(Number);const x=new Date(y+1,m-1,dd);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
function viewPay(){const L=LIC;const ren=L.why==='renew',exp=L.why==='expired'||ren;
  ['#lockBtn','#clearBtn','#moreBtn','#backBtn','#demoBtn','#yearbar','#installBtn'].forEach(x=>{const e=$(x);if(e)e.hidden=true});const nv=$('nav.tabs');if(nv)nv.hidden=true;const fl=$('label[for=file]');if(fl)fl.hidden=true;
  $('#view').innerHTML=`<section class="card" style="max-width:520px;margin:10px auto;text-align:center">
   <img src="icons/bb-icon-192.png" width="64" height="64" alt="" style="border-radius:16px">
   <h1 style="margin:10px 0 4px;font-size:26px">${exp?'Time to recharge':'Activate Budget Book'}</h1>
   <p style="margin:0 0 6px">${ren?`Your year ends on <b>${dl(L.exp)}</b>. Pay now and the new year is added after that date.`:exp?`Your year ended on <b>${dl(L.exp)}</b>. Your data is safe and comes back as soon as you recharge.`:'Your personal budget book: daily credit, expenses, savings and charts. Your data stays on your phone, locked with your PIN.'}</p>
   <div style="font-size:30px;font-weight:900;margin:6px 0 2px">₹${LIC_PRICE}</div><p class="note" style="margin:0 0 12px">for 1 year</p>
   <p style="margin:0 0 10px"><b>Scan this QR code with any UPI app</b> (GPay, PhonePe, Paytm) and pay ₹${LIC_PRICE}.</p>
   <img src="icons/pay-qr.png?v=1" alt="UPI QR code to pay" style="width:min(270px,80vw);height:auto;border-radius:14px;background:#fff;padding:8px" onerror="this.outerHTML='<p class=&quot;note&quot;>The payment QR code will appear here.</p>'">
   <div id="pyStep" style="margin-top:16px"><button class="btn pri" type="button" id="pyPaid" style="min-height:52px;width:100%;font-size:17px">I have paid ₹${LIC_PRICE}</button></div>
   ${ren?'<button class="btn" type="button" id="pyBack" style="margin-top:10px">← Back to my book</button>':''}</section>`;
  if($('#pyBack'))$('#pyBack').onclick=()=>{licCheck().then(render)};
  $('#pyPaid').onclick=()=>{$('#pyStep').innerHTML=`<p style="margin:0 0 10px">Please tap <b>Yes</b> only after the ₹${LIC_PRICE} payment shows <b>successful</b> in your UPI app.</p><div class="acts" style="justify-content:center"><button class="btn pri" type="button" id="pyYes">Yes, I paid</button><button class="btn" type="button" id="pyNo">Not yet</button></div>`;
    $('#pyNo').onclick=()=>viewPay();
    $('#pyYes').onclick=async()=>{const t=licToday();let P=null;try{P=JSON.parse(localStorage.getItem('bb.paid')||'null')}catch(e){}
      const exp=P&&P.exp&&P.exp>=t?bbPlus(P.exp):bbYear(t);const H=(P&&P.h)||[];H.push({at:t,exp});try{localStorage.setItem('bb.paid',JSON.stringify({exp,h:H}))}catch(e){}
      await licCheck();location.hash='#overview';render();setTimeout(()=>flash('✓ Thank you! Budget Book is active until '+dl(exp)+'.'),200)}}}
