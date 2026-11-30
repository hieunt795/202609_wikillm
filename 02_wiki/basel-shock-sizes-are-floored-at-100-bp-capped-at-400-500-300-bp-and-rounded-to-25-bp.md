---
title: basel-shock-sizes-are-floored-at-100-bp-capped-at-400-500-300-bp-and-rounded-to-25-bp
type: concept
tags: [basel, irrbb, interest-rate-shocks, calibration, national-discretion, formula]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
driven_by: [basel-shock-sizes-are-the-99-9th-percentile-of-six-month-rate-changes-over-2000-2023]
analogous: [tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent, maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb]
related: [current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies, irrbb-model-validation-assesses-shock-floors-discount-curves-option-scenarios-overlays-and-recalibration-needs]
drives: [basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]
---

Theo SRP98 hiện hành, cỡ cú sốc thô $S_{i,c}$ tính từ [[basel-shock-sizes-are-the-99-9th-percentile-of-six-month-rate-changes-over-2000-2023|phân vị 99,9 của thay đổi lãi suất 6 tháng]] bị chặn dưới ở 100 bp và chặn trên ở 400 bp cho cú sốc song song, 500 bp cho cú sốc ngắn hạn và 300 bp cho cú sốc dài hạn, rồi làm tròn tới bội số gần nhất của 25 bp (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.71–98.72, d.1310–1316). BCBS nêu hai lý do cho sàn và trần: bảo đảm mức thận trọng tối thiểu và giữ sân chơi bình đẳng giữa các nước. Bước 5 viết thành công thức:

$$\bar{S}_{i,c} = \max\left\{100,\ \min\left\{S_{i,c},\ \bar{C}_i\right\}\right\}, \qquad \bar{C}_i = \{400, 500, 300\}$$

với $i$ lần lượt là song song, ngắn hạn và dài hạn. Bước 6 làm tròn kết quả, và các con số cuối cùng là Table 2 của SRP31 ở trang [[basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes]].

Sàn 100 bp nghĩa là không đồng tiền nào có cú sốc dưới 100 bp, kể cả khi lịch sử lãi suất của nó ít biến động; JPY nằm ở sàn cho cả ba loại sốc. Trần làm mọi đồng tiền biến động mạnh có cùng cỡ cú sốc: năm đồng tiền ARS, BRL, IDR, RUB, TRY đều ở 400/500/300 bp, bằng đúng trần ở cả ba loại (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, Table 2, d.632–646). Trong bảng hiệu chỉnh năm 2019, tám đồng tiền ở mức 400/500/300 bp, theo trang [[current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]]. [[tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent|TT83]] cũng dùng đúng sàn 100 bp và các trần 400, 500, 300 bp cho cách tự tính của nó.

Mỗi nước được nới theo hướng thận trọng hơn (basel_irrbb_cd2026, SRP98, Derivation of the interest rate shocks, 98.73, d.1318–1320). Cơ quan giám sát có thể đặt sàn cao hơn hoặc trần cao hơn cho đồng tiền nội địa trong kịch bản sốc địa phương. Họ cũng có thể đặt một cận dưới bằng 0 hoặc âm cho lãi suất sau sốc của sáu kịch bản $j$:

$$\bar{R}_{j,c}(t_k) = \max\left(\bar{R}_{0,c}(t_k) + \Delta\bar{S}_{j,c}(t_k),\ \text{cận dưới bằng 0 hoặc âm}\right)$$

SRP31 nói cùng ý theo cách khác: sàn cho lãi suất sau sốc, nếu có, không được lớn hơn 0 (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, 31.97, d.684). EU dùng một dạng cụ thể của cận dưới này, sàn tuyến tính theo kỳ hạn ở trang [[maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb]]. Bản tham vấn năm 2026 đề xuất đưa lý do áp sàn vào danh sách điểm phải [[irrbb-model-validation-assesses-shock-floors-discount-curves-option-scenarios-overlays-and-recalibration-needs|kiểm định]], vì sàn hạn chế tác động của kịch bản lãi suất giảm.
