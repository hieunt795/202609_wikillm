---
title: intraday-throughput
type: concept
tags: [basel-iii, intraday-liquidity, monitoring-tool, payment-systems]
sources: [basel_srp50]
status: draft
last_updated: 2026-11-29
reviewed: 2026-11-29
reviewed_by: model
part_of: [basel-intraday-liquidity-monitoring-tools]
related: [large-value-payment-system-lvps, combining-intraday-monitoring-tools-reveals-a-banks-resilience-to-intraday-liquidity-shocks]
---

Tỷ lệ hoàn thành thanh toán theo giờ (intraday throughput), công cụ C(i) trong [[basel-intraday-liquidity-monitoring-tools|bộ công cụ giám sát của Basel]], là phần trăm giá trị tiền gửi đi đã quyết toán tính đến từng mốc giờ trong ngày. Công cụ chỉ áp cho thành viên trực tiếp của [[large-value-payment-system-lvps|hệ thống thanh toán giá trị lớn]], và số báo cáo là trung bình ngày trong kỳ trên tài khoản quyết toán (basel_srp50, SRP50, 50.80, d.409). Mẫu báo cáo ví dụ cho thành viên trực tiếp ghi tỷ lệ tại từng giờ chẵn từ 08:00 đến 18:00 (basel_srp50, SRP50, 50.81, d.449–459). Theo thời gian, cơ quan giám sát nhận ra thay đổi trong hành vi trả tiền và quyết toán của ngân hàng. Một số nước đã có quy tắc hoặc hướng dẫn về chỉ tiêu này (basel_srp50, SRP50, 50.80 chú thích 28, d.411).

Tỷ lệ tại mốc giờ $t$ viết được như sau, theo cách tính của bảng ví dụ (basel_srp50, SRP50, 50.80 và 50.90, d.409–562):

$$\text{Throughput}_t=\frac{\text{Giá trị tiền gửi đi đã quyết toán đến giờ } t}{\text{Tổng giá trị tiền gửi đi trong ngày}}\times 100\%$$

Trong ví dụ của Basel với tổng tiền gửi đi 1.400 đơn vị, lũy kế đạt 450 đơn vị (32,14%) lúc 08:00, 750 đơn vị (53,57%) lúc 10:00, 1.050 đơn vị (75,00%) lúc 13:00, 1.300 đơn vị (92,86%) lúc 15:00 và 100% lúc 16:00 (basel_srp50, SRP50, 50.90, d.546–562).

Một tỷ lệ chậm dần có nghĩa khác nhau tùy các chỉ tiêu đi kèm, xem [[combining-intraday-monitoring-tools-reveals-a-banks-resilience-to-intraday-liquidity-shocks|cách ghép các công cụ]] (basel_srp50, SRP50, 50.87, d.499).
