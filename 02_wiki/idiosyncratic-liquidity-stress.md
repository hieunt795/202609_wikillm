---
title: idiosyncratic-liquidity-stress
type: concept
tags: [liquidity-risk-management, stress-testing, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition]
contrasts: [market-wide-liquidity-stress]
drives: [downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade, unsecured-wholesale-funding]
---

Căng thẳng thanh khoản riêng của ngân hàng (idiosyncratic stress) là kịch bản thị trường mất niềm tin vào một ngân hàng hay một tập đoàn ngân hàng, ở mức tương đương bị hạ xếp hạng tín nhiệm nhiều bậc (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156). Đây là một trong ba loại kịch bản trong [[cebs-liquidity-stress-scenarios-combine-idiosyncratic-and-market-wide-shocks-without-simple-addition|bộ kịch bản định cỡ đệm của CEBS]]. Loại cú sốc này nhiều khả năng chạm tới mọi nguồn vốn của ngân hàng hoặc tập đoàn (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156).

CEBS nêu giả định cho từng nguồn vốn. Trong pha cấp tính, giả định hợp lý là [[unsecured-wholesale-funding|vốn bán buôn không bảo đảm]] không được tái tục. Vốn có bảo đảm có thể bị ảnh hưởng ít hơn vốn không bảo đảm. Tiền gửi bán lẻ nhiều khả năng bị rút một phần (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156). Guideline 2 lấy hai giả định đầu và cuối làm lõi bắt buộc của kịch bản: không tái tục vốn bán buôn không bảo đảm, và một phần tiền gửi bán lẻ bị rút (cebs_liquidity_buffers, Guidelines, Guideline 2, d.40).

Hạ nhiều bậc còn tác động qua kênh thứ hai ngoài nguồn vốn. Theo điều khoản của các bộ hợp đồng chuẩn được dùng rộng rãi, đối tác có thể đòi thêm tài sản bảo đảm và ký quỹ. Khoản này làm đệm co lại đúng lúc ngân hàng cần đệm nhất (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156). LCR định lượng kênh này với mức hạ tối đa ba bậc, ở trang [[downgrade-triggers-require-liquidity-for-collateral-calls-up-to-a-three-notch-downgrade]]; CEBS không định số bậc. Kinh nghiệm cũng cho thấy tin tức xấu gắn với tên một ngân hàng, hoặc mất niềm tin đột ngột, có thể tác động trực tiếp và nặng lên tình hình nguồn vốn của ngân hàng đó (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156).

Khác với [[market-wide-liquidity-stress|căng thẳng toàn thị trường]], nơi vốn bán buôn rò rỉ dần, kịch bản riêng giả định vốn bán buôn không bảo đảm dừng hẳn ngay trong pha cấp tính (cebs_liquidity_buffers, §2.2 Types of stresses to be considered, đoạn 44, d.156; đoạn 45, d.158).
