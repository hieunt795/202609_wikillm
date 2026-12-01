---
title: two-tier-liquidity-buffer-sets-total-size-by-the-one-month-need-and-composition-by-the-one-week-need
type: concept
tags: [liquidity-risk-management, liquidity-buffer, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
governs: [liquidity-cushion]
driven_by: [liquidity-stress-horizon-splits-into-an-acute-phase-of-one-to-two-weeks-and-a-persistent-phase-of-one-to-two-months, survival-period]
related: [liquidity-buffer-must-cover-cumulative-outflows-on-every-day-of-the-survival-period]
---

CEBS xây [[liquidity-cushion|đệm thanh khoản]] thành hai tầng theo hai khoảng thời gian, nhưng việc chia tầng không đổi tổng quy mô đệm (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 50, d.176). Tổng quy mô chỉ do tổng nhu cầu dự kiến trong khoảng dài hơn quyết định. Guideline 3 đặt khoảng này tối thiểu một tháng, tức [[survival-period]] (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 50, d.176; Guidelines, Guideline 3, d.42).

Việc chia tầng quyết định thành phần. Nó bảo đảm đệm gồm những tài sản chuyển thành tiền được (liquidated) dưới căng thẳng giả định trong từng khoảng con (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 50, d.176). Tầng ngắn, tối thiểu một tuần, chỉ nhận tài sản rất gần tiền mặt. Phần còn lại của khoảng nhận được các nguồn khác, theo đúng nhịp nhu cầu thanh khoản tăng dần dự kiến trong toàn survival period (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 50, d.176). Tầng ngắn phản ánh yêu cầu độ tin cậy cao hơn (higher degree of confidence) trong khoảng rất ngắn (very short term) (cebs_liquidity_buffers, Guidelines, Guideline 3, d.42).

Quy mô tương đối của hai tầng quyết định lượng đệm giữ ở từng dạng tài sản, với từng mức thanh khoản (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 50, d.176). Yêu cầu của mỗi tầng phản ánh mức căng thẳng thanh khoản mà kịch bản giả định cho khoảng con tương ứng (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 51, d.180). Thành phần và quy mô tương đối của đệm qua hai khoảng phản ánh nhu cầu thanh khoản dự phóng theo các giả định đã chọn (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 52, d.182).

Hai khoảng con lấy từ [[liquidity-stress-horizon-splits-into-an-acute-phase-of-one-to-two-weeks-and-a-persistent-phase-of-one-to-two-months|cách chia pha cấp tính và pha dai dẳng]]. Ví dụ minh hoạ, không có trong nguồn: nếu dòng ra ròng cộng dồn là 30 trong tuần đầu và 100 sau một tháng, tổng đệm là 100, trong đó ít nhất 30 là tài sản gần tiền mặt. Yêu cầu đệm đủ cho từng ngày, không chỉ cho điểm cuối mỗi tầng, nằm ở trang [[liquidity-buffer-must-cover-cumulative-outflows-on-every-day-of-the-survival-period]].
