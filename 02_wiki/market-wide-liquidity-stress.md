---
title: market-wide-liquidity-stress
type: concept
tags: [liquidity-risk-management, stress-testing, market-liquidity, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition]
contrasts: [idiosyncratic-liquidity-stress]
drives: [contingent-liquidity-demand-is-projected-from-commitments-and-trigger-events-even-without-historical-draws]
related: [market-liquidity-risk, funding-and-market-liquidity-risk-interact-through-distressed-asset-sales-and-illiquidity-spirals]
---

Căng thẳng thanh khoản toàn thị trường (market-wide stress) là kịch bản vốn sẵn có trên nhiều thị trường cùng siết lại, giá trị tài sản tài chính bất định hoặc giảm chung, và nền kinh tế suy thoái hoặc chậm lại (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 45, d.158). Đây là một trong ba loại kịch bản trong [[cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition|bộ kịch bản định cỡ đệm của CEBS]].

Phía tài sản, ngân hàng giả định giá trị của tài sản bán được trên thị trường giảm chung, và khả năng bán (marketability) của một số loại tài sản cũng bị ảnh hưởng xấu (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 45, d.158). Guideline 2 lấy việc giá trị thanh khoản của một số tài sản giảm làm lõi bắt buộc của kịch bản (cebs_liquidity_buffers, Guidelines, Guideline 2, d.40). Đây là [[market-liquidity-risk|rủi ro thanh khoản thị trường]] tác động trực tiếp lên đệm: tài sản trong đệm tạo ra ít tiền hơn đúng trong kịch bản này; đây là nhận xét của trang.

Phía nguồn vốn, vốn bán buôn giảm trước và bị ảnh hưởng nặng nhất. Giả định này áp cho vốn không bảo đảm, và cho cả vốn có bảo đảm khi thị trường mất niềm tin chung vào các công cụ dùng làm tài sản bảo đảm (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 45, d.158). Dòng vốn bán buôn ra được giả định là rò rỉ dần, kèm việc kỳ hạn của phần vốn còn lại ngắn đi (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 45, d.158). Guideline 2 tóm phần này thành điều kiện thị trường vốn (funding-market conditions) xấu đi (cebs_liquidity_buffers, Guidelines, Guideline 2, d.40).

Phía ngoại bảng, ngân hàng giả định khách hàng rút các hạn mức tiềm tàng ngoại bảng (off-balance sheet contingent lines) ở mức đáng kể, vượt mức dự kiến và mức lịch sử (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 45, d.158). Basel cũng yêu cầu dự phóng nhu cầu này cả khi chưa từng có lịch sử rút, ở trang [[contingent-liquidity-demand-is-projected-from-commitments-and-trigger-events-even-without-historical-draws]].

Kịch bản này đặt vốn rút dần và tài sản mất giá vào cùng một lúc. Đó là điều kiện để hai nhánh rủi ro khuếch đại nhau như trang [[funding-and-market-liquidity-risk-interact-through-distressed-asset-sales-and-illiquidity-spirals]] mô tả; mối nối này là nhận xét của trang. Khác với [[idiosyncratic-liquidity-stress|căng thẳng riêng của ngân hàng]], cú sốc toàn thị trường đánh vào giá trị tài sản, còn cú sốc riêng đánh trước hết vào niềm tin đối với ngân hàng (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156; đoạn 45, d.158).
