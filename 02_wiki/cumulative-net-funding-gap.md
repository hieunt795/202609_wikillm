---
title: cumulative-net-funding-gap
type: concept
tags: [liquidity-risk-management, cash-flow-projection, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands]
driven_by: [net-funding-gap]
drives: [liquidity-buffer-must-cover-cumulative-outflows-on-every-day-of-the-survival-period]
related: [counterbalancing-capacity-template-splits-liquid-assets-by-rating-with-average-haircuts]
analogous: [liquidity-risk-limits-cap-cumulative-cash-flow-mismatches-in-normal-times-and-keep-available-liquidity-above-needs-in-stress]
---

Cumulative net funding gap (khoảng thiếu hụt vốn ròng cộng dồn) là tổng [[net-funding-gap|khoảng thiếu hụt vốn ròng]] của các nhóm kỳ hạn từ đầu khoảng dự phóng tới nhóm đang xét. CEBS yêu cầu ngân hàng dựng một góc nhìn cộng dồn theo thời gian của dòng vào, dòng ra và năng lực đối ứng thanh khoản, để tính phần chuyển (carryover) từ kỳ này sang kỳ sau và thấy cân đối tổng thể giữa dòng tiền với năng lực đối ứng qua thời gian (cebs_liquidity_buffers, Annex 1, đoạn 3, d.266). Viết theo ký hiệu của trang, với $b$ là nhóm kỳ hạn:

$$\text{Cumulative gap}_k = \sum_{b=1}^{k} \left( \text{Inflows}_b - \text{Outflows}_b \right)$$

Cả hai bảng mẫu của CEBS đều có dòng này. Bảng ba tháng ghi "Cumulated Funding Gap" ngay dưới "Net Funding Gap" (cebs_liquidity_buffers, Annex 1, Bảng 1, d.282–283). Bảng sáu tháng ghi dòng 4.0 "Cumulated Net Funding Gap", và đặt đối diện dòng 6.0 "Cumulated counterbalancing capacity" (cebs_liquidity_buffers, Annex 1, Bảng 2, d.333, d.346). Dòng 5.0 năng lực đối ứng của từng nhóm thì không cộng dồn: nếu toàn bộ năng lực đối ứng thanh lý được ngay trong tuần đầu, dòng 5.0 bằng 0 ở mọi nhóm sau (cebs_liquidity_buffers, Annex 1, Bảng 2, chú thích \*\*, d.350). Cách bố trí này cho phép so khoảng thiếu cộng dồn với năng lực đối ứng cộng dồn tại mỗi mốc; đây là cách đọc của trang.

CEBS đặt hai giới hạn cho carryover. Carryover phải hợp lý và thận trọng khi có thể. Ngân hàng tránh carryover từ các kỳ khá xa hoặc với quy mô lớn, vì chúng làm tăng bất định và do đó tăng rủi ro (cebs_liquidity_buffers, Annex 1, đoạn 3, d.266). Một phần dư ở nhóm sáu tháng không bù được thiếu hụt ở nhóm một tuần, vì tiền chưa về đúng lúc cần; ví dụ này là của trang.

Góc nhìn cộng dồn là cơ sở của yêu cầu [[liquidity-buffer-must-cover-cumulative-outflows-on-every-day-of-the-survival-period|đệm đủ cho từng ngày khi dòng tiền cộng dồn]]. Basel đặt hạn mức trực tiếp lên chênh lệch dòng tiền cộng dồn, ở trang [[liquidity-risk-limits-cap-cumulative-cash-flow-mismatches-in-normal-times-and-keep-available-liquidity-above-needs-in-stress]]. Cơ cấu chi tiết của dòng năng lực đối ứng nằm ở trang [[counterbalancing-capacity-template-splits-liquid-assets-by-rating-with-average-haircuts]]. Các nhóm kỳ hạn dùng để cộng dồn được định ở trang [[liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands]].
