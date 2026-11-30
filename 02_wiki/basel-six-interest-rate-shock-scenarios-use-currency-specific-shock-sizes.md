---
title: basel-six-interest-rate-shock-scenarios-use-currency-specific-shock-sizes
type: concept
tags: [basel, irrbb, interest-rate-shocks, calibration, eve, nii]
sources: [basel_irrbb_cd2026, basel_srp31, tt83_2025_sbv]
status: draft
last_updated: 2026-11-30
part_of: [basel-irrbb-principles]
has_part: [basel-short-rate-shock-decays-exponentially-with-tenor-and-rotation-shocks-combine-short-and-long-shocks, current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]
driven_by: [basel-shock-sizes-are-the-99-9th-percentile-of-six-month-rate-changes-over-2000-2023, basel-shock-sizes-are-floored-at-100-bp-capped-at-400-500-300-bp-and-rounded-to-25-bp]
drives: [basel-outlier-test-compares-maximum-delta-eve-under-six-shocks-with-15-percent-of-tier-1-capital, irrbb-internal-measurement-systems-compute-economic-value-and-earnings-under-four-scenario-types]
analogous: [tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent, supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital]
contrasts: [maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb]
---

Chương SRP31 trong [[basel-irrbb-principles|Basel Framework]] quy định sáu kịch bản sốc lãi suất để bắt rủi ro chênh lệch song song và phi song song cho EVE, và hai kịch bản cho NII (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, 31.94, d.612–624). Sáu kịch bản là tăng song song, giảm song song, dốc (lãi suất ngắn giảm, dài tăng), phẳng (ngắn tăng, dài giảm), tăng lãi suất ngắn và giảm lãi suất ngắn. Các kịch bản áp cho phơi nhiễm IRRBB ở mỗi đồng tiền mà ngân hàng có vị thế trọng yếu, và là loại kịch bản thứ ba mà [[irrbb-internal-measurement-systems-compute-economic-value-and-earnings-under-four-scenario-types|hệ thống đo lường nội bộ]] phải tính được. Sáu kịch bản cũng là cơ sở của [[basel-outlier-test-compares-maximum-delta-eve-under-six-shocks-with-15-percent-of-tier-1-capital|phép thử ngoại lệ 15% vốn cấp 1]]. Lời SRP31 hiện hành được lấy từ phần không đánh dấu sửa đổi của bản tham vấn Pillar 2 bổ sung năm 2026.

Để hợp với môi trường lãi suất khác nhau giữa các nước, cú sốc là mức tuyệt đối riêng cho từng đồng tiền, dẫn xuất từ chuỗi lãi suất các kỳ hạn từ tháng 1/2000 đến tháng 12/2023 (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, 31.94, d.612). Nước nào thấy giai đoạn 24 năm đó không hợp hoàn cảnh riêng có thể tính lại cú sốc cho đồng tiền nội địa trên dữ liệu khác (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, chú thích 8, d.650). Cách dẫn xuất gồm [[basel-shock-sizes-are-the-99-9th-percentile-of-six-month-rate-changes-over-2000-2023|phân vị 99,9 của thay đổi lãi suất 6 tháng]] và [[basel-shock-sizes-are-floored-at-100-bp-capped-at-400-500-300-bp-and-rounded-to-25-bp|sàn 100 bp, trần 400/500/300 bp, làm tròn 25 bp]]. Table 2 cho ba tham số $\bar{S}_{shocktype,c}$ (song song, ngắn hạn, dài hạn), đơn vị điểm cơ bản, cho 21 đồng tiền (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, Table 2, d.628–646):

| Đồng tiền | Song song | Ngắn hạn | Dài hạn |
|---|---|---|---|
| ARS, BRL, IDR, RUB, TRY | 400 | 500 | 300 |
| MXN | 400 | 500 | 200 |
| AUD | 350 | 425 | 300 |
| ZAR | 325 | 500 | 300 |
| INR | 325 | 475 | 225 |
| GBP | 275 | 425 | 250 |
| SEK | 275 | 425 | 200 |
| SAR | 275 | 375 | 250 |
| HKD | 225 | 375 | 200 |
| EUR | 225 | 350 | 200 |
| KRW | 225 | 350 | 225 |
| CNY | 225 | 300 | 150 |
| USD | 200 | 300 | 225 |
| CAD | 200 | 275 | 175 |
| SGD | 175 | 250 | 225 |
| CHF | 175 | 250 | 200 |
| JPY | 100 | 100 | 100 |

Bản SRP31 hiệu lực từ 15/12/2019 dùng dữ liệu 2000–2015 và có bảng khác ở 15 đồng tiền (basel_srp31, SRP31, 31.90 và Table 2, d.384–407). Bảng cũ, cách hai bảng khác nhau và việc Bảng 5 của TT83 khớp bảng cũ chứ không khớp bảng hiện hành nằm ở trang [[current-basel-shock-table-calibrated-on-2000-2023-differs-from-the-2019-table-for-most-currencies]]; mâu thuẫn về tham số dài hạn của IDR giữa Basel và TT83 được đánh dấu ở trang đó.

Ủy ban Basel thừa nhận cỡ cú sốc của từng đồng tiền cần phản ánh kịp thời điều kiện địa phương, vì vậy sẽ rà soát lại việc hiệu chỉnh, ví dụ mỗi năm năm (basel_irrbb_cd2026, SRP31, The standardised interest rate shock scenarios, 31.97, d.684). Cơ quan giám sát quốc gia được tuỳ ý đặt sàn cho lãi suất sau sốc trong sáu kịch bản, miễn sàn không lớn hơn 0. EU dùng một [[maturity-dependent-linear-rate-floor-bounds-post-shock-yield-curves-under-irrbb|sàn tuyến tính theo kỳ hạn]] cụ thể, còn SRP31 chỉ đặt trần cho sàn. Sáu kịch bản trùng tên với sáu kịch bản của [[supervisory-outlier-test-applies-six-interest-rate-shock-scenarios-against-tier-one-capital|phép thử ngoại lệ của EU]]. Công thức biến ba tham số thành đường cong sau sốc nằm ở trang [[basel-short-rate-shock-decays-exponentially-with-tenor-and-rotation-shocks-combine-short-and-long-shocks]]. [[tt83-shock-sizes-come-from-a-currency-table-or-a-16-year-average-rate-scaled-by-60-85-and-40-percent|TT83]] cho ngân hàng Việt Nam một bảng tham số và hai cách tự tính.
