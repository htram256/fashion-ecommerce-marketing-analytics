# StyleViet | Phân tích hiệu quả marketing thương mại điện tử thời trang

[English](README.md) | **Tiếng Việt**

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

**Doanh nghiệp thời trang nên phân bổ đồng quảng cáo tiếp theo vào đâu?** Trong tình huống mô phỏng năm 2024, Google Ads đạt ROAS 3,05×, trong khi Facebook Ads chiếm 56,7% chi phí nhưng chỉ đạt 1,75×. Bên cạnh việc thử nghiệm tái phân bổ ngân sách, dự án tập trung đánh giá hiệu quả chuyển đổi lượt nhấp thành đơn hàng.

[Tải báo cáo Power BI](powerbi/StyleViet.pbix?raw=true) · [Khám phá SQL](sql/) · [Quy trình Python](analysis.py)

**Khám phá:** [📊 Dashboard](#5-dashboard-power-bi) · [🛠 Phân tích SQL](#phân-tích-sql) · [💡 Insight](#6-phát-hiện-và-ý-nghĩa-kinh-doanh) · [🎯 Hành động](#7-call-to-action--đề-xuất-hành-động) · [📈 Mô phỏng ngân sách](#8-mô-phỏng-tái-phân-bổ-ngân-sách)

## 1. Tổng quan dự án

Dự án phân tích dữ liệu cấp chiến dịch của một nhà bán lẻ thời trang Việt Nam giả lập, kinh doanh áo, quần, váy, giày và phụ kiện. Kết quả hỗ trợ quyết định về kênh quảng cáo, danh mục sản phẩm, cải thiện chuyển đổi và ưu tiên rà soát chiến dịch.

| Chiến dịch có số liệu | Chi phí quảng cáo | Doanh thu ghi nhận từ quảng cáo | Lượt chuyển đổi | ROAS | CPA |
|---:|---:|---:|---:|---:|---:|
| 146 | 5,63 tỷ VND | 11,83 tỷ VND | 26.265 | 2,10× | 214.279 VND |

## 2. Mục tiêu kinh doanh

- Xác định kênh quảng cáo và nhóm sản phẩm đáng thử nghiệm tăng chi phí có kiểm soát.
- Tìm hiểu vì sao doanh thu quý III không tăng tương xứng với lượt truy cập.
- Phân nhóm và ưu tiên rà soát chiến dịch theo hiệu quả, đồng thời tôn trọng mục tiêu ban đầu của từng chiến dịch.
- Ước tính tác động của việc tái phân bổ chi phí hiện có trước khi đề xuất ngân sách bổ sung.

## 3. Dữ liệu và chất lượng dữ liệu

Bộ dữ liệu học tập StyleViet gồm 150 chiến dịch mô phỏng, 35 trường dữ liệu, 4 kênh quảng cáo và 12 tháng khởi chạy trong năm 2024. Mỗi dòng đại diện cho một chiến dịch duy nhất.

- 146 chiến dịch có dữ liệu hiệu suất; 4 chiến dịch thiếu số liệu phân phối quảng cáo và doanh thu được loại khỏi các phép tính hiệu suất. Kết quả của chúng chưa xác định.
- 4 chiến dịch khác có chi phí nhưng không có lượt chuyển đổi. Giữ doanh thu và ROAS bằng 0; CPA và giá trị đơn hàng trung bình không xác định.
- Tính lại tỷ lệ từ các trường dữ liệu gốc; hiệu chỉnh 4 giá trị ROAS sai lệch ngoài ngưỡng làm tròn; kiểm tra thứ tự ngày, tính áp dụng của điểm chất lượng theo nền tảng và các bước trong funnel.
- Giữ lại các quan sát lớn để rà soát. Dữ liệu gồm cả chiến dịch đang hoạt động và tạm dừng; riêng nhóm đã hoàn tất đạt ROAS 1,94×.

CSV gốc và tài liệu hướng dẫn bên thứ ba không được đăng lại vì chưa xác minh quyền phân phối. PBIX chứa dữ liệu cấp chiến dịch đã xử lý để xem tương tác; không có hồ sơ cấp khách hàng.

## 4. Công cụ và phương pháp

| Công cụ | Vai trò |
|---|---|
| SQL Server | Chuẩn hóa kiểu dữ liệu, kiểm tra chất lượng, tổng hợp KPI, so sánh giai đoạn và xếp hạng chiến dịch |
| Python (Pandas, NumPy, pyodbc) | Kiểm tra nguồn, đối chiếu độc lập và tính toán kịch bản |
| Power BI Desktop, DAX | Bộ lọc tương tác, ma trận hành động, khoảng cách doanh thu đến mục tiêu và so sánh kịch bản |

1. **Kiểm tra dữ liệu:** [Python audit](audit.py) và [SQL audit](sql/02_data_quality_audit.sql) phân biệt dữ liệu thiếu với giá trị 0 quan sát được.
2. **So sánh nhóm chiến dịch:** [SQL mô tả](sql/04_descriptive_analysis.sql) theo tháng/quý khởi chạy, kênh, mục tiêu, sản phẩm và đối tượng nhắm tới. Kết quả toàn bộ chiến dịch thuộc nhóm theo ngày bắt đầu, không phải doanh thu phát sinh từng ngày.
3. **Chẩn đoán biến động:** [SQL chẩn đoán](sql/05_diagnostic_analysis.sql) và [Python decomposition](diagnose.py) tách tác động của thay đổi tỷ trọng chi phí (giữ ROAS quý II) khỏi thay đổi ROAS nội nhóm (theo tỷ trọng quý III). Không cộng tác động giữa các chiều phân nhóm vì chúng giải thích cùng một biến động tổng thể.
4. **Mô phỏng quyết định:** [Python scenario](scenario.py) giữ tổng chi phí không đổi. Bảng kịch bản không có quan hệ trực tiếp với bảng dữ liệu giúp thay đổi phân bổ đề xuất mà không làm thay đổi KPI lịch sử.

### Định nghĩa KPI

| KPI | Công thức tổng hợp |
|---|---|
| ROAS | Tổng doanh thu / Tổng chi phí quảng cáo |
| CTR | Tổng lượt nhấp / Tổng lượt hiển thị |
| CVR | Tổng lượt chuyển đổi / Tổng lượt nhấp |
| CPC | Tổng chi phí / Tổng lượt nhấp |
| CPA | Tổng chi phí / Tổng lượt chuyển đổi |

Mẫu số bằng 0 trả về giá trị trống. Khoảng cách doanh thu tới ROAS 3× là tổng các thiếu hụt dương ở cấp chiến dịch; đây là chỉ số ưu tiên rà soát, không phải doanh thu có thể thu hồi chắc chắn.

### Tái lập phân tích

Khi có quyền sử dụng nguồn dữ liệu, đặt StyleViet_2024_Campaign_Dataset.csv trong data/raw/. Sử dụng Python 3.11, pandas, numpy, pyodbc, ODBC Driver 17 for SQL Server và SQL Server xác thực Windows. Đặt biến môi trường STYLE_SQL theo tên instance rồi chạy python analysis.py. Quy trình chạy 6 script SQL bằng bảng cục bộ theo phiên và ghi kết quả CSV trên máy. PBIX có thể xem độc lập.

### Phân tích SQL

Ba đoạn truy vấn rút gọn dưới đây minh họa cách SQL Server hỗ trợ quyết định kinh doanh. Các truy vấn sử dụng bảng tạm `#clean` đã được tạo trong quy trình làm sạch. Xem đầy đủ tại [SQL mô tả](sql/04_descriptive_analysis.sql) và [SQL chẩn đoán](sql/05_diagnostic_analysis.sql).

<details>
<summary><b>01 · Hiệu quả theo kênh — nên phân bổ ngân sách vào đâu?</b></summary>

```sql
SELECT channel,
       COUNT(*) AS campaigns,
       SUM(spend_vnd) AS spend_vnd,
       SUM(revenue_vnd) AS revenue_vnd,
       1e0 * SUM(revenue_vnd) / NULLIF(SUM(spend_vnd), 0) AS ROAS
FROM #clean
GROUP BY channel;
```

**Insight:** Google Ads đạt ROAS 3,05× so với Facebook Ads 1,75×, trong khi Facebook chiếm 56,7% chi phí.

**Hành động:** Thử chuyển 5% chi phí Facebook sang Google; theo dõi ROAS biên, CPA và CVR.

</details>

<details>
<summary><b>02 · Hiệu quả chuyển đổi theo quý — vì sao quý III suy giảm?</b></summary>

```sql
SELECT quarter,
       1e0 * 100 * SUM(conversions) / NULLIF(SUM(clicks), 0) AS CVR,
       1e0 * SUM(spend_vnd) / NULLIF(SUM(clicks), 0) AS CPC,
       1e0 * SUM(spend_vnd) / NULLIF(SUM(conversions), 0) AS CPA,
       1e0 * SUM(revenue_vnd) / NULLIF(SUM(spend_vnd), 0) AS ROAS
FROM #clean
GROUP BY quarter
ORDER BY quarter;
```

**Insight:** CPC quý III giảm từ 1.717 xuống 1.280 VND, nhưng CVR giảm từ 0,611% xuống 0,375% và CPA tăng từ 281.125 lên 341.229 VND.

**Hành động:** Kiểm tra tracking sự kiện mua hàng và A/B test trang sản phẩm trên điện thoại; dữ liệu chưa chứng minh nguyên nhân suy giảm.

</details>

<details>
<summary><b>03 · Ma trận hiệu quả — nên rà soát chiến dịch nào?</b></summary>

```sql
SELECT *,
       CASE WHEN spend_vnd >= med THEN 'High' ELSE 'Low' END
       + ' spend / ' +
       CASE WHEN ROAS >= 3 THEN 'High' ELSE 'Low' END + ' ROAS' AS quadrant,
       3 * spend_vnd - revenue_vnd AS gap_vnd
INTO #matrix
FROM (
    SELECT *, PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY spend_vnd)
              OVER () AS med
    FROM #clean
) a;

SELECT * FROM #matrix ORDER BY gap_vnd DESC;
```

**Insight:** 60 chiến dịch chi phí cao, ROAS thấp chỉ đạt 0,99× với 3,33 tỷ VND chi phí. `gap_vnd` dương thể hiện phần thiếu hụt so với mục tiêu 3×.

**Hành động:** Ưu tiên rà soát nhóm này, xem xét mục tiêu chiến dịch và chuyển đổi hỗ trợ trước khi điều chỉnh ngân sách.

</details>

## 5. Dashboard Power BI

Mở [StyleViet.pbix](powerbi/StyleViet.pbix?raw=true) bằng Power BI Desktop; Ctrl+click sidebar để chuyển trang. Đơn vị tiền tệ VND; B là tỷ, M là triệu.

### 01 · Marketing Overview — Tổng quan marketing

So sánh doanh thu và chi phí theo tháng khởi chạy, phân tích ROAS theo kênh, nhóm sản phẩm và loại chiến dịch so với mục tiêu 3×.

![Marketing Overview](dashboard/overview-2024.png)

### 02 · Campaign & Audience Analysis — Phân tích chiến dịch và đối tượng

Đối chiếu quý II và quý III, theo dõi phễu từ hiển thị đến đơn hàng và mối liên hệ giữa chi phí với ROAS.

![Campaign & Audience Analysis](dashboard/audience-2024.png)

### 03 · Budget Optimization — Tối ưu phân bổ ngân sách

Bộ lọc kịch bản cập nhật doanh thu, ROAS và phân bổ đề xuất. Biểu đồ so sánh giữ đủ 3 kịch bản; ma trận hành động và bảng khoảng cách doanh thu hỗ trợ xác định chiến dịch cần kiểm tra trước.

![Budget Optimization](dashboard/budget-2024.png)

## 6. Phát hiện và ý nghĩa kinh doanh

| Nhóm chiến dịch khởi chạy | Clicks | Chuyển đổi | CTR | CVR | CPC (VND) | CPA (VND) | ROAS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2 | 708.158 | 4.326 | 2,54% | 0,611% | 1.717 | 281.125 | 1,51× |
| Q3 | 1.540.724 | 5.781 | 3,08% | 0,375% | 1.280 | 341.229 | 1,16× |
| Q4 | 1.059.803 | 11.708 | 3,33% | 1,105% | 1.200 | 108.658 | 4,62× |

**Insight 1 — Chi phí lượt nhấp giảm nhưng chi phí tạo đơn tăng.** Chi phí quý III tăng 62,2%, trong khi doanh thu tăng 24,2% so với quý II. Nhóm Performance đóng góp 611.794 trong số 832.566 lượt nhấp tăng thêm, nhưng CVR của nhóm này giảm từ 0,587% xuống 0,323%. CVR giảm mạnh hơn mức cải thiện CPC khiến CPA tăng.

**Insight 2 — Thay đổi cơ cấu kênh không giải thích toàn bộ sự suy giảm.** Theo phép phân rã, thay đổi tỷ trọng kênh với mức ROAS quý II đóng góp +0,093×; biến động ROAS nội nhóm đóng góp −0,447×. ROAS Facebook giảm từ 1,69× xuống 0,715×. Cần kiểm tra chất lượng traffic và trải nghiệm mua hàng, nhưng chưa thể khẳng định nguyên nhân.

**Insight 3 — Sản phẩm dẫn đầu về doanh thu và hiệu suất không giống nhau.** Shoes đạt 4,28× trên 12 chiến dịch; Dresses đóng góp 28,65% doanh thu với ROAS 3,05×. Accessories chỉ đạt 0,85×, CVR 0,538% so với 0,941% của Shoes.

## 7. Call to Action — Đề xuất hành động

Ưu tiên hai thử nghiệm độc lập: giữ nguyên trải nghiệm cửa hàng khi thay đổi kênh quảng cáo và giữ nguyên nguồn traffic khi thử nghiệm trang sản phẩm.

| Insight | Hành động đề xuất | Tác động kỳ vọng | KPI theo dõi |
|---|---|---|---|
| Google ROAS 3,05×; Facebook 1,75× | Thử chuyển 5% chi phí Facebook sang Google tại các thị trường tương đồng | Mô phỏng tăng 206,65 triệu VND ở quy mô năm; cần kiểm chứng | ROAS tổng, hiệu suất biên, CPA, CVR |
| CVR nhóm Performance giảm dù CTR tổng tăng | Kiểm tra tracking mua hàng; A/B test trang mobile phù hợp nội dung quảng cáo và hiển thị phí giao hàng sớm | Tăng số đơn trên mỗi lượt nhấp nếu ma sát trang là yếu tố đáng kể | Product-view-to-cart, checkout completion, CVR |
| Shoes dẫn đầu ROAS; Dresses dẫn đầu tỷ trọng doanh thu | Kiểm tra tồn kho theo size và biên lợi nhuận sau chi phí nhập hàng; thử nghiệm các bộ sưu tập với chi phí tương đương | Tăng doanh thu từ đơn hoàn tất, kiểm chứng sau hoàn trả | Contribution per click, tỷ lệ hoàn trả, hết hàng |
| Nhóm nhắm tới mọi giới tính 45+ có CVR 1,159%, chỉ từ 3 chiến dịch | Kiểm tra lại nhóm tuổi với sản phẩm, phạm vi giới tính và placement cố định | Xác định lợi thế có duy trì hay không | CVR, CPA, quy mô tệp |
| Retargeting đạt 5,98× trên 31 chiến dịch | Dùng nhóm đối chứng không tiếp xúc quảng cáo và giới hạn tần suất trước khi mở rộng | Đo doanh thu tăng thêm, tránh trả tiền cho đơn có thể phát sinh tự nhiên | Đơn tăng thêm, ROAS biên, frequency |

## 8. Mô phỏng tái phân bổ ngân sách

**Giả định:** Tổng chi phí quảng cáo giữ nguyên 5.628.037.998 VND. Tỷ lệ chuyển ngân sách chỉ tính trên chi phí Facebook; TikTok và Zalo giữ nguyên. Doanh thu ước tính bằng tổng chi phí đề xuất từng kênh nhân ROAS lịch sử của kênh đó.

| Kịch bản | Facebook → Google | Doanh thu ước tính | ROAS ước tính | Thay đổi doanh thu |
|---|---:|---:|---:|---:|
| Baseline · 0% | 0 | 11,832 tỷ | 2,102× | 0 |
| Conservative · 5% | 159,46 triệu | 12,038 tỷ | 2,139× | +206,65 triệu |
| Optimized · 10% | 318,91 triệu | 12,245 tỷ | 2,176× | +413,30 triệu |

Baseline tái hiện kết quả quan sát được; hai kịch bản còn lại là ước tính độ nhạy. **Chưa có mức tăng doanh thu thực tế nào được xác minh.** Ngay cả kịch bản 10% vẫn chưa đạt mục tiêu ROAS 3×; chỉ tái phân bổ ngân sách chưa đủ để thu hẹp khoảng cách theo các giả định này.

## 9. Ma trận hành động và kế hoạch triển khai

Ngưỡng phân nhóm sử dụng chi phí trung vị năm là 34.007.407,50 VND và ROAS mục tiêu 3×. Giá trị bằng ngưỡng được xếp vào nhóm cao.

| Spend / ROAS | Chiến dịch | ROAS | Hành động |
|---|---:|---:|---|
| High / High | 13 | 7,23× | Duy trì, thử tăng ngân sách từng bước |
| Low / High | 18 | 5,49× | Thử mở rộng trước khi tăng chi phí lớn |
| High / Low | 60 | 0,99× | Ưu tiên chẩn đoán nhóm đã chi 3,33 tỷ VND |
| Low / Low | 55 | 0,95× | Rà soát và cân nhắc tạm dừng sau khi kiểm tra mục tiêu |

1. **Tuần đầu:** đối chiếu đơn đã thanh toán với sự kiện purchase; kiểm tra chuyển đổi hỗ trợ của các chiến dịch Reach SV2024-042 và SV2024-119; rà soát riêng SV2024-072. Không dừng Awareness chỉ vì ROAS trực tiếp thấp.
2. **Thử nghiệm:** thống nhất cửa sổ ghi nhận chuyển đổi, mức tăng tối thiểu cần phát hiện và ngưỡng biên lợi nhuận. Bắt đầu với 5%, so sánh doanh thu tăng thêm với nhóm đối chứng, đánh giá biên lợi nhuận sau fulfillment và hoàn trả.
3. **Mở rộng có điều kiện:** cân nhắc 10% khi thử nghiệm chứng minh đóng góp tăng thêm mà CVR và CPA không xấu đi quá mức. Chuẩn bị hàng hóa trước quý IV (chiếm 49,72% doanh thu quan sát), đồng thời kiểm chứng nhu cầu trước khi mở rộng.

## 10. Giả định và giới hạn

- Bộ dữ liệu là mô phỏng; một năm nhóm chiến dịch theo thời điểm khởi chạy không đủ xác lập tính mùa vụ lặp lại hoặc hiệu suất tại thị trường US/EU.
- Conversions là đại diện cho đơn hàng, chưa xác định khách hàng mới. Nhãn targeting là nhóm được nhắm tới, không phải nhân khẩu học người mua đã xác minh.
- Doanh thu chưa trừ chi phí. ROAS 3× là mục tiêu quản lý, không phải ngưỡng hòa vốn mặc định; hòa vốn phụ thuộc biên lợi nhuận, hoàn trả, vận chuyển và vận hành.
- Không có dữ liệu sự kiện cấp phiên, đường dẫn ghi nhận chuyển đổi cá nhân hay phân nhóm thử nghiệm. Các kết quả thể hiện mối liên hệ và giả thuyết cần kiểm chứng.
- ROAS có thể suy giảm khi tăng chi phí. Mô hình không ước lượng bão hòa, tác động chéo giữa kênh hoặc hiệu suất giảm dần.
