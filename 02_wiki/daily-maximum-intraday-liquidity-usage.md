---
title: daily-maximum-intraday-liquidity-usage
type: concept
tags: [basel-iii, intraday-liquidity, monitoring-tool]
sources: [basel_srp50]
status: draft
last_updated: 2026-11-29
reviewed: 2026-11-29
reviewed_by: model
part_of: [basel-intraday-liquidity-monitoring-tools]
related: [correspondent-banking, available-intraday-liquidity-at-the-start-of-the-business-day]
---

Mức sử dụng thanh khoản tối đa trong ngày, công cụ A(i) trong [[basel-intraday-liquidity-monitoring-tools|bộ công cụ giám sát của Basel]], là vị thế ròng tích lũy âm lớn nhất trong ngày làm việc trên tài khoản quyết toán của ngân hàng (basel_srp50, SRP50, 50.64, d.293). Tài khoản đó mở tại ngân hàng trung ương nếu ngân hàng là thành viên trực tiếp, hoặc tại một hay nhiều [[correspondent-banking|ngân hàng đại lý]]. Vị thế ròng lấy tiền đã nhận trừ tiền đã trả, cộng dồn theo dấu thời gian quyết toán của từng giao dịch. Ngân hàng tính được chỉ tiêu sau khi đóng cửa, không phải theo dõi theo thời gian thực (basel_srp50, SRP50, 50.64, d.293).

Vị thế dương nghĩa là đến thời điểm đó ngân hàng nhận nhiều hơn trả, vị thế âm là ngược lại. Với thành viên trực tiếp, vị thế ròng là thay đổi so với số dư đầu ngày tại ngân hàng trung ương. Tiền vay từ công cụ thanh khoản trong ngày của ngân hàng trung ương không tính vào tiền nhận (basel_srp50, SRP50, 50.65, d.295–297).

Khi vị thế âm, ngân hàng phải có thanh khoản trong ngày để tài trợ. Lượng tối thiểu cho một ngày bằng vị thế âm lớn nhất (basel_srp50, SRP50, 50.66, d.301). Khi vị thế dương, ngân hàng có thanh khoản dư, có thể do dựa vào tiền nhận từ thành viên khác để tài trợ tiền trả đi (basel_srp50, SRP50, 50.67, d.305).

Trong kỳ báo cáo, ngân hàng nêu ba vị thế âm lớn nhất theo ngày và mức trung bình ngày của vị thế âm, kèm số liệu tương ứng cho vị thế dương (basel_srp50, SRP50, 50.68, d.307). Chuỗi số liệu tích lũy cho thấy mức sử dụng trong điều kiện bình thường (basel_srp50, SRP50, 50.68, d.307). Basel nêu ví dụ đọc mức sử dụng này cùng [[available-intraday-liquidity-at-the-start-of-the-business-day|thanh khoản sẵn có đầu ngày]] khi đánh giá sức chịu đựng (basel_srp50, SRP50, 50.87, d.496–497).

Trong ví dụ của Basel, một thành viên trực tiếp trả sáu khoản tổng 1.400 đơn vị và nhận 1.400 đơn vị. Vị thế ròng xuống thấp nhất -550 lúc 10:00 và lên cao nhất +200 lúc 13:45. Do đó mức sử dụng tối đa là 550 đơn vị (basel_srp50, SRP50, 50.88–50.90, d.509–536).
