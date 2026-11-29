---
title: intraday-liquidity-stress-scenarios
type: concept
tags: [basel-iii, intraday-liquidity, stress-testing]
sources: [basel_srp50]
status: draft
last_updated: 2026-11-29
reviewed: 2026-11-29
reviewed_by: model
part_of: [basel-intraday-liquidity-monitoring-tools]
related: [correspondent-banking, daily-maximum-intraday-liquidity-usage, available-intraday-liquidity-at-the-start-of-the-business-day, total-intraday-payments, time-specific-obligations, payments-on-behalf-of-correspondent-banking-customers, intraday-credit-lines-extended-to-customers]
contrasts: [lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days]
drives: [risk-appetite, contingency-funding-plan]
---

Kịch bản căng thẳng thanh khoản trong ngày là bốn tình huống Basel đưa ra để ngân hàng và cơ quan giám sát xét nguồn và nhu cầu trong ngày đổi thế nào so với điều kiện bình thường mà [[basel-intraday-liquidity-monitoring-tools|bảy công cụ giám sát]] đo được. Danh sách mang tính hướng dẫn, không đầy đủ, và ngân hàng thống nhất với cơ quan giám sát kịch bản nào hợp với mô hình kinh doanh của mình (basel_srp50, SRP50, 50.82, d.465). Khác với [[lcr-stress-scenario-combines-idiosyncratic-and-market-wide-shocks-over-30-days|kịch bản 30 ngày của LCR]], đoạn này không gắn hệ số nào cho kịch bản.

1. Căng thẳng của chính ngân hàng, thật hoặc bị nhận định là có. Đối tác có thể hoãn trả hoặc rút hạn mức trong ngày, khiến thành viên trực tiếp phải dùng nhiều nguồn riêng hơn. Với ngân hàng dùng dịch vụ [[correspondent-banking|đại lý]], đại lý có thể rút hạn mức và đối tác của chính ngân hàng có thể hoãn trả, khiến ngân hàng có thể phải nạp tiền trước hoặc cầm cố cho hạn mức (basel_srp50, SRP50, 50.82, d.467–469).
2. Căng thẳng của đối tác lớn khiến đối tác không trả được, làm giảm nguồn từ tiền nhận về (basel_srp50, SRP50, 50.82, d.473).
3. Căng thẳng của một ngân hàng khách của ngân hàng đại lý. Các ngân hàng khác có thể hoãn trả cho khách đó, làm ngân hàng đại lý mất thêm thanh khoản (basel_srp50, SRP50, 50.82, d.474).
4. Căng thẳng tín dụng hoặc thanh khoản toàn thị trường làm giảm giá trị hay xếp hạng tài sản thanh khoản, hạn chế khả năng vay trong ngày từ ngân hàng trung ương hoặc đại lý. Xấu nhất, tài sản mất tư cách đủ điều kiện. Ngân hàng quản lý xuyên đồng tiền xét cả việc thị trường hoán đổi ngoại tệ đóng hoặc trục trặc và nhiều hệ thống cùng căng thẳng (basel_srp50, SRP50, 50.82, d.475–477).

Basel khuyến khích ngân hàng xét thêm reverse stress test và kịch bản khác như thiên tai hay khủng hoảng tiền tệ, và dùng chúng để định [[risk-appetite|khẩu vị rủi ro]] thanh khoản trong ngày cùng [[contingency-funding-plan|kế hoạch tài trợ dự phòng]] (basel_srp50, SRP50, 50.82 chú thích 30, d.479).

Phạm vi chỉ tiêu xét theo từng kịch bản (basel_srp50, SRP50, 50.83–50.85, d.483–487):

- căng thẳng riêng và đối tác: [[daily-maximum-intraday-liquidity-usage|mức sử dụng tối đa]], [[available-intraday-liquidity-at-the-start-of-the-business-day|thanh khoản đầu ngày]], [[total-intraday-payments|tổng thanh toán]] và [[time-specific-obligations|nghĩa vụ có thời điểm]];
- căng thẳng của ngân hàng khách: [[payments-on-behalf-of-correspondent-banking-customers|giá trị trả thay]] và [[intraday-credit-lines-extended-to-customers|hạn mức cấp cho khách]];
- căng thẳng toàn thị trường: nguồn thanh khoản đầu ngày.

Ngân hàng không phải báo cáo định kỳ tác động của kịch bản. Ngân hàng dùng chúng để đánh giá thay đổi so với bình thường và thảo luận với cơ quan giám sát cách xử lý bằng kế hoạch dự phòng hoặc khung quản lý rủi ro trong ngày (basel_srp50, SRP50, 50.86, d.489).
