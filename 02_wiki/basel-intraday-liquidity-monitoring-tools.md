---
title: basel-intraday-liquidity-monitoring-tools
type: entity
tags: [basel-iii, intraday-liquidity, liquidity-regulation, supervision]
sources: [basel_srp50]
status: draft
last_updated: 2026-11-29
reviewed: 2026-11-29
reviewed_by: model
governs: [intraday-liquidity]
part_of: [basel-liquidity-monitoring-metrics]
has_part: [daily-maximum-intraday-liquidity-usage, available-intraday-liquidity-at-the-start-of-the-business-day, total-intraday-payments, time-specific-obligations, payments-on-behalf-of-correspondent-banking-customers, intraday-credit-lines-extended-to-customers, intraday-throughput]
related: [liquidity-coverage-ratio-lcr, large-value-payment-system-lvps, intraday-liquidity-monitoring-is-reported-by-system-currency-and-legal-entity, intraday-liquidity-stress-scenarios, combining-intraday-monitoring-tools-reveals-a-banks-resilience-to-intraday-liquidity-shocks]
---

Bộ công cụ giám sát thanh khoản trong ngày của Basel gồm bảy chỉ tiêu trong chương SRP50 để cơ quan giám sát theo dõi rủi ro [[intraday-liquidity|thanh khoản trong ngày]]. Ủy ban lập bảy chỉ tiêu vì không một chỉ tiêu đơn lẻ nào đủ thông tin để nhận diện rủi ro này (basel_srp50, SRP50, 50.51, d.222). Các công cụ trong SRP50 chỉ để giám sát. Ngân hàng hoạt động quốc tế phải áp dụng, còn mức áp dụng cho ngân hàng khác trong nước do cơ quan giám sát quốc gia quyết định (basel_srp50, SRP50, 50.4, d.24). Bộ công cụ là một trong sáu nhóm của [[basel-liquidity-monitoring-metrics|bộ chỉ tiêu giám sát thanh khoản SRP50]], nên dùng chung các quy định về trách nhiệm báo cáo của chương này.

Ngân hàng báo cáo công cụ trong ngày hằng tháng, cùng nhịp báo cáo [[liquidity-coverage-ratio-lcr|LCR]], và thỏa thuận với cơ quan giám sát về phạm vi áp dụng cùng cách báo cáo giữa nước nhà và nước sở tại (basel_srp50, SRP50, 50.5, d.34). Ban điều hành ngân hàng chịu trách nhiệm tập hợp số liệu và nộp cho cơ quan giám sát, và có thể phải phối hợp với đơn vị vận hành hệ thống thanh toán cùng ngân hàng đại lý để lấy số liệu (basel_srp50, SRP50, 50.3, d.20). Tùy thỏa thuận trong từng nước, cơ quan giám sát hệ thống thanh toán có thể thu số liệu thay cơ quan giám sát ngân hàng (basel_srp50, SRP50, 50.3 chú thích 2, d.22). Yêu cầu báo cáo này không phải công bố công khai (basel_srp50, SRP50, 50.3, d.20).

Bảy công cụ chia ba nhóm theo đối tượng áp dụng (basel_srp50, SRP50, 50.51, d.226–240):

- nhóm A, mọi ngân hàng báo cáo: [[daily-maximum-intraday-liquidity-usage|mức sử dụng tối đa trong ngày]] A(i), [[available-intraday-liquidity-at-the-start-of-the-business-day|thanh khoản sẵn có đầu ngày]] A(ii), [[total-intraday-payments|tổng thanh toán]] A(iii) và [[time-specific-obligations|nghĩa vụ có thời điểm cụ thể]] A(iv);
- nhóm B, ngân hàng cung cấp dịch vụ đại lý: [[payments-on-behalf-of-correspondent-banking-customers|giá trị thanh toán thay khách]] B(i) và [[intraday-credit-lines-extended-to-customers|hạn mức tín dụng trong ngày cấp cho khách]] B(ii);
- nhóm C, thành viên trực tiếp của [[large-value-payment-system-lvps|hệ thống thanh toán giá trị lớn]]: [[intraday-throughput|tỷ lệ hoàn thành thanh toán theo giờ]] C(i).

Thành viên trực tiếp là ngân hàng tự quyết toán được trong hệ thống mà không qua trung gian (basel_srp50, SRP50, 50.4 chú thích 3, d.28). SRP50 kèm ba mẫu báo cáo: một cho ngân hàng chỉ dùng dịch vụ đại lý (không cung cấp dịch vụ này và không là thành viên trực tiếp), một cho phần cung cấp dịch vụ đại lý, và một cho thành viên trực tiếp không dùng cũng không cung cấp dịch vụ đại lý (basel_srp50, SRP50, 50.75, 50.79, 50.81, d.331–413).

Số liệu được lập theo [[intraday-liquidity-monitoring-is-reported-by-system-currency-and-legal-entity|hệ thống, đồng tiền và pháp nhân]] (basel_srp50, SRP50, 50.52–50.63, d.244–285). Bảy công cụ phản ánh điều kiện bình thường, và phần căng thẳng được xét riêng qua [[intraday-liquidity-stress-scenarios|bốn kịch bản stress]] (basel_srp50, SRP50, 50.82, d.465). Cách đọc nhiều chỉ tiêu cùng lúc nằm ở [[combining-intraday-monitoring-tools-reveals-a-banks-resilience-to-intraday-liquidity-shocks|việc ghép các công cụ]] (basel_srp50, SRP50, 50.87, d.493).
