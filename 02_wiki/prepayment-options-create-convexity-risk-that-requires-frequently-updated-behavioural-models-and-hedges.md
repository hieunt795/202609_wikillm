---
title: prepayment-options-create-convexity-risk-that-requires-frequently-updated-behavioural-models-and-hedges
type: concept
tags: [basel, irrbb, prepayment, convexity, behavioral-modeling, hedging]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
driven_by: [automatic-options-are-valued-on-rational-exercise-while-behavioural-options-need-behavioural-assumptions]
analogous: [rmbs-negative-convexity-arises-from-embedded-borrower-prepayment-options-and-wal-extension]
related: [mortgage-prepayments-combine-demographic-attrition-economic-refinancing-and-burn-out-effects, convexity, basel-standardised-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario, irrbb-backtesting-targets-material-behavioural-models-and-uses-challenger-models]
---

Theo SRP98 của Basel Framework, quyền trả trước khoản vay là vùng phân tích hành vi phức tạp nhất, và việc người vay thực hiện quyền này tạo ra rủi ro lồi (convexity risk) bất lợi cho ngân hàng theo cả thước đo giá trị kinh tế lẫn thu nhập (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.42–98.43, d.1182–1184). Quyền trả trước thuộc nhóm [[automatic-options-are-valued-on-rational-exercise-while-behavioural-options-need-behavioural-assumptions|quyền chọn hành vi]], nên không định giá được chỉ bằng giả định người vay hành xử hợp lý. Lời này nằm trong phần SRP98 hiện hành.

SRP98 nêu ba nguồn phức tạp (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.42, d.1182). Quyền trả trước có thể do hai bên tự đưa vào hợp đồng, hoặc do luật quốc gia áp lên người cho vay. Phí trả trước có thể có hoặc không, và cỡ phí có thể không phản ánh chi phí, lợi ích kinh tế thật, ví dụ khi bị luật hoặc chính sách bồi hoàn khách hàng giới hạn. Người vay có thể trả trước vì lý do khác ngoài việc vay được khoản mới rẻ hơn, như giá nhà, nhân khẩu học, thay đổi gia đình, thay đổi thuế; trang [[mortgage-prepayments-combine-demographic-attrition-economic-refinancing-and-burn-out-effects]] tách các động cơ này thành nhóm nhân khẩu học, tái cấp vốn và hiệu ứng bão hoà.

Không phải người vay nào cũng hành xử phi lý, và phần hành xử hợp lý tạo ra rủi ro lồi kinh điển (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.43, d.1184). Khi lãi suất giảm, người vay trả trước khoản vay lãi suất cố định để vay lại rẻ hơn. Khi lãi suất thị trường tăng, họ giữ khoản vay lãi suất cố định, nên ngân hàng không cho vay lại được ở mức lãi suất cao hơn. Cả hai chiều đều bất lợi cho ngân hàng: kỳ hạn tài sản ngắn lại khi lãi suất giảm và dài ra khi lãi suất tăng. Đây là cùng cơ chế với [[rmbs-negative-convexity-arises-from-embedded-borrower-prepayment-options-and-wal-extension|độ lồi âm của RMBS]], nhìn từ phía ngân hàng cho vay thay vì nhà đầu tư chứng khoán; khái niệm chung nằm ở trang [[convexity]].

Để quản lý rủi ro trả trước sớm hoặc kéo dài kỳ hạn này, ngân hàng mô hình hoá sổ cho vay để xác định cần phòng ngừa bao nhiêu và trong bao lâu cho khớp kỳ vọng tốt nhất về dòng tiền (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.43, d.1184–1188). SRP98 nói thẳng rằng mô hình hành vi loại này dễ sai và phải cập nhật thường xuyên để điều chỉnh vị thế phòng ngừa, và ngân hàng rà soát, điều chỉnh phép tính giá trị kinh tế và thu nhập cho các hành vi kỳ vọng. Bản tham vấn năm 2026 đưa mô hình tốc độ trả trước vào danh sách mô hình phải [[irrbb-backtesting-targets-material-behavioural-models-and-uses-challenger-models|backtest]]. Khung chuẩn hoá của SRP31 thay mô hình nội bộ bằng [[basel-standardised-prepayment-rates-scale-by-0-8-or-1-2-under-each-shock-scenario|hệ số 0,8 hoặc 1,2 nhân với tốc độ trả trước cơ sở]].
