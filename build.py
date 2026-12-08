import re,sys,json,os,shutil
from html import escape as E
SITE=(sys.argv[1] if len(sys.argv)>1 else 'https://dhnp2005.github.io').rstrip('/')+'/'
SRC=sys.argv[2] if len(sys.argv)>2 else 'build-source.html'
OUT='.'; DATE='2026-12-08'
src=open(SRC,encoding='utf-8').read()
css=re.search(r'<style>(.*?)</style>',src,re.S).group(1).strip()
css+="\ntable{border-collapse:collapse;width:100%;margin:12px 0}th,td{border:1px solid var(--br);padding:8px 10px;text-align:left}caption{text-align:left;font-weight:600;padding-bottom:6px}nav.bc{display:block}.bc a{padding:0}.art ul,.art ol{padding-left:22px}\ncode{overflow-wrap:anywhere}\n.bc{font-size:.9rem;color:var(--mut);margin:0 0 12px}.bc a{color:var(--mut)}.art h2{margin-top:24px}.links{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.links a{display:block;padding:6px 12px;border:1px solid var(--br);border-radius:8px;text-decoration:none}\n"
js=re.search(r'<script>(.*?)</script>',src,re.S).group(1)
def part(a,b): i=js.index(a)+len(a); return js[i:js.index(b)]
def rep(s,a,b):
    assert a in s,a; return s.replace(a,b)
head=js[:js.index('/* ---- Máy tính')]
calc=part('/* ---- Máy tính ---- */','/* ---- UTM'); utm=part('/* ---- UTM ---- */','/* ---- Brief'); brief=part('/* ---- Brief ---- */','/* ---- Kiến thức')
calc=rep(calc,"$('#cin').innerHTML=Object.keys(L).map(k=>","const ONLY=$('#cin').dataset.only,MS=ONLY?M.filter(m=>m[0]===ONLY):M,KEYS=ONLY?MS[0][1]:Object.keys(L);\nif(!$('#cin').children.length)$('#cin').innerHTML=KEYS.map(k=>")
calc=rep(calc,"for(const k in L)v[k]=num($('#'+k).value);","for(const k in L){const el=$('#'+k);v[k]=el?num(el.value):NaN}")
calc=rep(calc,"of M){","of MS){")
calc=rep(calc,"for(const k in e)$('#'+k).value=","for(const k in e)if($('#'+k))$('#'+k).value=")
calc=rep(calc,"for(const k in L)$('#'+k).value='';","for(const k in L)if($('#'+k))$('#'+k).value='';")
app=head+"\nif($('#cin')){"+calc+"}\nif($('#u_url')){"+utm+"}\nif($('#bform')){"+brief+"}\n"
import articles
arts=[(a['key'],a['title'],a['desc'],a['body']) for a in articles.ARTS]
BL=re.search(r"const B=\[(.*?)\];",brief,re.S).group(1)
BFORM=''.join('<label for="b_%s">%s</label>'%(k,l)+('<textarea id="b_%s"></textarea>'%k if t=='1' else '<input id="b_%s">'%k) for k,l,t in re.findall(r"\['(\w+)','(.*?)',([01])\]",BL))
brief=re.sub(r"\$\('#bform'\)\.innerHTML=.*?\.join\(''\);",'',brief,count=1,flags=re.S)
app=head+"\nif($('#cin')){"+calc+"}\nif($('#u_url')){"+utm+"}\nif($('#bform')){"+brief+"}\n"
Ls=dict(re.findall(r"(\w+):'([^']*)'",re.search(r"const L=\{(.*?)\};",calc).group(1)))
Ms=[(k,re.findall(r"'(\w+)'",rq),f,d) for k,rq,f,d in re.findall(r"^\['(\w+)',\[(.*?)\],'\w+',.*,'([^']*)','([^']*)'\](?:,|\];)?$",calc,re.M)]
assert len(Ms)==7
def calcsec(only=None):
    s=sec('may-tinh',0); ms=[m for m in Ms if only in (None,m[0])]
    keys=ms[0][1] if only else list(Ls)
    inp=''.join('<div><label for="%s">%s</label><input id="%s" inputmode="decimal" autocomplete="off"></div>'%(k,Ls[k][0].upper()+Ls[k][1:],k) for k in keys)
    res=''.join('<article class="res"><h2>%s</h2><p class="mut">Nhập %s để tính.</p><p>%s</p><p class="f">%s</p></article>'%(k,', '.join(Ls[r] for r in rq),d,f) for k,rq,f,d in ms)
    s=s.replace('<div class="two" id="cin"></div>','<div class="two" id="cin"'+(' data-only="%s"'%only if only else '')+'>'+inp+'</div>')
    return s.replace('aria-live="polite"></div>','aria-live="polite">'+res+'</div>')
def sec(i,h1):
    s=re.search(r'<section id="v-%s"[^>]*>(.*?)</section>'%i,src,re.S).group(1)
    return re.sub(r'<h1[^>]*>.*?</h1>','',s,1).replace('<div id="bform"></div>','<div id="bform">'+BFORM+'</div>')
urls=[]
def w(p,c):
    os.makedirs(os.path.dirname(os.path.join(OUT,p)) or OUT,exist_ok=True); open(os.path.join(OUT,p),'w',encoding='utf-8').write(c)
NAV=[('may','Máy tính','cong-cu/may-tinh-marketing.html'),('utm','UTM Builder','cong-cu/utm-builder.html'),('brief','Campaign Brief','cong-cu/tao-campaign-brief.html'),('kt','Kiến thức','kien-thuc.html')]
def page(path,title,desc,body,crumbs=(),nav='',ld=None,noindex=False):
    p='../'*path.count('/'); url=SITE+('' if path=='index.html' else path)
    bc=[('Trang chủ','index.html')]+list(crumbs); lds=[]
    if crumbs: lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+('' if u=='index.html' else u)} for i,(n,u) in enumerate(bc)]})
    if ld: lds.append(ld)
    crumb=''
    if crumbs: crumb='<nav class="bc" aria-label="Breadcrumb">'+' › '.join(f'<a href="{p}{u}">{E(n)}</a>' for n,u in bc[:-1])+' › <span aria-current="page">'+E(bc[-1][0])+'</span></nav>'
    nv=''.join(f'<a href="{p}{u}"'+(' aria-current="page"' if k==nav else '')+f'>{n}</a>' for k,n,u in NAV)
    meta='<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">'
    if not noindex: urls.append(url)
    h=f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{meta}
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="MKT Lab"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="{p}assets/style.css">
'''+''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False)+'</script>\n' for x in lds)+f'''</head>
<body>
<a class="skip" href="#main">Bỏ qua điều hướng</a>
<header><div class="w top"><a class="logo" href="{p}index.html">MKT Lab</a><nav aria-label="Điều hướng chính">{nv}</nav></div></header>
<main id="main" class="w">
{crumb}
{body}
</main>
<footer><div class="w">MKT Lab dành cho sinh viên và người làm marketing. Số liệu bạn nhập chỉ được xử lý trên máy của bạn. Nội dung mang tính tham khảo, hãy đối chiếu với dữ liệu thực tế của chiến dịch. · <a href="{p}quyen-rieng.html">Quyền riêng tư</a></div></footer>
<script src="{p}assets/app.js" defer></script>
</body>
</html>
'''
    w(path,h)
def card(href,t,d): return f'<div class="card"><a href="{href}"><h2>{E(t)}</h2><p class="mut">{E(d)}</p></a></div>'
def webapp(n,d,path): return {"@context":"https://schema.org","@type":"WebApplication","name":n,"description":d,"url":SITE+path,"applicationCategory":"BusinessApplication","operatingSystem":"Web","inLanguage":"vi","offers":{"@type":"Offer","price":"0","priceCurrency":"VND"}}
MET=[('ctr','CTR','Click-Through Rate (tỷ lệ nhấp)','Clicks ÷ Impressions × 100%','Quảng cáo hiển thị 200.000 lần và nhận 3.000 click thì CTR = 3.000 ÷ 200.000 × 100 = 1,5%.','CTR cho biết quảng cáo có đủ hấp dẫn để người xem bấm vào hay không. CTR thấp có thể do hình ảnh, tiêu đề hoặc đối tượng chưa phù hợp.','Mức CTR “tốt” khác nhau theo ngành, kênh và định dạng, nên hãy so sánh với các chiến dịch trước của bạn. CTR cao mà không có chuyển đổi nghĩa là cần xem lại trang đích.'),
('cpc','CPC','Cost Per Click (chi phí mỗi lượt click)','Chi phí ÷ Clicks','Chi 5.000.000 ₫ cho 3.000 click thì CPC ≈ 1.667 ₫.','CPC cho biết mỗi lượt truy cập từ quảng cáo tốn bao nhiêu. Dùng để so sánh hiệu quả lưu lượng giữa các kênh và nhóm quảng cáo.','CPC thấp chưa chắc tốt nếu người click không mua hàng; hãy đọc cùng CPA.'),
('cpm','CPM','Cost Per Mille (chi phí cho 1.000 lượt hiển thị)','(Chi phí ÷ Impressions) × 1.000','Chi 5.000.000 ₫ cho 200.000 lượt hiển thị thì CPM = 25.000 ₫.','CPM thường dùng cho mục tiêu nhận diện thương hiệu, nơi quảng cáo được mua theo lượt hiển thị.','CPM biến động theo thời điểm, đối tượng và độ cạnh tranh; hãy so sánh trong cùng kênh và cùng giai đoạn.'),
('cpl','CPL','Cost Per Lead (chi phí mỗi khách hàng tiềm năng)','Chi phí ÷ Leads','Chi 5.000.000 ₫ thu về 150 lead thì CPL ≈ 33.333 ₫.','Lead là người để lại thông tin liên hệ (form, số điện thoại…). CPL cho biết chi phí để có một khách hàng tiềm năng.','Hãy định nghĩa rõ thế nào là lead hợp lệ trước khi tính, vì lead kém chất lượng làm CPL trông đẹp một cách đánh lừa.'),
('cpa','CPA','Cost Per Acquisition (chi phí mỗi chuyển đổi)','Chi phí ÷ Conversions','Chi 5.000.000 ₫ cho 40 đơn hàng thì CPA = 125.000 ₫.','Chuyển đổi có thể là đơn hàng, đăng ký hay cài đặt ứng dụng; CPA cho biết chi phí để đạt hành động bạn mong muốn.','Hãy so CPA với lợi nhuận thu về trên mỗi khách hàng: CPA chỉ chấp nhận được khi thấp hơn khoản đó.'),
('roas','ROAS','Return On Ad Spend (doanh thu trên chi phí quảng cáo)','Doanh thu từ quảng cáo ÷ Chi phí quảng cáo','Doanh thu 20.000.000 ₫ từ 5.000.000 ₫ quảng cáo thì ROAS = 4x.','ROAS cho biết mỗi 1 đồng chi cho quảng cáo mang lại bao nhiêu đồng doanh thu.','ROAS chưa trừ giá vốn và chi phí vận hành, nên ROAS cao chưa chắc có lãi. Hãy xem thêm ROI.'),
('roi','ROI','Return On Investment (tỷ suất lợi nhuận)','(Doanh thu − Tổng chi phí) ÷ Tổng chi phí × 100%','Doanh thu 20.000.000 ₫, tổng chi phí 12.000.000 ₫ thì ROI ≈ 66,7%.','ROI đo lợi nhuận so với toàn bộ chi phí bỏ ra, gồm giá vốn, vận hành và quảng cáo.','Hãy thống nhất “tổng chi phí” gồm những khoản nào, nếu không các con số sẽ không so sánh được với nhau.')]
AS={a['key']:a['slug'] for a in articles.ARTS}
AT={a['key']:a['tool'] for a in articles.ARTS}
RA={'ctr':'ctr-la-gi','cpc':'cpc-cpm-cpl-cpa-la-gi','cpm':'cpc-cpm-cpl-cpa-la-gi','cpl':'cpc-cpm-cpl-cpa-la-gi','cpa':'cpc-cpm-cpl-cpa-la-gi','roas':'roas-va-roi','roi':'roas-va-roi'}
BMX=' Đây là số liệu quảng cáo Facebook tại Mỹ, không phải Việt Nam; hãy so với lịch sử của chính bạn. <a href="../kien-thuc/benchmark-quang-cao-facebook.html">Xem nguồn và hạn chế</a>.'
BM={'ctr':'Theo WordStream/LocaliQ 2026, CTR trung bình khoảng 1,93% (chiến dịch traffic) và 2,70% (chiến dịch leads).','cpc':'Theo WordStream/LocaliQ 2026, CPC trung bình khoảng 0,60 USD (traffic) và 1,80 USD (leads).','cpl':'Theo WordStream/LocaliQ 2026, CPL trung bình của chiến dịch leads khoảng 27,39 USD.'}
TN={'may-tinh-marketing':'Máy tính marketing','utm-builder':'UTM Builder','tao-campaign-brief':'Campaign Brief'}
for m in MET: TN['tinh-'+m[0]]=f'Tính {m[1]}'
ADesc={k:d for k,t,d,h in [(a[0],a[1],a[2],a[3]) for a in arts]}
tools=[]  # (slug,title,desc)
# máy tính tổng hợp + từng chỉ số
d='Máy tính CTR, CPC, CPM, CPL, CPA, ROAS, ROI miễn phí bằng tiếng Việt, hiển thị công thức và phép tính thay số cụ thể.'
pth='cong-cu/may-tinh-marketing.html'
page(pth,'Máy tính marketing online: CTR, CPC, ROAS, ROI | MKT Lab',d,'<h1>Máy tính marketing</h1>'+calcsec()+'<div class="art"><h2>Chỉ số nào dùng khi nào?</h2><p>Nhận diện thương hiệu thường xem CPM, lấy khách tiềm năng xem CPL, bán hàng xem CPA, ROAS và ROI. Chọn một chỉ số để xem công thức, ví dụ và cách đọc kết quả:</p><ul class="links">'+''.join(f'<li><a href="tinh-{m[0]}.html">{m[1]}</a></li>' for m in MET)+'</ul></div>',[('Công cụ','cong-cu.html'),('Máy tính marketing',pth)],'may',webapp('Máy tính marketing',d,pth))
for k,n,full,f,ex,mean,tip in MET:
    pth=f'cong-cu/tinh-{k}.html'; d=f'Công cụ tính {n} miễn phí: công thức {f}, ví dụ bằng tiếng Việt và cách đọc kết quả. Tính ngay trên trình duyệt, không cần đăng ký.'
    s=calcsec(n)
    s=re.sub(r'<p class="mut">Nhập số liệu.*?</p>','',s,1,flags=re.S)
    if n not in ('ROAS','ROI'): s=re.sub(r'<p class="mut">Nếu để trống.*?</p>','',s,1,flags=re.S)
    bm=f'<h2>Mức tham khảo</h2><p>{BM[k]}{BMX}</p>' if k in BM else ''
    other=''.join(f'<li><a href="tinh-{o[0]}.html">{o[1]}</a></li>' for o in MET if o[0]!=k)
    body=f'<h1>Tính {n} online</h1><p class="mut">{n} là {E(full)}. Nhập số liệu để tính ngay.</p>'+s+f'<div class="art"><h2>Công thức tính {n}</h2><p><strong>{n} = {E(f)}</strong></p><h2>Ví dụ</h2><p>{E(ex)}</p><h2>{n} cho biết điều gì?</h2><p>{E(mean)}</p><h2>Lưu ý khi đọc kết quả</h2><p>{E(tip)}</p>{bm}<h2>Đọc thêm</h2><p><a href="../kien-thuc/{RA[k]}.html">Bài viết chi tiết về {n}</a></p><h2>Chỉ số khác</h2><ul class="links">{other}</ul><p><a href="../kien-thuc.html">Đọc thêm bài viết kiến thức marketing →</a></p></div>'
    page(pth,f'Tính {n} online – công thức & ví dụ | MKT Lab',d,body,[('Công cụ','cong-cu.html'),(f'Tính {n}',pth)],'may',webapp(f'Tính {n}',d,pth))
# utm, brief
d='Tạo link UTM đúng chuẩn miễn phí: tự chuẩn hóa chữ thường, giữ nguyên tham số có sẵn và kiểm tra URL hợp lệ.'
pth='cong-cu/utm-builder.html'
page(pth,'UTM Builder: tạo link UTM online miễn phí | MKT Lab',d,'<h1>UTM Builder</h1>'+sec('utm',0)+'<div class="art"><h2>Cách đặt tên UTM</h2><p>Dùng chữ thường, không dấu, nối bằng “_” và thống nhất trong cả nhóm. Xem thêm <a href="../kien-thuc/utm-la-gi.html">UTM là gì và cách đặt tên chuẩn</a>.</p></div>',[('Công cụ','cong-cu.html'),('UTM Builder',pth)],'utm',webapp('UTM Builder',d,pth))
d='Tạo campaign brief có cấu trúc bằng tiếng Việt: mục tiêu, đối tượng, insight, kênh, ngân sách, KPI. Miễn phí, sao chép được ngay.'
pth='cong-cu/tao-campaign-brief.html'
page(pth,'Tạo Campaign Brief online miễn phí | MKT Lab',d,'<h1>Tạo Campaign Brief</h1>'+sec('brief',0)+'<div class="art"><h2>Brief nên có gì?</h2><p>Xem <a href="../kien-thuc/campaign-brief-gom-nhung-gi.html">Campaign brief gồm những gì</a> để hiểu từng mục.</p></div>',[('Công cụ','cong-cu.html'),('Campaign Brief',pth)],'brief',webapp('Campaign Brief',d,pth))
# bài viết
for k,t,ds,h in arts:
    pth=f'kien-thuc/{AS[k]}.html'; tl=AT[k]
    page(pth,f'{t} | MKT Lab',ds,f'<article class="art"><h1>{t}</h1><p class="mut">Cập nhật: {DATE}</p>{h}<p><a href="../cong-cu/{tl}.html">Dùng công cụ: {TN[tl]} →</a></p><p><a href="../kien-thuc.html">← Tất cả bài viết</a></p></article>',[('Kiến thức','kien-thuc.html'),(t,pth)],'kt',{"@context":"https://schema.org","@type":"Article","headline":t,"description":ds,"inLanguage":"vi","dateModified":DATE,"author":{"@type":"Organization","name":"MKT Lab"},"mainEntityOfPage":SITE+pth})
# hub, home, privacy, 404
alltools=[('may-tinh-marketing','Máy tính marketing','Tính nhiều chỉ số cùng lúc.')]+[(f'tinh-{m[0]}',f'Tính {m[1]}',m[2]) for m in MET]+[('utm-builder','UTM Builder','Tạo link theo dõi chiến dịch.'),('tao-campaign-brief','Campaign Brief','Soạn brief có cấu trúc.')]
page('cong-cu.html','Công cụ marketing online miễn phí | MKT Lab','Danh sách công cụ marketing tiếng Việt: máy tính CTR, CPC, CPM, CPL, CPA, ROAS, ROI, UTM Builder và Campaign Brief.','<h1>Công cụ marketing</h1><p class="mut">Tất cả công cụ chạy trên trình duyệt, không cần đăng ký.</p><div class="grid">'+''.join(card(f'cong-cu/{s}.html',t,x) for s,t,x in alltools)+'</div>',[('Công cụ','cong-cu.html')])
page('kien-thuc.html','Kiến thức marketing cơ bản bằng tiếng Việt | MKT Lab','Bài viết giải thích CTR, CPC, ROAS, ROI, UTM và campaign brief bằng ngôn ngữ dễ hiểu kèm ví dụ thực tế.','<h1>Kiến thức marketing</h1><p class="mut">Các khái niệm nền tảng, giải thích ngắn gọn kèm ví dụ.</p><div class="grid">'+''.join(card(f'kien-thuc/{AS[k]}.html',t,ds) for k,t,ds,h in arts)+'</div>',[('Kiến thức','kien-thuc.html')],'kt')
page('index.html','MKT Lab – Bộ công cụ marketing tiếng Việt miễn phí','Máy tính CTR, CPC, ROAS, ROI, UTM Builder, tạo Campaign Brief và kiến thức marketing bằng tiếng Việt. Miễn phí, không cần đăng ký.','<h1>Bộ công cụ marketing tiếng Việt</h1><p class="mut">Tính chỉ số quảng cáo, tạo link UTM, soạn campaign brief. Miễn phí, không cần đăng ký, mọi thứ xử lý ngay trên trình duyệt của bạn.</p><div class="grid">'+card('cong-cu/may-tinh-marketing.html','Máy tính marketing','CTR, CPC, CPM, CPL, CPA, ROAS, ROI kèm công thức.')+card('cong-cu/utm-builder.html','UTM Builder','Tạo link theo dõi chiến dịch đúng chuẩn.')+card('cong-cu/tao-campaign-brief.html','Campaign Brief','Điền form, nhận brief có cấu trúc.')+card('kien-thuc.html','Kiến thức','Giải thích khái niệm bằng ví dụ.')+'</div><div class="art"><h2>Tính nhanh từng chỉ số</h2><ul class="links">'+''.join(f'<li><a href="cong-cu/tinh-{m[0]}.html">{m[1]}</a></li>' for m in MET)+'</ul></div>')
page('quyen-rieng.html','Chính sách quyền riêng tư | MKT Lab','MKT Lab xử lý số liệu ngay trên trình duyệt của bạn và không gửi dữ liệu nhập vào máy chủ.','<article class="art"><h1>Chính sách quyền riêng tư</h1><p>Các công cụ của MKT Lab chạy hoàn toàn trên trình duyệt. Số liệu bạn nhập vào máy tính, UTM Builder và Campaign Brief không được gửi tới máy chủ của chúng tôi.</p><p>Bản nháp Campaign Brief được lưu trong bộ nhớ cục bộ (localStorage) của trình duyệt để bạn không mất dữ liệu; bạn có thể xóa bằng nút “Xóa dữ liệu”. Trang web hiện không dùng cookie theo dõi hay công cụ phân tích.</p><p>Nhà cung cấp hosting có thể ghi nhật ký truy cập kỹ thuật theo chính sách riêng của họ.</p></article>',[('Quyền riêng tư','quyen-rieng.html')])
page('404.html','Không tìm thấy trang | MKT Lab','Trang bạn tìm không tồn tại.','<h1>Không tìm thấy trang</h1><p><a href="index.html">Về trang chủ</a> hoặc xem <a href="cong-cu.html">các công cụ</a>.</p>',noindex=True)
t=open(os.path.join(OUT,'404.html'),encoding='utf-8').read(); w('404.html',re.sub(r'(href|src)="(?!http|/|#)',r'\1="/',t))
w('assets/style.css',css+'\n'); w('assets/app.js',app)
w('robots.txt',f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
w('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{DATE}</lastmod></url>\n' for u in urls)+'</urlset>\n')
w('README.txt','MKT Lab - website tinh (HTML/CSS/JS thuan)\n\n1. Mo thu muc nay bang VS Code, bam "Go Live" (Live Server), hoac mo index.html bang trinh duyet.\n2. Khi co ten mien: chay  python build.py https://tenmien.vn  de cap nhat canonical va sitemap.xml.\n3. Dua ca thu muc len GitHub Pages / Netlify / Cloudflare Pages (keo tha thu muc la xong).\n4. File 404.html dung duong dan tuong doi, nen dat website o goc ten mien.\n')
print(len(urls),'pages indexed')
