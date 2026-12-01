---
title: liquidity-buffer-size-is-set-by-stress-severity-survival-period-and-asset-characteristics
type: concept
tags: [liquidity-risk-management, liquidity-buffer, stress-testing, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [cebs-guidelines-on-liquidity-buffers-and-survival-periods]
governs: [liquidity-cushion]
driven_by: [liquidity-stress-testing, survival-period, liquidity-risk-tolerance]
contrasts: [intraday-liquidity]
---

Theo CEBS, quy mô và thành phần của [[liquidity-cushion|đệm thanh khoản]] được xác định trên ba chiều: mức độ nặng và đặc điểm của kịch bản căng thẳng, độ dài khoảng thời gian chọn làm [[survival-period]], và đặc điểm của tài sản trong đệm (cebs_liquidity_buffers, Executive summary, đoạn 5, d.20; §1.2 Liquidity buffers, đoạn 38, d.136). Suy luận, nguồn không nói thẳng: hai chiều đầu quyết định tổng quy mô, vì đệm được định cỡ theo khoảng thiếu hụt vốn khi căng thẳng trong các tầng thời gian của survival period (cebs_liquidity_buffers, §1.2 Liquidity buffers, đoạn 37, d.130). Chiều thứ ba quyết định đệm gồm những tài sản nào. [[cebs-guidelines-on-liquidity-buffers-and-survival-periods|Hướng dẫn của CEBS]] dành §2 cho hai chiều đầu và §3 cho chiều thứ ba (cebs_liquidity_buffers, §1.2 Liquidity buffers, đoạn 38, d.136).

Khung của CEBS suy ra mức tổng và cơ cấu tương đối của đệm từ [[liquidity-stress-testing|stress test]] chạy trên chân trời dài. Sau đó ngân hàng đọc tác động ngắn hạn của phép thử ở hai tầng: ít nhất tuần đầu và ít nhất tháng đầu (cebs_liquidity_buffers, Executive summary, đoạn 6, d.22). CEBS không đặt sẵn tham số cho stress test, vì một bộ tham số dùng chung có thể bỏ sót rủi ro riêng của từng ngân hàng. Mỗi ngân hàng tự dựng khung đối ứng thanh khoản theo phơi nhiễm của chính mình, phơi nhiễm của khách hàng và bản chất kinh doanh, rồi khớp khung đó với chính sách rủi ro đã duyệt (cebs_liquidity_buffers, Executive summary, đoạn 6, d.22).

Quy mô đệm tăng theo rủi ro: ngân hàng gánh càng nhiều rủi ro thanh khoản thì đệm càng lớn. Cách tính đệm được điều chỉnh theo chiến lược quản lý thanh khoản, mô hình kinh doanh, độ phức tạp của ngân hàng và [[liquidity-risk-tolerance|mức chấp nhận rủi ro thanh khoản]] (cebs_liquidity_buffers, Executive summary, đoạn 3, d.14). Hướng dẫn dựa trên nguyên tắc và chịu nguyên tắc tương xứng (proportionality) (cebs_liquidity_buffers, Introduction, đoạn 14, d.64).

Phép định cỡ này có một giới hạn đã nêu sẵn. Văn bản không xét rủi ro [[intraday-liquidity|thanh khoản trong ngày]]. Vì vậy đệm hiệu chỉnh theo vị thế cuối ngày có thể ước thấp hoặc ước cao rủi ro mà nó được dựng để giảm (cebs_liquidity_buffers, Introduction, chú thích 3, d.62).
