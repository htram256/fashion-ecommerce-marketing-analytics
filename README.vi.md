[English](README.md) | **Tiếng Việt**

# StyleViet | Phân tích hiệu quả Marketing thương mại điện tử thời trang

![SQL Server](https://img.shields.io/badge/SQL%20Server-CC2927?style=for-the-badge) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white) ![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black) ![DAX](https://img.shields.io/badge/DAX-7C3AED?style=for-the-badge)

Phân tích quảng cáo năm 2024 của StyleViet: kết quả kinh doanh, biến động hiệu quả trong quý III và phương án thử nghiệm phân bổ lại ngân sách.

[Tải Power BI](powerbi/StyleViet.pbix?raw=true) · [SQL](sql/) · [Python](analysis.py) · [Nguồn dữ liệu](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/)

## Mục lục

- [Tổng quan dự án](#tổng-quan-dự-án)
- [Dữ liệu và phương pháp](#dữ-liệu-và-phương-pháp)
- [Tổng quan hiệu quả](#1-tổng-quan-hiệu-quả)
- [Phân tích chiến dịch](#2-phân-tích-chiến-dịch)
- [Tối ưu ngân sách](#3-tối-ưu-ngân-sách)

## Tổng quan dự án

| Chi phí quảng cáo | Doanh thu từ quảng cáo | ROAS | Chuyển đổi | CPA |
|---:|---:|---:|---:|---:|
| 5,63 tỷ VND | 11,83 tỷ VND | 2,10× | 26.265 | 214.279 VND |

Dashboard trả lời ba câu hỏi: **Kết quả thế nào? Vì sao hiệu quả thay đổi? Nên làm gì tiếp theo?**

## Dữ liệu và phương pháp

**Nguồn:** [StyleViet 2024 – The Future Analyst](https://madzynguyen.com/marketing-campaign-analysis-guidebook-pt-1/). Bộ dữ liệu case study gồm 150 chiến dịch, 35 trường dữ liệu và 4 kênh quảng cáo; 146 chiến dịch có số liệu hiệu suất.

- **SQL Server:** làm sạch dữ liệu, tổng hợp KPI, so sánh theo quý và xếp hạng chiến dịch.
- **Python:** kiểm tra chất lượng, đối chiếu số liệu, phân rã ROAS và mô phỏng ngân sách.
- **Power BI / DAX:** ba trang dashboard tương tác bằng tiếng Việt, có bộ lọc và lựa chọn kịch bản.

ROAS = tổng doanh thu từ quảng cáo / tổng chi phí quảng cáo. Tháng và quý được xác định theo thời điểm khởi chạy chiến dịch, không phải ngày phát sinh doanh thu. Loại 4 bản ghi thiếu số liệu hiệu suất, giữ các chiến dịch có số chuyển đổi bằng 0.

## 1. Tổng quan hiệu quả

![Tổng quan hiệu quả](dashboard/overview-2024.png)

**Kết quả:** ROAS cả năm đạt **2,10×**, chưa đạt mục tiêu 3×. Chỉ quý IV vượt mục tiêu, với ROAS 4,62×.

- Google Ads đạt ROAS 3,05× so với Facebook Ads 1,75×.
- Giày (4,28×) và váy (3,05×) hiệu quả hơn phụ kiện (0,85×).
- Retargeting đạt ROAS 5,98×, cao hơn Performance 1,72× và Awareness 0,43×.

**Đề xuất:** Rà soát cơ cấu chi phí quý III trước khi tăng tổng ngân sách. Ưu tiên thử nghiệm các nhóm sản phẩm tốt sau khi kiểm tra biên lợi nhuận, tỷ lệ hoàn hàng và tồn kho.

## 2. Phân tích chiến dịch

![Phân tích chiến dịch](dashboard/audience-2024.png)

**Vì sao ROAS quý III giảm?** Chi phí tăng 62% so với quý II, nhưng doanh thu chỉ tăng 24%. ROAS giảm từ 1,51× xuống 1,16×.

| Loại chiến dịch | Tỷ trọng chi Q2 | Tỷ trọng chi Q3 | ROAS Q2 | ROAS Q3 |
|---|---:|---:|---:|---:|
| Awareness | 26,1% | 46,1% | 0,56× | 0,30× |
| Performance | 56,5% | 46,2% | 1,28× | 1,51× |
| Retargeting | 17,4% | 7,6% | 3,67× | 4,22× |

Ngân sách Awareness tăng từ 317 lên 910 triệu VND, trong khi tỷ trọng Retargeting — nhóm có ROAS cao — giảm. Phân rã số học theo loại chiến dịch cho thấy thay đổi cơ cấu đóng góp **−0,378×**, thay đổi hiệu quả nội nhóm đóng góp **+0,025×**. Đây là kết quả mô tả, không chứng minh quan hệ nhân quả.

**Đề xuất:** Rà soát mục tiêu độ phủ Awareness, thử điều chỉnh tỷ trọng chi phí và kiểm tra tracking chuyển đổi, CVR trước khi mở rộng ngân sách.

## 3. Tối ưu ngân sách

![Tối ưu ngân sách (kịch bản 10 điểm)](dashboard/budget-2024.png)

**Nên thử gì?** Chuyển 5 hoặc 10 điểm phần trăm tổng chi từ Awareness sang Retargeting, giữ nguyên tổng ngân sách và ngân sách Performance.

| Kịch bản | Ngân sách chuyển | Doanh thu ước tính | ROAS ước tính | Doanh thu tăng ước tính |
|---|---:|---:|---:|---:|
| Hiện tại | 0 | 11,83 tỷ | 2,10× | — |
| Chuyển 5 điểm | 281,4 triệu | 13,39 tỷ | 2,38× | +1,56 tỷ |
| Chuyển 10 điểm | 562,8 triệu | 14,96 tỷ | 2,66× | +3,13 tỷ |

*Đơn vị tiền tệ: VND.*

Dashboard cũng tách các chiến dịch chi phí cao có ROAS dưới 3× thành hai nhóm: chuyển đổi và độ phủ (Reach), để rà soát theo mục tiêu.

**Đề xuất:** Thử trước mức 5 điểm; theo dõi ROAS, CVR, tần suất và số khách mới tiếp cận hàng tuần trước khi cân nhắc mức 10 điểm. Đánh giá chiến dịch Reach theo mục tiêu độ phủ, không chỉ theo ROAS.

Kịch bản giả định ROAS lịch sử của mỗi loại chiến dịch không đổi. Tệp Retargeting có hạn nên hiệu quả thực tế có thể thấp hơn; cả mức 10 điểm vẫn chưa đạt 3×. Chỉ số theo tuần và khách tiếp cận mới cần thêm dữ liệu.
