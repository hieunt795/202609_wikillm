---
title: total-net-cash-outflows
type: concept
tags: [lcr, basel-iii, liquidity-regulation]
sources: [basel_lcr, tt50_2026_sbv]
status: draft
last_updated: 2026-12-08
reviewed: 2026-11-14
reviewed_by: model
part_of: [liquidity-coverage-ratio-lcr]
has_part: [total-expected-cash-outflows, total-expected-cash-inflows, the-75-percent-inflow-cap-forces-an-hqla-stock-of-at-least-25-percent-of-outflows]
governs: [high-quality-liquid-assets-hqla, liquidity-transfer-restrictions-exclude-trapped-surplus-hqla-from-the-consolidated-lcr]
governed_by: [lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days, consolidated-lcr-applies-home-parameters-except-host-rules-for-retail-and-small-business-deposits]
related: [lcr-net-outflows-weight-liabilities-by-run-off-rates-and-receivables-by-inflow-rates-under-a-75-percent-cap, circular-50-2026-tt-nhnn-prudential-limits-and-ratios, tt50-and-basel-share-the-lcr-formula-30-day-horizon-and-75-percent-inflow-cap]
---

Tổng dòng tiền ra ròng (total net cash outflows) là mẫu số của [[liquidity-coverage-ratio-lcr|LCR]]: lượng tiền ròng ngân hàng phải chi trong 30 ngày lịch tiếp theo, tính theo các tham số của kịch bản căng thẳng do chuẩn mực quy định (basel_lcr, LCR20, 20.4, d.96–103).

Chuẩn mực định nghĩa nó là [[total-expected-cash-outflows|tổng dòng ra dự kiến]] trừ [[total-expected-cash-inflows|tổng dòng vào dự kiến]] trong kịch bản, với dòng vào bị chặn ở 75% dòng ra (basel_lcr, LCR40, Definition of total net cash outflows, 40.1, d.784–786):

$$\text{Tổng dòng tiền ra ròng} = \text{Tổng dòng ra dự kiến} - \min\left(\text{Tổng dòng vào dự kiến},\ 75\% \times \text{Tổng dòng ra dự kiến}\right)$$

Ngân hàng không được tính trùng một khoản ở cả tử số và mẫu số của LCR: tài sản đã nằm trong kho HQLA thì dòng tiền vào gắn với nó không được tính làm dòng vào (basel_lcr, LCR40, Definition of total net cash outflows, 40.4, d.794).

Con số này là kết quả áp các tham số của [[lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days|kịch bản gộp cú sốc riêng và cú sốc toàn thị trường]] (basel_lcr, LCR20, 20.4, d.96–103). Chân trời tính toán cố định ở 30 ngày lịch kể từ ngày tính (basel_lcr, LCR20, 20.5, d.105). Kho [[high-quality-liquid-assets-hqla|HQLA]] ngoài thời kỳ căng thẳng ít nhất bằng con số này (basel_lcr, LCR20, 20.5, d.105).

Tổng dòng tiền ra ròng cũng được tính riêng cho từng pháp nhân trong tập đoàn. Con số của từng pháp nhân là giới hạn cho phần HQLA chịu hạn chế chuyển thanh khoản được đưa vào LCR hợp nhất, theo quy tắc ở trang [[liquidity-transfer-restrictions-exclude-trapped-surplus-hqla-from-the-consolidated-lcr]] (basel_lcr, LCR10, Treatment of liquidity transfer restrictions, 10.7, d.54). Một số tham số của mẫu số thuộc quyền quyết định của từng quốc gia. Vì vậy [[consolidated-lcr-applies-home-parameters-except-host-rules-for-retail-and-small-business-deposits|tập đoàn xuyên biên giới phải chọn tham số quốc gia, khu vực nhà hay quốc gia, khu vực sở tại]] cho từng loại dòng tiền (basel_lcr, LCR10, Differences in home / host liquidity requirements, 10.4, d.40). Lý do của trần 75% nằm ở trang [[the-75-percent-inflow-cap-forces-an-hqla-stock-of-at-least-25-percent-of-outflows]]. Các tỷ lệ của từng nhóm dòng ra và dòng vào được tổng hợp ở trang [[lcr-net-outflows-weight-liabilities-by-run-off-rates-and-receivables-by-inflow-rates-under-a-75-percent-cap]].

Điều 21 của [[circular-50-2026-tt-nhnn-prudential-limits-and-ratios|TT50]] định nghĩa mẫu số LCR ở Việt Nam bằng cùng công thức: tổng dòng ra trừ phần nhỏ hơn giữa tổng dòng vào và 75% tổng dòng ra (tt50_2026_sbv, Điều 21, khoản 2, d.703–711). Dòng ra là số dư nghĩa vụ nợ và cam kết ngoại bảng nhân hệ số rút tiền, dòng vào là số dư tài sản và cam kết ngoại bảng nhân hệ số thu tiền (tt50_2026_sbv, Điều 21, khoản 2a và 2b, d.709–711). Từng điểm trùng khớp giữa hai khung nằm ở trang [[tt50-and-basel-share-the-lcr-formula-30-day-horizon-and-75-percent-inflow-cap]].
