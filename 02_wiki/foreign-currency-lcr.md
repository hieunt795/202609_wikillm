---
title: foreign-currency-lcr
type: concept
tags: [basel-iii, lcr, currency-mismatch, monitoring-tool]
sources: [basel_srp50]
status: draft
last_updated: 2026-12-08
reviewed: 2026-11-29
reviewed_by: model
part_of: [basel-liquidity-monitoring-metrics]
related: [significant-currency, liquidity-coverage-ratio-lcr, lcr-is-met-in-one-currency-while-liquidity-needs-are-monitored-by-significant-currency]
---

LCR theo ngoại tệ, một chỉ tiêu trong [[basel-liquidity-monitoring-metrics|bộ giám sát thanh khoản của Basel]], là tỷ lệ [[liquidity-coverage-ratio-lcr|LCR]] tính riêng cho từng [[significant-currency|đồng tiền trọng yếu]] để theo dõi lệch tiền, trong khi yêu cầu LCR tối thiểu được đáp ứng bằng một đồng tiền chung (basel_srp50, SRP50, 50.35, d.132).

$$\text{LCR ngoại tệ}=\frac{\text{HQLA bằng đồng tiền đó}}{\text{Tổng dòng tiền ra ròng 30 ngày bằng đồng tiền đó}}$$

Dòng tiền ra ngoại tệ tính sau khi trừ phần phòng hộ ngoại hối (basel_srp50, SRP50, 50.35 chú thích 10, d.134–138). Định nghĩa HQLA ngoại tệ và dòng ra ròng theo định nghĩa LCR cho đồng tiền chung. Dòng tiền được tính theo đồng tiền mà đối tác có nghĩa vụ giao để quyết toán hợp đồng, không phụ thuộc vào đồng tiền mà hợp đồng được chỉ số hóa theo, cũng không phụ thuộc vào đồng tiền mà hợp đồng nhằm phòng hộ biến động (basel_srp50, SRP50, 50.36 và chú thích 11, d.140–142).

Tỷ lệ này là công cụ giám sát, không phải yêu cầu tối thiểu, do đó không có ngưỡng quốc tế. Cơ quan giám sát từng quốc gia, khu vực có thể đặt mức theo dõi tối thiểu để cảnh báo, và mức đó phụ thuộc giả định căng thẳng. Họ đánh giá khả năng ngân hàng huy động trên thị trường ngoại tệ và chuyển thặng dư thanh khoản giữa đồng tiền, quốc gia và pháp nhân (basel_srp50, SRP50, 50.38, d.146). Câu cuối của đoạn này viết rối; cách đọc hợp lý là mức cao hơn dành cho đồng tiền mà khả năng huy động hoặc chuyển thanh khoản bị đánh giá là hạn chế (basel_srp50, SRP50, 50.38, d.146). Mục đích là phát hiện lệch tiền có thể nảy sinh lúc căng thẳng (basel_srp50, SRP50, 50.39, d.148).

Nguyên tắc nền về [[lcr-is-met-in-one-currency-while-liquidity-needs-are-monitored-by-significant-currency|đáp ứng LCR bằng một đồng tiền]] nằm trong chuẩn LCR.
