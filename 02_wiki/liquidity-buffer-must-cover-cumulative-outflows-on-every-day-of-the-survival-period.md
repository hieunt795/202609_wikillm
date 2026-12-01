---
title: liquidity-buffer-must-cover-cumulative-outflows-on-every-day-of-the-survival-period
type: concept
tags: [liquidity-risk-management, liquidity-buffer, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
governs: [liquidity-cushion]
driven_by: [net-funding-gap]
part_of: [survival-period]
analogous: [liquidity-risk-limits-cap-cumulative-cash-flow-mismatches-in-normal-times-and-keep-available-liquidity-above-needs-in-stress]
related: [contingency-funding-plan, two-tier-liquidity-buffer-sets-total-size-by-the-one-month-need-and-composition-by-the-one-week-need]
---

Theo CEBS, trong bất kỳ khoảng nào được chọn làm [[survival-period]], [[liquidity-cushion|đệm thanh khoản]] phải giữ cho ngân hàng sống qua từng ngày của khoảng đó khi dòng tiền cộng dồn tăng dần (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 53, d.184). Đủ đệm ở ngày cuối kỳ là chưa đủ. Một đệm khớp với tổng thiếu hụt của cả tháng vẫn có thể hụt ở một ngày giữa tháng, nếu dòng ra dồn vào đầu kỳ còn dòng vào hoặc tài sản thanh lý được chỉ đến sau; đây là diễn giải của trang.

Phép thử tương ứng dựa trên [[net-funding-gap|khoảng thiếu hụt vốn ròng]] cộng dồn theo ngày: với mỗi ngày $t$ trong survival period, phần đệm dùng được tới ngày $t$ không nhỏ hơn thiếu hụt cộng dồn tới ngày đó. Cách viết bằng ký hiệu này là của trang; CEBS chỉ nêu yêu cầu bằng lời. Yêu cầu này cũng là lý do [[two-tier-liquidity-buffer-sets-total-size-by-the-one-month-need-and-composition-by-the-one-week-need|đệm hai tầng]] đặt tài sản gần tiền mặt ở tầng ngắn; mối nối này là nhận xét của trang.

Ngân hàng lập kế hoạch hành động để đưa tình hình về bình thường (regularise the situation) khi đệm rơi xuống dưới mức tối thiểu mà kịch bản căng thẳng đòi hỏi (cebs_liquidity_buffers, §2.3 Time horizons, đoạn 53, d.184). Kế hoạch này khác [[contingency-funding-plan|kế hoạch tài trợ dự phòng]]: nó xử lý việc đệm thấp hơn mức yêu cầu, không xử lý một cuộc khủng hoảng đang diễn ra; phân biệt này là nhận xét của trang. Basel đặt yêu cầu cùng loại qua hạn mức chênh lệch dòng tiền cộng dồn, ở trang [[liquidity-risk-limits-cap-cumulative-cash-flow-mismatches-in-normal-times-and-keep-available-liquidity-above-needs-in-stress]].
