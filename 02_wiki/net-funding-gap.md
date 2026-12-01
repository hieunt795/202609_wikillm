---
title: net-funding-gap
type: concept
tags: [liquidity-risk-management, cash-flow-projection, cebs]
sources: [cebs_liquidity_buffers]
status: draft
last_updated: 2026-12-01
reviewed: 2026-12-01
reviewed_by: model
part_of: [liquidity-cash-flow-projections-cover-inflows-outflows-and-counterbalancing-capacity-by-maturity-bucket]
drives: [liquidity-cushion]
related: [counterbalancing-capacity, survival-period, cumulative-net-funding-gap]
---

Net funding gap (khoảng thiếu hụt vốn ròng) của một nhóm kỳ hạn là tổng dòng tiền vào dự kiến trừ tổng dòng tiền ra dự kiến trong nhóm đó (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 32, d.116):

$$\text{Net funding gap}_b = \sum \text{Inflows}_b - \sum \text{Outflows}_b$$

với $b$ là nhóm kỳ hạn trong [[liquidity-cash-flow-projections-cover-inflows-outflows-and-counterbalancing-capacity-by-maturity-bucket|bộ dự phóng dòng tiền]] của CEBS.

Khi dòng ra lớn hơn dòng vào, nhóm kỳ hạn có khoảng thiếu hụt vốn. Ngân hàng lấp khoảng này bằng thanh khoản từ các nguồn thuộc [[counterbalancing-capacity|năng lực đối ứng thanh khoản]], hoặc bằng phần chuyển sang từ các kỳ hạn dài hơn (cebs_liquidity_buffers, §1.1 Cash flows and Counterbalancing Capacity, đoạn 32, d.116). Văn bản viết "carried over from other longer maturities" mà không giải thích cơ chế chuyển.

Khoảng thiếu hụt khi căng thẳng là đầu vào định cỡ [[liquidity-cushion|đệm thanh khoản]]: quy mô đệm được xác định theo khoảng thiếu hụt vốn khi căng thẳng trong các tầng thời gian của [[survival-period]] (cebs_liquidity_buffers, §1.2 Liquidity buffers, đoạn 37, d.130). Đệm không thay thế các biện pháp quản lý khoảng thiếu hụt vốn ròng và nguồn vốn (cebs_liquidity_buffers, §1.2 Liquidity buffers, đoạn 37, d.130).

Annex 1 viết lại quy tắc lấp khoảng thiếu với một khác biệt nhỏ: phần chuyển đến từ "các kỳ khác" thay cho "các kỳ hạn dài hơn" ở §1.1 (cebs_liquidity_buffers, Annex 1, đoạn 3, d.266). Annex 1 cũng yêu cầu dựng góc nhìn cộng dồn qua thời gian để tính phần chuyển giữa các kỳ, ở trang [[cumulative-net-funding-gap]].
