
const $=s=>document.querySelector(s);
const fmt=(n,d=2)=>new Intl.NumberFormat('vi-VN',{maximumFractionDigits:d}).format(n);
const vnd=n=>fmt(n,0)+' ₫';
function num(s){s=String(s||'').replace(/[₫đ\s]/gi,'');if(!s)return NaN;
 if(s.includes('.')&&s.includes(','))s=s.replace(/\./g,'').replace(',','.');
 else if(s.includes(','))s=s.replace(',','.');
 else if(/^\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,'');
 return /^-?\d*\.?\d+$/.test(s)?parseFloat(s):NaN}
function copy(el,st){el.select();let ok=false;try{ok=document.execCommand('copy')}catch(e){}
 if(ok){st.textContent='Đã sao chép.';return}
 if(navigator.clipboard)navigator.clipboard.writeText(el.value).then(()=>st.textContent='Đã sao chép.',()=>st.textContent='Hãy nhấn Ctrl+C để sao chép.');
 else st.textContent='Hãy nhấn Ctrl+C để sao chép.'}
const store={get(k){try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};


if($('#cin')){
const L={cost:'chi phí quảng cáo (₫)',imp:'lượt hiển thị',clk:'lượt click',lead:'số lead',conv:'số chuyển đổi',rev:'doanh thu (₫)',tot:'tổng chi phí (₫)'};
const M=[
['CTR',['clk','imp'],'imp',v=>v.clk/v.imp*100,x=>fmt(x)+'%','Clicks ÷ Impressions × 100','Tỷ lệ người thấy quảng cáo và bấm vào.'],
['CPC',['cost','clk'],'clk',v=>v.cost/v.clk,vnd,'Chi phí ÷ Clicks','Chi phí trung bình cho mỗi lượt click.'],
['CPM',['cost','imp'],'imp',v=>v.cost/v.imp*1000,vnd,'Chi phí ÷ Impressions × 1.000','Chi phí cho 1.000 lượt hiển thị.'],
['CPL',['cost','lead'],'lead',v=>v.cost/v.lead,vnd,'Chi phí ÷ Leads','Chi phí để có 1 khách hàng tiềm năng.'],
['CPA',['cost','conv'],'conv',v=>v.cost/v.conv,vnd,'Chi phí ÷ Conversions','Chi phí cho mỗi chuyển đổi (đơn hàng, đăng ký…).'],
['ROAS',['rev','cost'],'cost',v=>v.rev/v.cost,x=>fmt(x)+'x','Doanh thu ÷ Chi phí quảng cáo','Mỗi 1 đồng quảng cáo tạo ra bao nhiêu đồng doanh thu.'],
['ROI',['rev','tot'],'tot',v=>(v.rev-v.tot)/v.tot*100,x=>fmt(x)+'%','(Doanh thu − Tổng chi phí) ÷ Tổng chi phí × 100','Lợi nhuận so với tổng chi phí đã bỏ ra.']];
const ONLY=$('#cin').dataset.only,MS=ONLY?M.filter(m=>m[0]===ONLY):M,KEYS=ONLY?MS[0][1]:Object.keys(L);
if(!$('#cin').children.length)$('#cin').innerHTML=KEYS.map(k=>`<div><label for="${k}">${L[k][0].toUpperCase()+L[k].slice(1)}</label><input id="${k}" inputmode="decimal" autocomplete="off"></div>`).join('');
const S={CTR:v=>`${fmt(v.clk)} ÷ ${fmt(v.imp)} × 100`,CPC:v=>`${fmt(v.cost)} ÷ ${fmt(v.clk)}`,CPM:v=>`${fmt(v.cost)} ÷ ${fmt(v.imp)} × 1.000`,CPL:v=>`${fmt(v.cost)} ÷ ${fmt(v.lead)}`,CPA:v=>`${fmt(v.cost)} ÷ ${fmt(v.conv)}`,ROAS:v=>`${fmt(v.rev)} ÷ ${fmt(v.cost)}`,ROI:v=>`(${fmt(v.rev)} − ${fmt(v.tot)}) ÷ ${fmt(v.tot)} × 100`};
function calc(){const v={};for(const k in L){const el=$('#'+k);v[k]=el?num(el.value):NaN}
 if(isNaN(v.tot))v.tot=v.cost;
 let h='';
 if(Object.values(v).some(x=>x<0))h+='<p class="warn" style="grid-column:1/-1">Giá trị không được âm.</p>';
 if(v.clk>v.imp)h+='<p class="warn" style="grid-column:1/-1">Lưu ý: số click lớn hơn số hiển thị, hãy kiểm tra lại dữ liệu.</p>';
 for(const [k,req,den,fn,sh,f,d] of MS){
  const miss=req.filter(r=>isNaN(v[r]));let st='';
  if(miss.length)st='Nhập '+miss.map(m=>L[m]).join(', ')+' để tính.';
  else if(v[den]<=0)st='Cần '+L[den]+' lớn hơn 0.';
  h+=`<article class="res"><h2>${k}</h2>${st?`<p class="mut">${st}</p>`:`<p class="big">${sh(fn(v))}</p>`}<p>${d}</p><p class="f">${f}</p>${st?'':`<p class="f">= ${S[k](v)}</p>`}</article>`}
 $('#cres').innerHTML=h}
$('#cin').addEventListener('input',calc);
$('#cex').onclick=()=>{const e={cost:5000000,imp:200000,clk:3000,lead:150,conv:40,rev:20000000,tot:12000000};for(const k in e)if($('#'+k))$('#'+k).value=fmt(e[k],0);calc()};
$('#cclr').onclick=()=>{for(const k in L)if($('#'+k))$('#'+k).value='';calc()};
calc();

}
if($('#u_url')){
const norm=s=>s.trim().toLowerCase().replace(/\s+/g,'_');
function utm(){const e=$('#uerr'),o=$('#uout');e.textContent='';o.value='';$('#ust').textContent='';
 const raw=$('#u_url').value.trim();if(!raw)return;
 let u;try{u=new URL(raw)}catch(x){e.textContent='URL chưa hợp lệ. Hãy nhập đầy đủ, ví dụ https://example.com/trang.';return}
 if(!/^https?:$/.test(u.protocol)){e.textContent='Chỉ hỗ trợ liên kết http:// hoặc https://.';return}
 const miss=['source','medium','campaign'].filter(k=>!$('#u_'+k).value.trim());
 if(miss.length){e.textContent='Cần nhập: '+miss.map(k=>'utm_'+k).join(', ')+'.';return}
 for(const k of ['source','medium','campaign','term','content']){const x=norm($('#u_'+k).value);x?u.searchParams.set('utm_'+k,x):u.searchParams.delete('utm_'+k)}
 o.value=u.toString()}
['url','source','medium','campaign','term','content'].forEach(k=>$('#u_'+k).addEventListener('input',utm));
$('#upre').innerHTML=[['facebook','cpc'],['facebook','paid_social'],['tiktok','paid_social'],['google','cpc'],['email','newsletter'],['zalo','social']].map(p=>`<button type="button" class="alt" data-s="${p[0]}" data-m="${p[1]}">${p[0]} / ${p[1]}</button>`).join('');
$('#upre').onclick=e=>{const b=e.target.closest('button');if(!b)return;$('#u_source').value=b.dataset.s;$('#u_medium').value=b.dataset.m;utm()};
$('#ucp').onclick=()=>{if(!$('#uout').value){$('#ust').textContent='Chưa có link để sao chép.';return}copy($('#uout'),$('#ust'))};

}
if($('#bform')){
const B=[['name','Tên chiến dịch',0],['ctx','Bối cảnh & vấn đề cần giải quyết',1],['goal','Mục tiêu (cụ thể, đo lường được, có thời hạn)',1],['aud','Đối tượng mục tiêu',1],['ins','Insight khách hàng',1],['msg','Thông điệp chính',1],['ch','Kênh triển khai',1],['bud','Ngân sách',0],['kpi','KPI',1],['time','Thời gian triển khai',0],['risk','Rủi ro & phương án dự phòng',1]];

function brief(save=true){const d={};let o='';
 for(const [k,l] of B){d[k]=$('#b_'+k).value.trim()}
 o='# Campaign Brief: '+(d.name||'(chưa đặt tên)')+'\n';
 for(const [k,l] of B.slice(1))o+='\n## '+l+'\n'+(d[k]||'_(chưa điền)_')+'\n';
 $('#bout').value=o;if(save)store.set('mktlab-brief',d)}
$('#bform').addEventListener('input',()=>brief());
const sv=store.get('mktlab-brief');if(sv)for(const k in sv){const el=$('#b_'+k);if(el)el.value=sv[k]}
brief(false);
$('#bex').onclick=()=>{const e={name:'Sale 12.12 cho shop mỹ phẩm',ctx:'Doanh số tháng 11 giảm 15% so với tháng 10, cần kéo khách cũ quay lại.',goal:'Đạt 300 đơn hàng trong 7 ngày (12–18/12).',aud:'Nữ 20–30 tuổi, TP.HCM và Hà Nội, từng mua hàng trong 6 tháng.',ins:'Khách chờ đợt sale lớn cuối năm mới mua sản phẩm giá cao.',msg:'Giảm đến 50%, quà tặng cho 100 đơn đầu tiên.',ch:'Facebook Ads, TikTok, Zalo OA, email.',bud:'30.000.000 ₫',kpi:'ROAS ≥ 4, CPA ≤ 100.000 ₫, CTR ≥ 1,5%.',time:'05/12–18/12',risk:'Hết hàng sản phẩm hot: chuẩn bị tồn kho và sản phẩm thay thế.'};for(const k in e)$('#b_'+k).value=e[k];brief()};
$('#bclr').onclick=()=>{B.forEach(([k])=>$('#b_'+k).value='');brief();$('#bst').textContent='Đã xóa dữ liệu.'};
$('#bcp').onclick=()=>copy($('#bout'),$('#bst'));

}
