---
title: cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition
type: concept
tags: [liquidity-risk-management, stress-testing, liquidity-buffer, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-stress-testing]
has_part: [idiosyncratic-liquidity-stress, market-wide-liquidity-stress]
drives: [liquidity-buffer-size-is-set-by-stress-severity-survival-period-and-asset-characteristics]
analogous: [lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days, tt83-liquidity-stress-tests-run-idiosyncratic-system-wide-and-combined-scenarios]
related: [funding-stickiness]
---

CEBS bắt ngân hàng định cỡ [[liquidity-cushion|đệm thanh khoản]] trên ba loại kịch bản căng thẳng: [[idiosyncratic-liquidity-stress|căng thẳng riêng của ngân hàng]], [[market-wide-liquidity-stress|căng thẳng toàn thị trường]], và kết hợp hai loại (cebs_liquidity_buffers, Guidelines, Guideline 2, d.40; §2.2 Types of stresses to be considered, đoạn 43, d.152). Kịch bản là chiều thứ nhất trong [[liquidity-buffer-size-is-set-by-stress-severity-survival-period-and-asset-characteristics|ba chiều định cỡ đệm]]: giả định của nó xác định mức căng thẳng mà tập đoàn ngân hàng phải chịu được (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 43, d.152).

Kịch bản kết hợp không phải phép cộng máy móc của hai kịch bản kia, vì hai loại cú sốc tương tác với nhau theo nhiều cách (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 43, d.152). Ba loại kịch bản phủ phần lớn tình huống một tập đoàn ngân hàng có thể gặp, và cho thấy diễn biến riêng của từng tình huống (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 43, d.152). Bộ kịch bản này là phần thiết kế kịch bản của [[liquidity-stress-testing|stress test thanh khoản]] dùng riêng cho việc định cỡ đệm. Mỗi loại mang bộ giả định riêng (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 46, d.162). Các kịch bản này khớp với các stress test khác trên toàn ngân hàng, để hệ thống quản lý rủi ro nhất quán; giả định chi tiết dẫn sang bộ hướng dẫn stress test riêng của CEBS (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 47–48, d.164–166).

Trong cả ba kịch bản, vốn bán buôn được chia thành ba nhóm: định chế tài chính, doanh nghiệp phi tài chính lớn, và doanh nghiệp nhỏ và vừa (SME), kể cả công ty đứng tên một cá nhân. Tốc độ phản ứng của người gửi tiền tùy độ bền quan hệ của họ với ngân hàng (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 43, d.152). Đây là một dạng đánh giá [[funding-stickiness|độ bám của nguồn vốn]].

Phạm vi rủi ro được đưa vào kịch bản là mọi nguồn rủi ro thanh khoản trọng yếu: tài sản hay nợ, nội bảng hay ngoại bảng, đồng tiền nào (cebs_liquidity_buffers, §2.1 General principles, đoạn 42, d.148). Rủi ro thanh khoản phần lớn mang tính riêng của từng ngân hàng. Vì vậy ngân hàng tự may đo stress test và dự trữ thanh khoản. Cách tiếp cận này không loại trừ việc nắm các yếu tố rủi ro chung cho mọi ngân hàng (cebs_liquidity_buffers, §2.1 General principles, đoạn 39, d.142).

Hai văn bản khác dùng cùng cấu trúc. Kịch bản [[lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days|LCR]] gộp cú sốc riêng và cú sốc toàn thị trường thành một kịch bản 30 ngày với tham số chuẩn hoá. [[tt83-liquidity-stress-tests-run-idiosyncratic-system-wide-and-combined-scenarios|TT83]] bắt ngân hàng Việt Nam chạy tối thiểu ba kịch bản: riêng, toàn hệ thống và hỗn hợp. So sánh này là nhận xét của trang.
