---
title: basel-standardised-framework-slots-notional-repricing-cash-flows-into-19-time-buckets-or-their-midpoints
type: concept
tags: [basel, irrbb, standardised-framework, time-buckets, repricing]
sources: [basel_srp31]
status: draft
last_updated: 2026-11-30
part_of: [basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps]
driven_by: [basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups]
analogous: [tt83-delta-eve-slots-repricing-cash-flows-into-19-time-buckets-or-their-midpoints, repricing-gap-analysis-allocates-cash-flows-into-time-bands-by-next-reset-date]
related: [irrbb-measurement-uses-several-methods-automated-data-and-stable-slotting-criteria]
---

Bước 2 của [[basel-standardised-framework-measures-irrbb-delta-eve-in-five-steps|khung chuẩn hoá SRP31]] chiếu mọi dòng tiền định giá lại giả định (notional repricing cash flow) của tài sản, nợ và khoản mục ngoại bảng nhạy lãi suất lên 19 khung kỳ hạn đánh số $k$ theo ngày định giá lại, hoặc lên điểm giữa của các khung (basel_srp31, SRP31, 31.96, d.461–464). Cách dùng điểm giữa giữ nguyên kỳ hạn của dòng tiền bằng cách chia nó cho hai điểm giữa liền kề. Kết quả theo kịch bản $i$ và đồng tiền $c$ được ký hiệu $CF_{i,c}(k)$ hoặc $CF_{i,c}(t_k)$ (basel_srp31, SRP31, 31.102, d.492).

Table 3 chia 19 khung thành ba vùng (basel_srp31, SRP31, Table 3, d.468–474). Vùng ngắn hạn có tám khung: qua đêm (điểm giữa 0,0028 năm), tới 1 tháng (0,0417), tới 3 tháng (0,1667), tới 6 tháng (0,375), tới 9 tháng (0,625), tới 1 năm (0,875), tới 1,5 năm (1,25) và tới 2 năm (1,75). Vùng trung hạn có năm khung một năm từ 2 tới 7 năm, điểm giữa 2,5 tới 6,5 năm. Vùng dài hạn có sáu khung: 7–8, 8–9, 9–10 năm, 10–15 năm (12,5), 15–20 năm (17,5) và trên 20 năm (25). Mười chín khung này và điểm giữa của chúng trùng với thang kỳ hạn của TT83 ở trang [[tt83-delta-eve-slots-repricing-cash-flows-into-19-time-buckets-or-their-midpoints]].

Dòng tiền định giá lại giả định $CF(k)$ gồm ba loại (basel_srp31, SRP31, 31.98, d.478–482). Loại đầu là mọi khoản trả gốc. Loại thứ hai là phần gốc được định giá lại, tại ngày sớm nhất mà ngân hàng hoặc đối tác có quyền đơn phương đổi lãi suất, hoặc ngày lãi suất thả nổi tự đổi theo chỉ số tham chiếu bên ngoài. Loại thứ ba là khoản trả lãi trên phần gốc chưa trả hoặc chưa định giá lại; phần chênh lệch (spread) trong khoản lãi không được định giá lại thì xếp tới ngày đáo hạn hợp đồng, kể cả khi gốc đã định giá lại. Ngày của mỗi khoản là ngày định giá lại (basel_srp31, SRP31, 31.99, d.484). Ngân hàng được chọn trừ hay không trừ biên thương mại và các thành phần chênh lệch khác khỏi dòng tiền, theo phương pháp thận trọng và minh bạch (basel_srp31, SRP31, 31.100, d.486).

Cách xếp tuỳ nhóm mà [[basel-standardised-framework-sorts-positions-into-amenable-less-amenable-and-not-amenable-groups|bước 1]] đã gán; với nhóm chuẩn hoá được, vị thế lãi suất cố định xếp mọi dòng lãi và gốc vào điểm giữa gần nhất với ngày đáo hạn hợp đồng (basel_srp31, SRP31, 31.103, d.494–497). Vị thế lãi suất thả nổi được coi là chuỗi khoản lãi tới ngày định giá lại kế tiếp cộng một dòng gốc theo mệnh giá ở điểm giữa gần nhất với ngày đó, vì sau ngày đó giá trị hiện tại trở về mệnh giá. Toàn bộ gốc của công cụ thả nổi vào khung của ngày điều chỉnh đầu tiên, không rải sang khung sau, trừ phần chênh lệch không được định giá lại (basel_srp31, SRP31, 31.101, d.488). Đây là quy tắc "tính tới ngày điều chỉnh lãi suất kế tiếp" của [[repricing-gap-analysis-allocates-cash-flows-into-time-bands-by-next-reset-date|phân tích khe hở tái định giá]]. Các dòng tiền dương và âm trong cùng một khung được bù trừ ở bước tính EVE, và rủi ro lệch kỳ hạn trong khung được giảm nhờ số khung lớn (basel_srp31, SRP31, 31.129 chú thích 21, d.665). Tiêu chí xếp khung phải ổn định qua thời gian theo trang [[irrbb-measurement-uses-several-methods-automated-data-and-stable-slotting-criteria]].
