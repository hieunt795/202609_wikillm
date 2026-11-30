---
title: automatic-options-are-valued-on-rational-exercise-while-behavioural-options-need-behavioural-assumptions
type: concept
tags: [basel, irrbb, option-risk, behavioral-modeling, automatic-options]
sources: [basel_irrbb_cd2026]
status: draft
last_updated: 2026-11-30
part_of: [interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options]
drives: [prepayment-options-create-convexity-risk-that-requires-frequently-updated-behavioural-models-and-hedges, irrbb-behavioural-models-use-time-series-covering-at-least-one-full-rate-cycle]
related: [basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility, irrbb-behavioural-optionality-in-four-retail-products-drives-key-modelling-assumptions]
---

Theo SRP98 của Basel Framework, ngân hàng xử lý hai loại quyền chọn khác nhau: quyền chọn tự động được định giá với giả định người nắm sẽ thực hiện khi và chỉ khi có lợi về tài chính, còn quyền chọn hành vi cần giả định hành vi vì khách hàng không phải lúc nào cũng hành xử hợp lý (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.39–98.41, d.1168–1172). Hai loại là hai nhánh của [[interest-rate-option-risk-combines-automatic-and-embedded-behavioural-options|rủi ro quyền chọn lãi suất]]. Hành vi của vị thế quyền chọn là một trong các nhóm giả định then chốt quyết định kết quả đo rủi ro (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.38, d.1166). Lời này nằm trong phần SRP98 hiện hành.

SRP98 định nghĩa hai loại (basel_irrbb_cd2026, SRP98, Definition of interest rate risk in the banking book, 98.15, d.1032–1036). Rủi ro quyền chọn tự động đến từ công cụ độc lập như quyền chọn giao dịch trên sở hoặc phi tập trung, hoặc từ quyền chọn ghi rõ trong điều khoản của một công cụ thông thường, như khoản vay có trần lãi suất; người nắm gần như chắc chắn thực hiện khi có lợi. Rủi ro quyền chọn hành vi đến từ sự linh hoạt gắn ngầm hoặc gắn trong điều khoản hợp đồng, khiến thay đổi lãi suất có thể làm đổi hành vi khách hàng; ví dụ quyền trả trước khoản vay của người vay (có hoặc không có phí) và quyền rút số dư để tìm lợi suất cao hơn của người gửi.

Vì quyền chọn tự động được thực hiện theo lựa chọn hợp lý, chúng được định giá bằng kỹ thuật mô hình tài chính chuẩn và đưa vào ước tính giá trị kinh tế; kỳ vọng hợp lý về việc thực hiện cũng dễ đưa vào dự phóng biên lãi theo thước đo thu nhập (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.40, d.1170). Khung chuẩn hoá của SRP31 áp đúng logic này qua [[basel-automatic-option-add-on-kao-revalues-sold-options-under-each-shock-with-25-percent-higher-volatility|phụ phí quyền chọn tự động]], định giá lại quyền chọn đã bán dưới từng kịch bản.

Quyền chọn hành vi cần phân tích phức tạp hơn, vì khách hàng có thể thực hiện quyền khi việc đó không có lợi cho họ, hoặc không thực hiện khi có lợi (basel_irrbb_cd2026, SRP98, Key considerations and assumptions, 98.41, d.1172). Các sản phẩm mang quyền chọn hành vi phổ biến nằm ở trang [[irrbb-behavioural-optionality-in-four-retail-products-drives-key-modelling-assumptions]]. Bản tham vấn năm 2026 đề xuất chèn vào cùng đoạn này các yêu cầu về [[irrbb-behavioural-models-use-time-series-covering-at-least-one-full-rate-cycle|chuỗi thời gian]] dùng để xây mô hình hành vi. Trường hợp phức tạp nhất là quyền trả trước khoản vay, ở trang [[prepayment-options-create-convexity-risk-that-requires-frequently-updated-behavioural-models-and-hedges]].
