# -*- coding: utf-8 -*-
S={'gads':('Google Ads Help – Click-through rate (CTR): Definition','https://support.google.com/google-ads/answer/2615875'),
'ga4':('Google Analytics Help – URL builders: Collect campaign data with custom URLs','https://support.google.com/analytics/answer/10917952'),
'ws':('WordStream/LocaliQ – Facebook Ads Benchmarks 2026','https://www.wordstream.com/blog/facebook-ads-benchmarks-2026'),
'sel':('Search Engine Land – Facebook ad costs fall as traffic and lead performance improves','https://searchengineland.com/facebook-ad-costs-fall-as-traffic-and-lead-performance-improvements-report-488433'),
'coup':('Coupler.io – Facebook Ads Statistics 2026 (tổng hợp lại số liệu của WordStream)','https://blog.coupler.io/facebook-ads-statistics/')}
DORAN='Doran, G. T. (1981). There’s a S.M.A.R.T. way to write management’s goals and objectives. <em>Management Review</em>, 70(11), 35–36.'
def src(keys,extra=''):
    li=''.join(f'<li><a href="{S[k][1]}" rel="noopener noreferrer">{S[k][0]}</a></li>' for k in keys)
    return f'<h2>Nguồn tham khảo</h2><ul>{li}{extra}</ul><p class="mut">Công thức cơ bản là các định nghĩa phổ biến trong ngành; mỗi nền tảng quảng cáo có thể tính hơi khác nhau, hãy đối chiếu với định nghĩa trong báo cáo của nền tảng bạn dùng.</p>'
BMNOTE='<p class="mut">Số liệu benchmark ở đây lấy từ quảng cáo Facebook tại Mỹ, tính bằng USD, nên chỉ mang tính tham khảo. <a href="benchmark-quang-cao-facebook.html">Xem chi tiết và hạn chế của số liệu</a>.</p>'
ARTS=[
dict(key='ctr',slug='ctr-la-gi',tool='tinh-ctr',title='CTR là gì? Công thức tính, ví dụ và cách đọc đúng',
desc='CTR (click-through rate) là tỷ lệ click trên lượt hiển thị. Hiểu công thức, ví dụ tính, các yếu tố ảnh hưởng và những sai lầm thường gặp khi đọc CTR.',
body='''<p>CTR (Click-Through Rate, tỷ lệ nhấp) cho biết trong số những người nhìn thấy quảng cáo hay liên kết của bạn, có bao nhiêu phần trăm đã bấm vào. Google Ads định nghĩa CTR là số click chia cho số lần quảng cáo được hiển thị; ví dụ 5 click trên 100 lượt hiển thị cho CTR 5%.</p>
<h2>Công thức và ví dụ</h2>
<p><strong>CTR = Clicks ÷ Impressions × 100%</strong></p>
<p>Một quảng cáo hiển thị 200.000 lần và nhận 3.000 click có CTR = 3.000 ÷ 200.000 × 100 = 1,5%. Bạn có thể thử ngay với <a href="../cong-cu/tinh-ctr.html">công cụ tính CTR</a>.</p>
<h2>CTR cho biết điều gì?</h2>
<p>CTR là thước đo mức độ hấp dẫn và phù hợp của quảng cáo với người xem. Theo Google, CTR cao là dấu hiệu người dùng thấy quảng cáo hữu ích và liên quan, và với Google Ads, CTR còn đóng góp vào “expected CTR”, một thành phần của Ad Rank. Vì vậy CTR không chỉ là con số báo cáo mà có thể ảnh hưởng tới chi phí và vị trí hiển thị.</p>
<h2>Những yếu tố làm CTR thay đổi</h2>
<ul><li><strong>Nội dung quảng cáo:</strong> hình ảnh, tiêu đề, lời kêu gọi hành động.</li><li><strong>Đối tượng:</strong> quảng cáo đúng người sẽ có CTR tốt hơn quảng cáo phủ rộng.</li><li><strong>Vị trí và định dạng:</strong> feed, story, tìm kiếm hay hiển thị có mặt bằng CTR khác nhau.</li><li><strong>Mục tiêu chiến dịch:</strong> chiến dịch traffic và leads có CTR trung bình khác nhau.</li></ul>
<h2>Sai lầm thường gặp</h2>
<ul><li><strong>Chỉ nhìn CTR.</strong> CTR cao nhưng không ra đơn nghĩa là quảng cáo hút click nhưng trang đích hoặc ưu đãi chưa đủ sức thuyết phục. Hãy đọc cùng <a href="cpc-cpm-cpl-cpa-la-gi.html">CPC và CPA</a>.</li><li><strong>So sánh khác loại.</strong> Google lưu ý CTR “tốt” phụ thuộc vào thứ bạn quảng cáo và mạng lưới bạn dùng, nên đừng so CTR của quảng cáo tìm kiếm với quảng cáo mạng xã hội.</li><li><strong>Mẫu quá nhỏ.</strong> Vài chục lượt hiển thị chưa đủ để kết luận.</li></ul>
<h2>Mức CTR tham khảo</h2>
<p>Theo báo cáo WordStream/LocaliQ 2026, CTR trung bình của quảng cáo Facebook tại Mỹ khoảng 1,93% với chiến dịch traffic và 2,70% với chiến dịch leads.</p>'''+BMNOTE+src(['gads','ws','coup'])),
dict(key='cost',slug='cpc-cpm-cpl-cpa-la-gi',tool='may-tinh-marketing',title='CPC, CPM, CPL, CPA khác nhau thế nào? Công thức và cách chọn',
desc='Phân biệt CPC, CPM, CPL và CPA: công thức, ví dụ tính bằng VND, khi nào dùng chỉ số nào và mức tham khảo từ báo cáo benchmark 2026.',
body='''<p>Bốn chỉ số này đều là chi phí trung bình, nhưng mỗi chỉ số tính trên một “đơn vị kết quả” khác nhau. Chọn đúng chỉ số theo mục tiêu chiến dịch giúp bạn tránh kết luận sai.</p>
<h2>Công thức</h2>
<table><caption>So sánh bốn chỉ số chi phí</caption><thead><tr><th scope="col">Chỉ số</th><th scope="col">Công thức</th><th scope="col">Dùng khi</th></tr></thead><tbody>
<tr><th scope="row">CPC</th><td>Chi phí ÷ Clicks</td><td>Chiến dịch kéo traffic</td></tr>
<tr><th scope="row">CPM</th><td>Chi phí ÷ Impressions × 1.000</td><td>Nhận diện thương hiệu</td></tr>
<tr><th scope="row">CPL</th><td>Chi phí ÷ Leads</td><td>Thu thập khách hàng tiềm năng</td></tr>
<tr><th scope="row">CPA</th><td>Chi phí ÷ Conversions</td><td>Bán hàng, đăng ký, cài đặt</td></tr></tbody></table>
<h2>Ví dụ bằng VND</h2>
<p>Chi 5.000.000 ₫, được 200.000 lượt hiển thị, 3.000 click, 150 lead và 40 đơn hàng. Khi đó CPM = 25.000 ₫, CPC ≈ 1.667 ₫, CPL ≈ 33.333 ₫ và CPA = 125.000 ₫. Cùng một khoản chi nhưng bốn chỉ số trả lời bốn câu hỏi khác nhau. Tính nhanh bằng <a href="../cong-cu/may-tinh-marketing.html">máy tính marketing</a>.</p>
<h2>Cách chọn chỉ số</h2>
<ul><li>Mục tiêu <strong>nhận diện</strong>: theo dõi CPM và reach.</li><li>Mục tiêu <strong>lưu lượng</strong>: theo dõi CPC và CTR.</li><li>Mục tiêu <strong>khách tiềm năng</strong>: theo dõi CPL, nhưng cần định nghĩa rõ thế nào là lead đạt chuẩn.</li><li>Mục tiêu <strong>bán hàng</strong>: theo dõi CPA, ROAS và ROI.</li></ul>
<h2>Cẩn trọng khi diễn giải</h2>
<p>CPC thấp chưa chắc tốt nếu người click không mua. CPL đẹp nhưng lead không liên lạc được thì vô nghĩa. CPA chỉ có ý nghĩa khi so với lợi nhuận bạn thu về từ một khách hàng.</p>
<h2>Mức tham khảo</h2>
<p>Theo WordStream/LocaliQ 2026, quảng cáo Facebook tại Mỹ có CPC trung bình khoảng 0,60 USD với chiến dịch traffic; chiến dịch leads có CPC khoảng 1,80 USD, tỷ lệ chuyển đổi khoảng 8,54% và CPL khoảng 27,39 USD.</p>'''+BMNOTE+src(['ws','sel'])),
dict(key='roas',slug='roas-va-roi',tool='tinh-roas',title='ROAS và ROI: khác nhau thế nào và khi nào ROAS cao vẫn lỗ?',
desc='Phân biệt ROAS và ROI bằng ví dụ cụ thể, cách tính ROAS hòa vốn theo biên lợi nhuận và những lỗi thường gặp khi đánh giá hiệu quả quảng cáo.',
body='''<p>ROAS và ROI đều đo hiệu quả, nhưng tính trên mẫu số khác nhau, và đó là nguồn gốc của rất nhiều nhầm lẫn.</p>
<h2>Công thức</h2>
<ul><li><strong>ROAS = Doanh thu từ quảng cáo ÷ Chi phí quảng cáo.</strong> Kết quả thường viết dạng “4x”.</li><li><strong>ROI = (Doanh thu − Tổng chi phí) ÷ Tổng chi phí × 100%.</strong> Tổng chi phí gồm quảng cáo, giá vốn, vận hành và các khoản liên quan.</li></ul>
<h2>Ví dụ</h2>
<p>Doanh thu 20.000.000 ₫ từ chi phí quảng cáo 5.000.000 ₫ cho ROAS = 4x. Nhưng nếu tổng chi phí (cả giá vốn và vận hành) là 12.000.000 ₫ thì ROI = (20 − 12) ÷ 12 ≈ 66,7%. Thử với <a href="../cong-cu/tinh-roas.html">công cụ ROAS</a> và <a href="../cong-cu/tinh-roi.html">công cụ ROI</a>.</p>
<h2>ROAS hòa vốn</h2>
<p>Về mặt số học, nếu biên lợi nhuận gộp là m (tỷ lệ lợi nhuận gộp trên doanh thu) thì ROAS hòa vốn xấp xỉ 1 ÷ m, chưa tính chi phí vận hành. Biên 30% cho ROAS hòa vốn ≈ 3,33x; ROAS 4x khi đó chỉ để lại khoảng 1.000.000 ₫ lợi nhuận gộp từ ví dụ trên (6.000.000 ₫ lợi nhuận gộp trừ 5.000.000 ₫ quảng cáo), trước các chi phí khác. Vì thế ROAS “đẹp” vẫn có thể lỗ.</p>
<h2>Những điểm cần lưu ý</h2>
<ul><li>Doanh thu mà nền tảng ghi nhận phụ thuộc cách tính attribution; số trong báo cáo quảng cáo có thể lệch so với doanh thu thực.</li><li>Hãy thống nhất “tổng chi phí” gồm khoản nào trước khi so sánh ROI giữa các chiến dịch.</li><li>ROAS phù hợp để tối ưu hằng ngày; ROI phù hợp để đánh giá hiệu quả kinh doanh.</li></ul>'''+src([])),
dict(key='utm',slug='utm-la-gi',tool='utm-builder',title='UTM là gì? Cách đặt tên tham số UTM chuẩn cho chiến dịch',
desc='Hướng dẫn UTM: các tham số utm_source, utm_medium, utm_campaign, quy tắc đặt tên nhất quán, lỗi phổ biến và cách kiểm tra theo tài liệu của Google Analytics.',
body='''<p>UTM là các tham số gắn vào cuối URL để Google Analytics biết lượt truy cập đến từ đâu. Theo tài liệu của Google Analytics, khi người dùng bấm vào link có tham số này, giá trị được gửi về và hiển thị trong báo cáo thu hút lưu lượng truy cập (Traffic acquisition).</p>
<h2>Các tham số chính</h2>
<ul><li><code>utm_source</code>: nguồn giới thiệu, ví dụ google, newsletter.</li><li><code>utm_medium</code>: loại kênh, ví dụ cpc, email, paid_social.</li><li><code>utm_campaign</code>: tên chiến dịch, ví dụ spring_sale.</li><li><code>utm_term</code>: từ khóa trả phí; <code>utm_content</code>: phân biệt biến thể nội dung hoặc vị trí link.</li></ul>
<p>Google khuyến nghị luôn dùng ít nhất <code>utm_source</code>, <code>utm_medium</code> và <code>utm_campaign</code>. Nếu thiếu, báo cáo có thể hiển thị giá trị (not set).</p>
<h2>Ví dụ</h2>
<p><code>https://example.com/?utm_source=facebook&amp;utm_medium=paid_social&amp;utm_campaign=sale_12_12</code></p>
<p>Tham số được nối bằng dấu <code>?</code> sau URL, mỗi cặp dạng tên=giá trị và ngăn cách nhau bằng <code>&amp;</code>. Nếu URL có phần <code>#</code>, tham số nên đặt trước <code>#</code>. <a href="../cong-cu/utm-builder.html">UTM Builder</a> của MKT Lab xử lý việc này tự động.</p>
<h2>Quy tắc đặt tên</h2>
<ul><li><strong>Nhất quán và phân biệt hoa thường.</strong> Theo Google Analytics, giá trị phân biệt chữ hoa chữ thường, nên “SpringSale” và “Spring_Sale” bị tính là hai chiến dịch. Hãy dùng chữ thường, không dấu, nối bằng “_”.</li><li><strong>Một medium cho mỗi kênh.</strong> Google gợi ý dùng một giá trị duy nhất cho mỗi kênh, như paid_social hoặc organic_search.</li><li><strong>Một nguồn cho mỗi nền tảng.</strong> Ví dụ facebook, instagram, tiktok.</li><li><strong>Lập bảng quy ước</strong> chung cho cả nhóm để tránh mỗi người đặt một kiểu.</li></ul>
<h2>Lỗi thường gặp</h2>
<p>Đặt tên ngẫu hứng, mỗi người một kiểu viết hoa, dùng khoảng trắng và dấu tiếng Việt, hoặc quên tham số bắt buộc. Những lỗi này khiến một chiến dịch bị tách thành nhiều dòng trong báo cáo.</p>'''+src(['ga4'])),
dict(key='brief',slug='campaign-brief-gom-nhung-gi',tool='tao-campaign-brief',title='Campaign brief gồm những gì? Cấu trúc và ví dụ dễ áp dụng',
desc='Campaign brief là gì, gồm những phần nào, cách viết mục tiêu SMART và ví dụ brief ngắn cho chiến dịch bán hàng. Kèm công cụ tạo brief miễn phí.',
body='''<p>Campaign brief là tài liệu ngắn tóm tắt mọi thứ cần thống nhất trước khi chạy chiến dịch: vì sao làm, làm cho ai, nói gì, ở đâu, tốn bao nhiêu và đo bằng gì. Một brief tốt giúp cả nhóm cùng hiểu một mục tiêu và giúp việc đánh giá sau chiến dịch có căn cứ.</p>
<h2>Các phần nên có</h2>
<ol><li><strong>Bối cảnh và vấn đề:</strong> chuyện gì đang xảy ra với doanh số, thương hiệu hoặc thị trường.</li><li><strong>Mục tiêu:</strong> viết theo SMART.</li><li><strong>Đối tượng mục tiêu:</strong> ai, ở đâu, hành vi gì.</li><li><strong>Insight:</strong> điều khách hàng thật sự nghĩ hoặc làm khiến thông điệp có cơ sở.</li><li><strong>Thông điệp chính:</strong> một ý chính, dễ nhớ.</li><li><strong>Kênh triển khai và ngân sách.</strong></li><li><strong>KPI:</strong> mỗi KPI một con số cụ thể.</li><li><strong>Thời gian và rủi ro:</strong> mốc triển khai và phương án dự phòng.</li></ol>
<h2>Mục tiêu SMART</h2>
<p>Khung SMART xuất phát từ bài báo của George T. Doran năm 1981: mục tiêu nên cụ thể (Specific), đo lường được (Measurable), khả thi (Achievable hoặc Assignable), thực tế (Realistic) và có thời hạn (Time-related). Ví dụ: “Đạt 300 đơn hàng trong 7 ngày (12–18/12)” tốt hơn “tăng doanh số”.</p>
<h2>Ví dụ rút gọn</h2>
<p><strong>Chiến dịch:</strong> Sale 12.12 cho shop mỹ phẩm. <strong>Mục tiêu:</strong> 300 đơn trong 7 ngày. <strong>Đối tượng:</strong> nữ 20–30 tuổi, từng mua trong 6 tháng. <strong>Kênh:</strong> Facebook Ads, TikTok, Zalo OA. <strong>KPI:</strong> ROAS ≥ 4, CPA ≤ 100.000 ₫. <strong>Rủi ro:</strong> hết hàng sản phẩm chủ lực, cần chuẩn bị tồn kho.</p>
<p>Bạn có thể điền sẵn ví dụ này trong <a href="../cong-cu/tao-campaign-brief.html">công cụ tạo brief</a> và sửa theo chiến dịch của mình.</p>
<h2>Mẹo viết brief</h2>
<ul><li>Ngắn gọn, ưu tiên một trang.</li><li>Mỗi KPI gắn với một con số và công thức tính rõ ràng.</li><li>Ghi cả giả định (ví dụ tỷ lệ chuyển đổi dự kiến) để sau chiến dịch có thể đối chiếu.</li></ul>
<h2>Nguồn tham khảo</h2><ul><li>'''+DORAN+'''</li></ul>'''),
dict(key='bench',slug='benchmark-quang-cao-facebook',tool='may-tinh-marketing',title='Benchmark quảng cáo Facebook 2026: CTR, CPC, CPL tham khảo',
desc='Số liệu benchmark quảng cáo Facebook 2026 từ WordStream/LocaliQ: CTR, CPC, tỷ lệ chuyển đổi, CPL cho chiến dịch traffic và leads, kèm hạn chế khi áp dụng ở Việt Nam.',
body='''<p>Benchmark giúp bạn biết chiến dịch của mình đang ở đâu so với mặt bằng chung. Tuy nhiên, số liệu công khai gần như đều đến từ thị trường Mỹ; mình chưa tìm được nguồn benchmark riêng cho Việt Nam đủ tin cậy để đưa vào đây.</p>
<h2>Số liệu 2026 (Facebook, Mỹ, USD)</h2>
<p>Báo cáo của WordStream/LocaliQ phân tích gần 1.800 chiến dịch Facebook, tách theo hai mục tiêu là traffic và leads.</p>
<div style="overflow-x:auto"><table><caption>Mức trung bình theo mục tiêu chiến dịch</caption><thead><tr><th scope="col">Chỉ số</th><th scope="col">Chiến dịch traffic</th><th scope="col">Chiến dịch leads</th></tr></thead><tbody>
<tr><th scope="row">CTR</th><td>1,93%</td><td>2,70%</td></tr>
<tr><th scope="row">CPC</th><td>0,60 USD</td><td>1,80 USD</td></tr>
<tr><th scope="row">Tỷ lệ chuyển đổi</th><td>Không có</td><td>8,54%</td></tr>
<tr><th scope="row">CPL</th><td>Không áp dụng</td><td>27,39 USD</td></tr></tbody></table></div>
<p>Theo báo cáo này, CPC của chiến dịch traffic giảm 14,29% so với năm trước (từ 0,70 USD xuống 0,60 USD).</p>
<h2>Vì sao không nên áp thẳng vào Việt Nam</h2>
<ul><li><strong>Khác thị trường:</strong> chi phí quảng cáo, sức mua và mức cạnh tranh ở Mỹ khác Việt Nam.</li><li><strong>Khác nguồn, khác số:</strong> các tổng hợp khác nhau công bố mức trung bình khác nhau tùy mẫu và cách tính.</li><li><strong>Khác ngành:</strong> trung bình toàn ngành che đi chênh lệch lớn giữa các ngành.</li><li><strong>Chỉ có Facebook:</strong> số liệu không áp dụng cho Google, TikTok hay Zalo.</li></ul>
<h2>Cách dùng đúng</h2>
<p>Coi benchmark như điểm tham chiếu để đặt câu hỏi, không phải mục tiêu. Cách đáng tin nhất là xây benchmark của chính bạn: ghi lại CTR, CPC, CPL, CPA của các chiến dịch cũ theo cùng một cách tính, rồi so chiến dịch mới với lịch sử đó. Dùng <a href="../cong-cu/may-tinh-marketing.html">máy tính marketing</a> để tính nhất quán.</p>'''+src(['ws','sel','coup'])),
]
