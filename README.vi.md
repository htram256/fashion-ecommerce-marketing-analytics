# StyleViet | Phân tích hiệu quả Marketing thương mại điện tử thời trang

[English](README.md) | **Tiếng Việt**

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

Phân tích hiệu quả quảng cáo của StyleViet trong năm 2024, tập trung vào hiệu quả từng kênh, chuyển đổi và phân bổ ngân sách.

[Tải Power BI](powerbi/StyleViet.pbix?raw=true) · [SQL](sql/) · [Python](analysis.py) · [Nguồn dữ liệu](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/)

## Mục lục

- [Tổng quan dự án](#tổng-quan-dự-án)
- [Dữ liệu và phương pháp](#dữ-liệu-và-phương-pháp)
- [Marketing Overview](#1-marketing-overview)
- [Campaign & Audience Analysis](#2-campaign--audience-analysis)
- [Budget Optimization](#3-budget-optimization)

## Tổng quan dự án

| Chi phí quảng cáo | Doanh thu từ quảng cáo | ROAS | Chuyển đổi | CPA |
|---:|---:|---:|---:|---:|
| 5,63 tỷ VND | 11,83 tỷ VND | 2,10× | 26.265 | 214.279 VND |

**Câu hỏi kinh doanh**

- Kênh quảng cáo và danh mục sản phẩm nào hiệu quả nhất?
- Vì sao chi phí quý III tăng nhanh hơn doanh thu?
- Nên tái phân bổ ngân sách hiện có như thế nào?

## Dữ liệu và phương pháp

**Nguồn:** [StyleViet 2024 – The Future Analyst](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/). Bộ dữ liệu case study được xây dựng dựa trên benchmark ngành thời trang thương mại điện tử Việt Nam, gồm 150 chiến dịch, 35 trường dữ liệu, 4 kênh và 12 tháng khởi chạy.

- 146 chiến dịch có dữ liệu hiệu suất; loại 4 chiến dịch thiếu số liệu, giữ 4 chiến dịch có chi phí nhưng không phát sinh chuyển đổi.
- Tính lại KPI từ dữ liệu gốc, hiệu chỉnh 4 sai lệch ROAS và kiểm tra ngày tháng, funnel, các trường đặc thù từng nền tảng.
- **SQL Server:** làm sạch, tổng hợp KPI, so sánh giai đoạn và xếp hạng chiến dịch.
- **Python:** kiểm tra, đối chiếu dữ liệu, phân rã biến động và tính toán kịch bản ngân sách.
- **Power BI & DAX:** ba dashboard tương tác với bộ lọc, ma trận hiệu quả và mô phỏng ngân sách.

ROAS = doanh thu / chi phí; CTR = clicks / impressions; CVR = chuyển đổi / clicks; CPC = chi phí / clicks; CPA = chi phí / chuyển đổi. KPIs được tính từ tổng số liệu; chiến dịch được nhóm theo ngày khởi chạy.

## 1. Marketing Overview

![Marketing Overview](dashboard/overview-2024.png)

**Insight**

- Google Ads đạt **3,05× ROAS**, trong khi Facebook chiếm **56,7% chi phí** nhưng chỉ đạt **1,75×**.
- Quý IV đóng góp **49,72% doanh thu cả năm**, ROAS đạt 4,62×.
- Giày đạt ROAS 4,28×; váy đóng góp 28,65% doanh thu với ROAS 3,05×. Phụ kiện chỉ đạt 0,85×.

**Đề xuất hành động**

- Thử chuyển một phần ngân sách Facebook sang Google, theo dõi ROAS tổng, ROAS biên và CPA.
- Ưu tiên thử nghiệm nhóm giày và váy sau khi kiểm tra tồn kho size, biên lợi nhuận và tỷ lệ hoàn hàng. Chuẩn bị hàng hóa cho giai đoạn cao điểm, đồng thời kiểm chứng tính mùa vụ ở các năm tiếp theo.

## 2. Campaign & Audience Analysis

![Campaign & Audience Analysis](dashboard/audience-2024.png)

| Quý | Clicks | Chuyển đổi | CTR | CVR | CPC (VND) | CPA (VND) | ROAS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2 | 708.158 | 4.326 | 2,54% | 0,611% | 1.717 | 281.125 | 1,51× |
| Q3 | 1.540.724 | 5.781 | 3,08% | 0,375% | 1.280 | 341.229 | 1,16× |
| Q4 | 1.059.803 | 11.708 | 3,33% | 1,105% | 1.200 | 108.658 | 4,62× |

**Insight**

- Quý III chi phí tăng 62,2% so với quý II, nhưng doanh thu chỉ tăng 24,2%. CPC giảm nhưng CVR thấp hơn khiến CPA tăng.
- Thay đổi tỷ trọng kênh đóng góp +0,093× ROAS, trong khi hiệu quả nội kênh giảm 0,447×. ROAS Facebook giảm từ 1,69× xuống 0,715×.
- Retargeting đạt ROAS 5,98× trên 31 chiến dịch. Nhóm 45+ tất cả giới tính có CVR 1,159% nhưng chỉ gồm ba chiến dịch.

**Đề xuất hành động**

- Đối chiếu tracking đơn hàng; A/B test trang sản phẩm trên điện thoại và cách hiển thị phí giao hàng. Theo dõi add-to-cart, hoàn tất thanh toán, CVR và CPA so với nhóm đối chứng. Dữ liệu cấp chiến dịch chưa đủ xác định nguyên nhân CVR giảm.
- Kiểm tra doanh thu tăng thêm và giới hạn tần suất trước khi mở rộng retargeting; thử lại nhóm tuổi 45+ với điều kiện tương đồng.

## 3. Budget Optimization

![Budget Optimization](dashboard/budget-2024.png)

Giữ tổng chi phí quảng cáo ở mức 5,628 tỷ VND, chuyển một tỷ lệ chi phí của Facebook sang Google, không đổi ngân sách TikTok và Zalo. Doanh thu ước tính dựa trên ROAS lịch sử từng kênh.

| Kịch bản | Facebook → Google | Doanh thu ước tính | ROAS ước tính | Thay đổi doanh thu |
|---|---:|---:|---:|---:|
| Baseline (0%) | 0 | 11,832 tỷ | 2,102× | 0 |
| Conservative (5%) | 159,46 triệu | 12,038 tỷ | 2,139× | +206,65 triệu |
| Optimized (10%) | 318,91 triệu | 12,245 tỷ | 2,176× | +413,30 triệu |

**Ma trận hiệu quả chiến dịch** (chi phí trung vị 34,01 triệu VND; mục tiêu ROAS 3×)

| Chi phí / ROAS | Chiến dịch | ROAS | Hướng xử lý |
|---|---:|---:|---|
| Cao / Cao | 13 | 7,23× | Duy trì và tăng dần |
| Thấp / Cao | 18 | 5,49× | Thử tăng ngân sách |
| Cao / Thấp | 60 | 0,99× | Ưu tiên rà soát 3,33 tỷ VND chi phí |
| Thấp / Thấp | 55 | 0,95× | Xem xét mục tiêu trước khi dừng |

**Đề xuất hành động**

- Bắt đầu với kịch bản 5%, đo lường doanh thu và đóng góp tăng thêm so với nhóm đối chứng. Chỉ cân nhắc 10% khi kết quả thử nghiệm ủng hộ việc mở rộng.
- Rà soát nhóm chi phí cao, ROAS thấp trước; kiểm tra chuyển đổi hỗ trợ trước khi cắt ngân sách nhận diện thương hiệu.
- Chỉ tái phân bổ ngân sách chưa đủ đạt ROAS 3×; cần đồng thời cải thiện hiệu quả chuyển đổi.

Các kịch bản là ước tính với giả định ROAS từng kênh ổn định, chưa phải doanh thu tăng thêm đã đạt được. ROAS phản ánh doanh thu trước chi phí vận hành; cần xét biên lợi nhuận, giao hàng và hoàn trả khi quyết định.
