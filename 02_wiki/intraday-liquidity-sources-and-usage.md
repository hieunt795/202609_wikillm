---
title: intraday-liquidity-sources-and-usage
type: concept
tags: [basel-iii, intraday-liquidity, payment-systems, collateral]
sources: [basel_srp50, basel_lcr]
status: draft
last_updated: 2026-11-29
reviewed: 2026-11-29
reviewed_by: model
part_of: [intraday-liquidity]
related: [large-value-payment-system-lvps, unencumbered-assets, correspondent-banking, high-quality-liquid-assets-hqla]
drives: [available-intraday-liquidity-at-the-start-of-the-business-day]
---

Nguồn và mức sử dụng thanh khoản trong ngày là hai phía của dòng [[intraday-liquidity|thanh khoản trong ngày]] mà Basel liệt kê các thành phần chính, không coi danh sách là đầy đủ (basel_srp50, SRP50, 50.49, d.190). Không phải thành phần nào cũng áp dụng cho mọi ngân hàng, vì cách tiếp cận hệ thống thanh toán và việc cung cấp dịch vụ đại lý hay tín dụng trong ngày khác nhau (basel_srp50, SRP50, 50.49 chú thích 13, d.210).

Nguồn tự có gồm năm loại (basel_srp50, SRP50, 50.49, d.192–198):

1. số dư dự trữ tại ngân hàng trung ương;
2. tài sản bảo đảm đã cầm cố tại ngân hàng trung ương hoặc hệ thống phụ trợ, chuyển được tự do thành thanh khoản trong ngày;
3. [[unencumbered-assets|tài sản không bị ràng buộc]] trên bảng cân đối, cũng chuyển được tự do thành thanh khoản trong ngày;
4. hạn mức tín dụng dùng trong ngày, có hoặc không bảo đảm, cam kết hoặc không cam kết;
5. số dư tại ngân hàng khác dùng được để quyết toán trong ngày.

Chuẩn LCR nêu HQLA, trừ Level 2B, lý tưởng là tài sản được ngân hàng trung ương chấp nhận cho nhu cầu thanh khoản trong ngày và qua đêm (basel_lcr, LCR30, Characteristics of HQLA, 30.4, d.129). Đó là điểm nối giữa [[high-quality-liquid-assets-hqla|kho HQLA]] với hai nguồn tự có dựa trên tài sản ở trên; liên hệ này suy ra, SRP50 không nêu.

Nguồn khác là tiền nhận từ thành viên khác của [[large-value-payment-system-lvps|hệ thống thanh toán giá trị lớn]], từ hệ thống phụ trợ và qua dịch vụ [[correspondent-banking|ngân hàng đại lý]] (basel_srp50, SRP50, 50.49, d.199–202). Hệ thống phụ trợ gồm hệ thống thanh toán bán lẻ, CLS, hệ thống quyết toán chứng khoán và đối tác bù trừ trung tâm (basel_srp50, SRP50, 50.49 chú thích 14, d.212). Hạn mức không cam kết có thể bị rút khi căng thẳng, nhưng vẫn tính là nguồn trong điều kiện bình thường (basel_srp50, SRP50, 50.49 chú thích 15, d.214).

Mức sử dụng gồm năm loại: tiền trả cho thành viên khác của LVPS, tiền trả vào hệ thống phụ trợ, tiền trả qua ngân hàng đại lý, hạn mức tín dụng trong ngày cấp cho bên khác, và các khoản chi dự phòng khi một hệ thống thanh toán hay quyết toán gặp sự cố, ví dụ với vai trò bên cung cấp thanh khoản khẩn cấp (basel_srp50, SRP50, 50.49, d.203–208). Một số hệ thống quyết toán chứng khoán cho tự cầm cố chứng khoán đang về tại ngân hàng trung ương để lấy thanh khoản. Khi đó mức sử dụng chỉ là phần ứng với haircut của ngân hàng trung ương (basel_srp50, SRP50, 50.49 chú thích 16, d.216).

Ngân hàng thống nhất với cơ quan giám sát nguồn nào trong danh mục này được tính vào [[available-intraday-liquidity-at-the-start-of-the-business-day|thanh khoản sẵn có đầu ngày]] (basel_srp50, SRP50, 50.70, d.313).
