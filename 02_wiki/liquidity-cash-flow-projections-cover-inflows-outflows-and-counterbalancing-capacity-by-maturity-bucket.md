---
title: liquidity-cash-flow-projections-cover-inflows-outflows-and-counterbalancing-capacity-by-maturity-bucket
type: concept
tags: [liquidity-risk-management, cash-flow-projection, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
has_part: [counterbalancing-capacity, net-funding-gap, liquidity-projections-choose-contractual-or-behavioural-flows-whichever-is-more-conservative, stressed-liquidity-projections-revise-every-business-as-usual-line-and-bucket, liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands, cebs-cash-flow-templates-include-money-market-and-fx-swap-lines-and-report-gaps-before-them]
drives: [liquidity-cushion]
related: [liquidity-measurement-projects-cash-flows-over-intraday-short-medium-and-long-horizons-under-normal-and-stress-conditions]
contrasts: [contractual-maturity-mismatch-profile]
---

CEBS yêu cầu ngân hàng dự phóng ba dòng: dòng tiền vào dự kiến, dòng tiền ra dự kiến, và [[counterbalancing-capacity|năng lực đối ứng thanh khoản (CBC)]] dự kiến. Mỗi dòng được chia theo mảng kinh doanh chính, theo công cụ và theo nhóm kỳ hạn (maturity bucket) (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 31, d.114). Văn bản đưa bộ dự phóng này làm cách hiểu chung để xác định rủi ro thanh khoản. Trên nền đó, CEBS định nghĩa đệm thanh khoản và survival period như một tập con của quản lý thanh khoản tổng thể (cebs_liquidity_buffers, §1, đoạn 30, d.110).

Bộ dự phóng có ba thành phần tính toán. Trong mỗi nhóm kỳ hạn, dòng vào trừ dòng ra cho ra [[net-funding-gap|khoảng thiếu hụt vốn ròng]], và CBC là nguồn lấp khoảng thiếu đó, hoặc phần chuyển sang từ kỳ hạn dài hơn (carried over from other longer maturities) (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 32, d.116). Mỗi dòng được ước theo hợp đồng hoặc theo hành vi, chọn cách phù hợp hoặc thận trọng hơn, như trang [[liquidity-projections-choose-contractual-or-behavioural-flows-whichever-is-more-conservative]] trình bày (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 31, d.114). Ngân hàng lập hai bộ, một cho điều kiện bình thường và một cho căng thẳng, theo trang [[stressed-liquidity-projections-revise-every-business-as-usual-line-and-bucket]] (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 33, d.118).

Kết quả của bộ căng thẳng đi thẳng vào việc định cỡ [[liquidity-cushion|đệm thanh khoản]]. Quy mô đệm được xác định theo (determined according to) khoảng thiếu hụt vốn khi căng thẳng trong các tầng thời gian của survival period (cebs_liquidity_buffers, §1.2 Liquidity buffers, đoạn 37, d.130).

Principle 5 của Basel cũng đặt một khung dự phóng dòng tiền của tài sản, nợ và khoản mục ngoại bảng qua nhiều tầng thời gian, ở trang [[liquidity-measurement-projects-cash-flows-over-intraday-short-medium-and-long-horizons-under-normal-and-stress-conditions]]. Khác biệt của CEBS là đưa CBC thành một dòng dự phóng riêng đặt cạnh dòng vào và dòng ra; đây là nhận xét của trang khi so hai văn bản. Chỉ tiêu [[contractual-maturity-mismatch-profile|chênh lệch kỳ hạn theo hợp đồng]] của SRP50 thì ngược lại: nó chỉ dùng số liệu hợp đồng, không có giả định hành vi và không có kịch bản căng thẳng.

Annex 1 chi tiết hóa cách tách dòng. Mỗi dòng dự phóng tách tiếp thành các hạng mục theo nguồn gốc hoặc loại của dòng tiền và của năng lực đối ứng. Cách tách do từng ngân hàng tự đặt theo mô hình kinh doanh, quy mô và độ phức tạp, miễn là thể hiện đủ các nguồn chính của dòng vào, dòng ra và nguồn vốn (cebs_liquidity_buffers, Annex 1, đoạn 1, d.262). Trong mỗi hạng mục, dòng tiền được phân bổ vào các [[liquidity-maturity-buckets-run-from-overnight-to-one-year-in-six-mutually-exclusive-bands|nhóm kỳ hạn]] (cebs_liquidity_buffers, Annex 1, đoạn 1, d.262). Hai bảng mẫu minh hoạ nằm ở trang [[cebs-cash-flow-templates-include-money-market-and-fx-swap-lines-and-report-gaps-before-them]].

Dự phóng loại này cho ngân hàng thấy trước tình hình thanh khoản tương lai và phát hiện sớm chỗ có vấn đề. Từ đó ngân hàng lập kế hoạch quản lý thanh khoản, điều hành hoạt động và chuẩn bị chiến thuật hoặc chiến lược thay thế. Dự phóng cũng là nền để áp kịch bản căng thẳng, quản lý chủ động rủi ro thanh khoản, xác định đệm cần giữ và đối thoại với cơ quan quản lý (cebs_liquidity_buffers, Annex 1, đoạn 4, d.270).
